"""Catálogo transaccional y búsqueda semántica local de referencias breves."""
import argparse
import hashlib
import json
import re
import sqlite3
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODEL = 'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'

class Connection(sqlite3.Connection):
    def __exit__(self, *args):
        try:
            return super().__exit__(*args)
        finally:
            self.close()

def redact(text):
    patterns = [
        r'\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}|AKIA[A-Z0-9]{16})\b',
        r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----[\s\S]*?-----END (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
        r'(?im)((?:api[_ -]?key|access[_ -]?token|password|contrase[nñ]a|secret)\s*[:=]\s*)[\"\']?[^\s\"\'`,;]{8,}',
        r'(?i)(Authorization\s*:\s*Bearer\s+)[A-Za-z0-9._~+/-]{12,}',
    ]
    for i, pattern in enumerate(patterns):
        text = re.sub(pattern, (lambda m: m.group(1) + '[REDACTADO]') if i >= 2 else '[REDACTADO]', text)
    return text

def connect(root=ROOT):
    db = sqlite3.connect(root / 'catalogo.sqlite', timeout=30, factory=Connection)
    db.execute('PRAGMA journal_mode=WAL')
    db.execute('CREATE TABLE IF NOT EXISTS chats (source TEXT, id TEXT, data TEXT NOT NULL, PRIMARY KEY(source,id))')
    db.execute('CREATE TABLE IF NOT EXISTS embeddings (key TEXT PRIMARY KEY, digest TEXT, vector TEXT)')
    return db

def upsert(db, item):
    item = json.loads(redact(json.dumps(item, ensure_ascii=False)))
    db.execute('INSERT INTO chats VALUES(?,?,?) ON CONFLICT(source,id) DO UPDATE SET data=excluded.data',
               (item.get('source', item.get('kind', 'unknown')), item['id'], json.dumps(item, ensure_ascii=False)))

def migrate(root=ROOT):
    with connect(root) as db:
        if not db.execute('SELECT 1 FROM chats LIMIT 1').fetchone():
            path = root / 'catalogo.json'
            if path.exists():
                for item in json.loads(path.read_text(encoding='utf-8-sig')):
                    upsert(db, item)

def sync(root=ROOT):
    migrate(root)
    source = Path('C:/Users/guada/.gemini/antigravity/conversation_summaries.db')
    if not source.exists():
        return
    with sqlite3.connect(source.as_uri() + '?mode=ro', uri=True, timeout=30, factory=Connection) as src:
        rows = src.execute('SELECT conversation_id,title,preview,status,last_modified_time FROM conversation_summaries').fetchall()
    with connect(root) as db:
        for cid, title, preview, status, modified in rows:
            upsert(db, dict(id=cid, source='antigravity', title=(title or '')[:200],
                            summary=(preview or '')[:900], status=status, updatedAt=modified,
                            evidence='metadatos; sin confirmar', url='antigravity://conversations/' + cid))
    # Nunca sobrescribir notas, índices manuales o decisiones.

def documents(root=ROOT, project=None):
    from gestionar import RECORD, CARD, records, slug
    project = slug(project) if project else None
    path = root / 'Decisiones.md'
    if path.exists():
        content = path.read_text(encoding='utf-8-sig')
        for item in records(content):
            if item['estado'] == 'vigente' and (not project or item['proyecto'] in (project, 'global')):
                text = f"{item['proyecto']} / {item['tema']}: {item['texto']}\nFecha: {item['fecha']} · Fuente: {item['fuente']}"
                yield f"Decisiones.md#{item['id']}", redact(text)[:1200], 'decisión vigente; fuente registrada'
        legacy = RECORD.sub('', content) if not project else ''
        for i, paragraph in enumerate(legacy.split('\n\n')):
            if paragraph.strip().startswith('- ') and 'Histórica; sustituida' not in paragraph:
                yield f'Decisiones.md#{i}', redact(paragraph.strip())[:1200], 'decisión registrada; comprobar fecha y fuente'
    for path in sorted((root / 'Proyectos').glob('*.md')):
        if not project or slug(path.stem) == project:
            match = CARD.search(path.read_text(encoding='utf-8-sig'))
            if match:
                yield f'Proyectos/{path.name}#ficha', redact(path.stem + '\n' + match[1])[:1200], 'ficha de proyecto; síntesis auxiliar'
    with connect(root) as db:
        for source, cid, data in db.execute('SELECT source,id,data FROM chats ORDER BY source,id'):
            item = json.loads(data)
            if project and item.get('project') != project:
                continue
            yield f'{source}:{cid}', redact(str(item.get('title') or '')[:200] + '\n' + str(item.get('summary') or '')[:900]), 'referencia histórica; NO es decisión confirmada'

@lru_cache(maxsize=1)
def embedding_model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(MODEL, local_files_only=True)

def search(query, root=ROOT, project=None):
    import numpy as np
    migrate(root)
    docs = list(documents(root, project))
    model = embedding_model()
    vectors = []
    pending = []
    with connect(root) as db:
        for key, text, _ in docs:
            digest = hashlib.sha256((MODEL + text).encode()).hexdigest()
            row = db.execute('SELECT digest,vector FROM embeddings WHERE key=?', (key,)).fetchone()
            if row and row[0] == digest:
                vector = json.loads(row[1])
            else:
                vector = None
                pending.append((len(vectors), key, digest, text))
            vectors.append(vector)
    if pending:
        encoded = model.encode([p[3] for p in pending], normalize_embeddings=True, batch_size=32)
        # Calcular embeddings fuera de la transacción: no bloquear sincronizadores.
        with connect(root) as db:
            for (i, key, digest, _), vector in zip(pending, encoded):
                vectors[i] = vector.tolist()
                db.execute('INSERT OR REPLACE INTO embeddings VALUES(?,?,?)', (key, digest, json.dumps(vectors[i])))
    if not docs:
        return []
    scores = np.asarray(vectors) @ model.encode(redact(query), normalize_embeddings=True)
    ranked = scores.argsort()[::-1]
    # Las referencias numerosas nunca deben desplazar todas las decisiones.
    decisions = [i for i in ranked if docs[i][0].startswith('Decisiones.md#')][:3]
    references = [i for i in ranked if not docs[i][0].startswith('Decisiones.md#')][:5-len(decisions)]
    return [dict(source=docs[i][0], status=docs[i][2], score=round(float(scores[i]), 3), text=docs[i][1][:1000])
            for i in decisions + references]

def sanitize(root=ROOT):
    changed = 0
    for path in list(root.rglob('*.md')) + list(root.glob('*.json')):
        before = path.read_text(encoding='utf-8-sig')
        after = redact(before)
        if before != after:
            path.write_text(after, encoding='utf-8')
            changed += 1
    return changed

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('command', choices=['sync', 'search', 'sanitize'])
    parser.add_argument('query', nargs='?')
    parser.add_argument('--project', help='Limitar decisiones y fichas al proyecto y preferencias globales')
    args = parser.parse_args()
    if args.command == 'sync':
        sync()
    elif args.command == 'sanitize':
        print(json.dumps({'archivos_saneados': sanitize()}))
    else:
        if not args.query:
            parser.error('search requiere una consulta')
        print(json.dumps(search(args.query, project=args.project), ensure_ascii=False, indent=2))
