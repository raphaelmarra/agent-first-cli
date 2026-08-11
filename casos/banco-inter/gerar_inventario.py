import json, csv, glob, os

rows = []
METHODS = ('get', 'post', 'put', 'patch', 'delete', 'head', 'options')
for f in sorted(glob.glob('specs/*.json')):
    key = os.path.basename(f).replace('.json', '')
    spec = json.load(open(f, encoding='utf-8'))
    domain = spec.get('info', {}).get('title', key)
    for path, item in spec.get('paths', {}).items():
        for meth, op in item.items():
            if meth not in METHODS:
                continue
            opid = op.get('operationId', '') if isinstance(op, dict) else ''
            tags = ';'.join(op.get('tags', [])) if isinstance(op, dict) else ''
            rows.append({
                'id': opid or f'{meth.upper()} {path}',
                'method': meth.upper(),
                'path': path,
                'domain': f'{domain} / {tags}' if tags else domain,
                'source': key,
                'confidence': 'alta',
            })

with open('inventario.csv', 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.DictWriter(fh, fieldnames=['id', 'method', 'path', 'domain', 'source', 'confidence'])
    w.writeheader()
    w.writerows(rows)

print('total operacoes:', len(rows))
from collections import Counter
print(Counter(r['source'] for r in rows))
