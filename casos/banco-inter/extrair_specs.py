import re, json, os

data = open('main.bundle.js', encoding='utf-8').read()
BS = chr(92); SQ = chr(39)

def scan_sq_string(start):  # start = index of opening '
    i = start + 1
    while i < len(data):
        c = data[i]
        if c == BS:
            i += 2
            continue
        if c == SQ:
            return data[start + 1:i], i + 1
        i += 1
    return None, None

def js_unescape(s):
    out = []
    i = 0
    simple = {'n': '\n', 't': '\t', 'r': '\r', 'b': '\b', 'f': '\f', 'v': '\v', '0': '\0'}
    while i < len(s):
        c = s[i]
        if c != BS:
            out.append(c); i += 1; continue
        n = s[i+1]
        if n == 'x':
            out.append(chr(int(s[i+2:i+4], 16))); i += 4
        elif n == 'u':
            out.append(chr(int(s[i+2:i+6], 16))); i += 6
        elif n in simple:
            out.append(simple[n]); i += 2
        else:
            out.append(n); i += 2  # covers \\, \', \", etc.
    return ''.join(out)

specs = {}
for m in re.finditer(r"JSON\.parse\('", data):
    raw, end = scan_sq_string(m.end() - 1)
    if raw is None:
        continue
    text = js_unescape(raw)
    try:
        obj = json.loads(text)
    except Exception as e:
        continue
    plugin = obj.get('docusaurus-plugin-redoc', {})
    for key, entry in plugin.items():
        spec = entry.get('spec')
        if not spec or 'openapi' not in spec:
            continue
        title = spec.get('info', {}).get('title', key)
        npaths = len(spec.get('paths', {}))
        nops = sum(1 for p in spec.get('paths', {}).values()
                   for k in p if k in ('get','post','put','patch','delete','head','options'))
        print(f'{key} | {title} | paths: {npaths} | ops: {nops}')
        if key not in specs or npaths > specs[key][1].get('paths') and False:
            pass
        specs[key] = (title, spec)

os.makedirs('specs', exist_ok=True)
for key, (title, spec) in specs.items():
    fname = re.sub(r'[^a-z0-9]+', '-', key.lower()).strip('-')
    p = f'specs/{fname}.json'
    json.dump(spec, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('saved', p)
