"""Copia as fotos das cartas de um projeto, em dois tamanhos, para a pasta fotos-out.
Uso: python3 tools/fotos/fotos.py <projeto> [amostra]"""
import concurrent.futures as cf, io, json, os, re, sys, time, urllib.request
from PIL import Image
PROJ = int(sys.argv[1])
AMOSTRA = int(sys.argv[2]) if len(sys.argv) > 2 else 0
OUT = 'fotos-out'
SITE = f'https://vcardshow-fotos-{PROJ}.pages.dev/'
ORIGEM = {'~': 'https://www.pokemon-card.com/assets/images/card_images/large/',
          '^': 'https://hugofigueira.github.io/virtualcardshow/cartas/fotos/',
          '+': 'https://assets.tcgdex.net/en/', '*': 'https://www.cardtrader.com/uploads/blueprints/image/',
          '!': 'https://cdn.artofpkm.com/'}
nome = lambda k: re.sub(r'[^A-Za-z0-9-]', lambda m: '_%x' % ord(m[0]), k)
def origem(p):
    u = ORIGEM[p[0]] + p[1:] if p[0] in ORIGEM else p
    return u + '/high.webp' if p[0] == '+' else u
def ler(u, tentativas=3):
    if u.startswith(ORIGEM['^']):  # as nossas estão no repositório
        with open('cartas/fotos/' + u[len(ORIGEM['^']):], 'rb') as h: return h.read()
    for i in range(tentativas):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'card-photos/1.0'}), timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (403, 404): raise
        except Exception:
            pass
        time.sleep(2 * (i + 1))
    raise OSError('sem resposta')
def carta(t):
    l, ref, k, foto, v = t  # v: versão da foto, muda o nome do ficheiro quando a foto é trocada
    f = f'{l}/{ref}/{nome(k)}{f"-{v}" if v else ""}.webp'
    try:
        if not AMOSTRA:
            try:  # já copiada antes: reaproveita
                a, b = ler(SITE + f, 1), ler(SITE + 'm/' + f, 1)
                if a[:4] == b[:4] == b'RIFF': return gravar(f, a, b)
            except Exception:
                pass
        im = Image.open(io.BytesIO(ler(origem(foto)))).convert('RGBA')
        fundo = Image.new('RGB', im.size, (20, 20, 58)); fundo.paste(im, mask=im.getchannel('A'))
        r = []
        for w, q in ((500, 78), (245, 75)):
            j = fundo.copy(); j.thumbnail((w, 2000)); b = io.BytesIO(); j.save(b, 'WEBP', quality=q); r.append(b.getvalue())
        return gravar(f, *r)
    except Exception as e:
        return (t, str(e)[:80])
def gravar(f, a, b):
    for p, d in ((f, a), ('m/' + f, b)):
        os.makedirs(os.path.dirname(f'{OUT}/{p}'), exist_ok=True)
        with open(f'{OUT}/{p}', 'wb') as h: h.write(d)
plano = json.load(open('cartas/fotos.json'))
T = [(l, ref, k, c[3], c[4] if len(c) > 4 else 0) for l in plano for d in [json.load(open(f'cartas/{l}.json'))] for ref, n in plano[l].items() if n == PROJ for k, c in d.get(ref, {}).items() if c[3]]
if AMOSTRA: T = T[::max(1, len(T) // AMOSTRA)]
t0 = time.time()
with cf.ThreadPoolExecutor(10) as p: falhas = [x for x in p.map(carta, T) if x]
os.makedirs(OUT, exist_ok=True)
json.dump([[*t[:3], e] for t, e in falhas], open(f'{OUT}/falhas.json', 'w'))
open(f'{OUT}/404.html', 'w').write('404')
open(f'{OUT}/_headers', 'w').write('/*\n  Cache-Control: public, max-age=2592000\n  Access-Control-Allow-Origin: *\n  X-Robots-Tag: noindex\n')
mb = sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(OUT) for f in fs) / 1e6
print(f'::notice title=fotos {PROJ}::{len(T) - len(falhas)} de {len(T)} cartas, {mb:.0f} MB, {time.time() - t0:.0f} s, falhas: {[(t[0], t[3][:40], e) for t, e in falhas[:4]]}')
sys.exit(len(falhas) > len(T) * .03)
