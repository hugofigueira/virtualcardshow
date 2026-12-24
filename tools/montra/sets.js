// Nomes dos sets e coleções para o admin: node tools/montra/sets.js cartas/sets.json (correr quando se junta um set ao SETDB do index.html)
const fs=require('fs'),h=fs.readFileSync('index.html','utf8');
function ler(nome){const i=h.indexOf(`const ${nome}={`)+`const ${nome}=`.length;let j=i,n=0,q='';for(;;j++){const c=h[j];if(q){if(c==='\\')j++;else if(c===q)q='';continue}if(c==='"'||c==="'")q=c;else if('{['.includes(c))n++;else if('}]'.includes(c)&&!--n)break}return new Function('return '+h.slice(i,j+1))()}
const D=ler('SETDB'),E=ler('ERAS'),o={eras:{}};
for(const [k,g] of Object.entries(D)){const l=k.toLowerCase();o[l]={};o.eras[l]=[];for(const [era,a] of g){const x=a.filter(s=>s[2]);for(const [,n,r] of x)o[l][r]=n;if(x.length)o.eras[l].push([era,(E[k]||{})[era]||'',x.map(([c,,r])=>[c,r])])}}
fs.writeFileSync(process.argv[2],JSON.stringify(o));console.log(Object.keys(D).map(k=>k+Object.keys(o[k.toLowerCase()]).length).join(' '))
