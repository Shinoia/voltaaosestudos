// Traz do Nobusão (pt.js) o curso de ler e escrever e confere as sílabas.
const fs=require('fs'),vm=require('vm');const c=vm.createContext({CURSOS:{}});vm.runInContext(fs.readFileSync('/home/claude/nb/pt.js','utf8'),c);const o=c.CURSOS.pt;let ruim=[],tipos={};
o.licoes.forEach((l,i)=>{l.i.forEach(([w,s])=>{const t=/^Frase|palavras?$/.test(s)?'frase':/^(família|as vogais)/i.test(s)?'familia':'palavra';tipos[t]=(tipos[t]||0)+1;if(t==='palavra'&&s.replace(/-/g,'').toLowerCase()!==w.toLowerCase().replace(/-/g,''))ruim.push([i+1,w,s]);if(t==='frase'&&+((s.match(/\d+/)||[0])[0])!==w.split(/\s+/).length)ruim.push([i+1,w,s])})});
console.log(tipos,'para conferir:',JSON.stringify(ruim));
fs.writeFileSync('/home/claude/site/alfa.js','var ALFA='+JSON.stringify({n:o.niveis.map(x=>x.n),l:o.licoes.map(l=>{const r={t:l.t,e:l.e,d:l.d,i:l.i};if(l.prova)r.p=1;if(l.txt)r.x=[l.txt.en,l.txt.q,l.txt.ok].concat(l.txt.w);return r})})+';\n');
