"""Distribui os sets pelos projetos do Cloudflare Pages (limite de 20.000 ficheiros cada, 2 por carta).
Um set nunca muda de projeto; os novos entram onde houver espaço. Uso: python3 tools/fotos/plano.py"""
import json, os
MAX = 9500
F = 'cartas/fotos.json'
plano = json.load(open(F)) if os.path.exists(F) else {}
cartas = {l: json.load(open(f'cartas/{l}.json')) for l in ('en', 'jp', 'cn', 'tw')}
usados = {}
for l, sets in plano.items():
    for ref, n in sets.items():
        usados[n] = usados.get(n, 0) + len(cartas[l].get(ref, {}))
for l, sets in cartas.items():
    for ref, c in sets.items():
        if ref in plano.setdefault(l, {}):
            continue
        n = 1
        while usados.get(n, 0) + len(c) > MAX:
            n += 1
        plano[l][ref] = n
        usados[n] = usados.get(n, 0) + len(c)
json.dump(plano, open(F, 'w'), separators=(',', ':'))
print(usados)
