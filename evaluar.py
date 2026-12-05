"""Comprueba respuestas esperadas y procedencia sin cargar historiales."""
import json
from pathlib import Path
from gestionar import ROOT, today, atomic_write
from memoria import search

def evaluate(cases, searcher=search):
    results = []
    for case in cases:
        matches = searcher(case['pregunta'])
        found = next((r for r in matches if r['source'].startswith('Decisiones.md#')
                      and all(word.casefold() in r['text'].casefold() for word in case['esperado'])), None)
        results.append(dict(pregunta=case['pregunta'], correcto=bool(found),
                            fuente=found['source'] if found else None,
                            limites_ok=len(matches) <= 5 and all(len(r['text']) <= 1000 for r in matches)))
    return dict(fecha=today(), aprobadas=sum(r['correcto'] and r['limites_ok'] for r in results),
                total=len(results), resultados=results)

if __name__ == '__main__':
    result = evaluate(json.loads((ROOT / 'Pruebas.json').read_text(encoding='utf-8-sig')))
    atomic_write(ROOT / 'evaluacion-ultima.json', json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result['aprobadas'] == result['total'] else 1)
