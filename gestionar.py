"""Fichas y decisiones legibles, con actualizaciones serializadas y sin reescribir notas ajenas."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
import tempfile
import unicodedata
import uuid

from memoria import ROOT, connect, redact

RECORD = re.compile(r'<!-- decision:([a-f0-9]{32}) -->\n(.*?)\n<!-- /decision:\1 -->', re.S)
CARD = re.compile(r'<!-- ficha:cerebro -->\n(.*?)\n<!-- /ficha:cerebro -->', re.S)

def today():
    return datetime.now(timezone(timedelta(hours=-6))).date().isoformat()

def single(value, field, limit=1000):
    if not isinstance(value, str) or not value.strip() or len(value) > limit or '\n' in value or '\r' in value or '<!--' in value:
        raise ValueError(f'{field}: texto no vacío, una línea, máximo {limit} caracteres')
    return redact(value.strip())

def slug(name):
    name = single(name, 'proyecto', 100)
    result = re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode().lower()).strip('-')
    if not result or '/' in name or '\\' in name or name in ('.', '..'):
        raise ValueError('Nombre de proyecto inválido')
    return result

def read(path):
    return path.read_text(encoding='utf-8-sig') if path.exists() else ''

def atomic_write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix='.cerebro-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as stream:
            stream.write(text)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)

@contextmanager
def edit(path, root):
    with connect(root) as db:
        db.execute('BEGIN IMMEDIATE')
        before = read(path)
        result = [before]
        yield result
        if read(path) != before:
            raise RuntimeError('La nota cambió durante la operación; releer antes de reintentar')
        if result[0] != before:
            atomic_write(path, result[0])

def records(text):
    for match in RECORD.finditer(text):
        fields, body = match[2].split('\n\n', 1)
        item = dict(line[2:].split(': ', 1) for line in fields.splitlines() if line.startswith('- '))
        item.update(id=match[1], texto=body.strip(), raw=match[0])
        yield item

def render(item):
    fields = '\n'.join(f'- {key}: {item[key]}' for key in ('proyecto', 'tema', 'estado', 'fecha', 'fuente', 'reemplaza'))
    return f'<!-- decision:{item["id"]} -->\n{fields}\n\n{item["texto"]}\n<!-- /decision:{item["id"]} -->'

def decision(payload, root=ROOT):
    project = slug(payload['proyecto'])
    topic = slug(payload['tema'])
    text = single(payload['texto'], 'texto')
    source = single(payload['fuente'], 'fuente', 500)
    confirmed = payload['confirmada']
    if type(confirmed) is not bool:
        raise ValueError('confirmada debe ser true o false; el agente no puede inferir consentimiento')
    path = root / ('Decisiones.md' if confirmed else 'Pendientes.md')
    with edit(path, root) as output:
        current = list(records(output[0]))
        active = [r for r in current if r['proyecto'] == project and r['tema'] == topic and r['estado'] in ('vigente', 'pendiente')]
        for item in active:
            if item['texto'] == text:
                return item['id']
        replacing = [r['id'] for r in active] if confirmed else []
        for item in active if confirmed else []:
            updated = item['raw'].replace('- estado: vigente\n', '- estado: sustituida\n', 1)
            output[0] = output[0].replace(item['raw'], updated, 1)
        item = dict(id=uuid.uuid4().hex, proyecto=project, tema=topic,
                    estado='vigente' if confirmed else 'pendiente', fecha=today(),
                    fuente=source, reemplaza=', '.join(replacing) or 'ninguna', texto=text)
        heading = '# Decisiones' if confirmed else '# Pendientes'
        output[0] = (output[0].rstrip() or heading) + '\n\n' + render(item) + '\n'
    return item['id']

def project_path(project, root=ROOT):
    key = slug(project)
    directory = root / 'Proyectos'
    matches = [p for p in directory.glob('*.md') if slug(p.stem) == key]
    if len(matches) > 1:
        raise ValueError('Hay varias fichas para el proyecto; resolver antes de escribir')
    return matches[0] if matches else directory / f'{key}.md'

def ficha(payload, root=ROOT):
    project = slug(payload['proyecto'])
    path = project_path(project, root)
    with edit(path, root) as output:
        match = CARD.search(output[0])
        if match:
            previous = dict(line[2:].split(': ', 1) for line in match[1].splitlines() if line.startswith('- '))
        else:
            previous = {}
        previous.update({key: single(value, key, 500) for key, value in payload.items() if key in ('objetivo', 'estado', 'siguiente', 'fuente')})
        if not all(key in previous for key in ('objetivo', 'estado', 'siguiente', 'fuente')):
            raise ValueError('La primera ficha requiere objetivo, estado, siguiente y fuente; usar Por confirmar si se desconoce')
        previous['actualizada'] = today()
        body = '\n'.join(f'- {key}: {previous[key]}' for key in ('actualizada', 'objetivo', 'estado', 'siguiente', 'fuente'))
        block = f'<!-- ficha:cerebro -->\n## Ficha actual\n{body}\n- decisiones: [[Decisiones]] · proyecto `{project}`\n<!-- /ficha:cerebro -->'
        output[0] = output[0][:match.start()] + block + output[0][match.end():] if match else (output[0].rstrip() or f'# {payload["proyecto"]}') + '\n\n' + block + '\n'
    return str(path)

def retomar(project, root=ROOT):
    key = slug(project)
    path = project_path(project, root)
    match = CARD.search(read(path))
    confirmed = [r for r in records(read(root / 'Decisiones.md')) if r['proyecto'] in (key, 'global') and r['estado'] == 'vigente']
    pending = [r for r in records(read(root / 'Pendientes.md')) if r['proyecto'] == key and r['estado'] == 'pendiente'
               and not any(d['proyecto'] == key and d['tema'] == r['tema'] and d['texto'] == r['texto'] for d in confirmed)]
    def brief(item):
        return {k: redact(item[k])[:(500 if k in ('texto', 'fuente') else 100)] for k in ('id', 'tema', 'estado', 'texto', 'fecha', 'fuente', 'reemplaza')}
    return dict(proyecto=key, ficha=redact(match[1])[:1000] if match else None,
                decisiones=[brief(r) for r in confirmed[-3:]], pendientes=[brief(r) for r in pending[-1:]],
                total_decisiones=len(confirmed), total_pendientes=len(pending))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('command', choices=['ficha', 'decision', 'retomar'])
    parser.add_argument('input', help='archivo JSON UTF-8 para guardar, o nombre del proyecto para retomar')
    args = parser.parse_args()
    if args.command == 'retomar':
        result = retomar(args.input)
    else:
        payload = json.loads(Path(args.input).read_text(encoding='utf-8-sig'))
        result = ficha(payload) if args.command == 'ficha' else decision(payload)
    print(json.dumps(result, ensure_ascii=False, indent=2))
