# Dados das cartas

Um ficheiro por idioma: `{código do set: cartas}`. Cada carta: `número: [número impresso, nome, raridade, foto]`. `~` é o início do endereço das fotos (`FOTOJP` no `index.html`). `^` são as fotos guardadas em `fotos/` (`FOTOS`), `+` as da TCGdex `*` as do CardTrader e `!` as do artofpkm (ver `fotoDe`).

- `jp.json`: a partir de [type-null/PTCG-database](https://github.com/type-null/PTCG-database) (MIT), com raridades em falta completadas pela [TCGdex](https://github.com/tcgdex/cards-database) (MIT).
- `cn.json` (chinês simplificado): a partir de [zsjy947/PTCG-card-data](https://github.com/zsjy947/PTCG-card-data) (CC0). Fotos do CardTrader.
- `tw.json` (chinês tradicional): 70 sets de Sword & Shield em diante. Imagens do artofpkm (com autorização); números e raridades lidos nas cartas, nomes ingleses a partir da carta japonesa com a mesma ilustração.
- 62 sets antigos e promocionais (índice com o código em maiúsculas, ex.: `PCG4`) vêm do CardTrader. `SN-01` são cartas sem número impresso.
- `sets.json`: nome de cada set, para a página "Cartas do site" do admin. Feito por `tools/montra/sets.js` a partir do `SETDB` do `index.html`.
- `en.json`: nomes, números e fotos da [TCGdex](https://github.com/tcgdex/cards-database) (MIT); fotos em falta do CardTrader. A raridade vem da TCGdex quando a carta é adicionada.

Os dados foram convertidos em 2026-12-21. Os nomes ingleses das cartas japonesas foram gerados a partir do número da Pokédex e do nome original; quando não foi possível, fica o nome original.

## Licenças MIT

### PTCG-database
```
MIT License

Copyright (c) 2025 Weihang Ren

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.```

### TCGdex
```
MIT License

Copyright (c) 2021 TCGdex

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
```
