// Imita a planilha Google para testar o Codigo.gs de verdade, junto com o site.
const fs = require('fs'), http = require('http'), vm = require('vm'), cr = require('crypto');
class R { constructor(s, r, c, n, m) { Object.assign(this, { s, r, c, n, m }); }
  getValues() { const o = []; for (let i = 0; i < this.n; i++) { o.push([]); for (let j = 0; j < this.m; j++) o[i].push((this.s.d[this.r - 1 + i] || [])[this.c - 1 + j] ?? ''); } return o; }
  setValues(v) { if (v.length !== this.n || v[0].length !== this.m) throw Error('tamanho'); v.forEach((l, i) => l.forEach((x, j) => { while (this.s.d.length < this.r + i) this.s.d.push([]); this.s.d[this.r - 1 + i][this.c - 1 + j] = x; })); return this; }
  setValue(v) { return this.setValues([[v]]); } }
['setNumberFormat', 'setFontSize', 'setFontWeight', 'setHorizontalAlignment', 'setVerticalAlignment', 'setBorder', 'setWrapStrategy'].forEach(k => R.prototype[k] = function () { return this; });
class S { constructor() { this.d = []; this.max = 1000; }
  getRange(r, c, n = 1, m = 1) { return new R(this, r, c, n, m); } getMaxRows() { return this.max; } setFrozenRows() {} setColumnWidth() {} getMaxColumns() { return 26; } insertColumnsAfter() {}
  getLastRow() { let n = this.d.length; while (n && !(this.d[n - 1] || []).some(x => x !== '' && x !== undefined)) n--; return n; }
  insertRowBefore(l) { while (this.d.length < l - 1) this.d.push([]); this.d.splice(l - 1, 0, []); } insertRowsAfter() {} deleteColumns(c, n) { this.d.forEach(l => l.splice(c - 1, n)); } deleteRow(l) { this.d.splice(l - 1, 1); } }
const ultimo = {}, ab = {}, ss = { getUrl: () => 'url', getSheetByName: n => ab[n] || null, insertSheet: n => ab[n] = new S() }, pr = {}, ca = {};
const by = b => [...b].map(x => x > 127 ? x - 256 : x);
const g = vm.createContext({ console: { ...console, warn() {}, error() {} }, JSON, SpreadsheetApp: { getActive: () => ss, flush() {}, BorderStyle: {}, WrapStrategy: {} },
  PropertiesService: { getScriptProperties: () => ({ getProperty: k => pr[k] || null, setProperty: (k, v) => pr[k] = v }) },
  CacheService: { getScriptCache: () => ({ get: k => ca[k] || null, put: (k, v) => ca[k] = v, remove: k => delete ca[k] }) },
  LockService: { getScriptLock: () => ({ waitLock() {}, releaseLock() {} }) },
  ContentService: { MimeType: {}, createTextOutput: t => ({ t, setMimeType() { return this; } }) },
  UrlFetchApp: { fetch: (u, o) => { let t, c = 200; if (u.includes('registro.br')) t = JSON.stringify({ status: /livre/.test(u) ? 2 : 0 });
      else if (u.includes('3.8')) { c = 404; t = ''; } else if (u.includes('tavily')) { ultimo.buscas = (ultimo.buscas || 0) + 1; ultimo.busca = JSON.parse(o.payload); t = JSON.stringify({ results: [{ title: 'W', url: 'https://pt.wikipedia.org/wiki/X', content: 'texto' }, { title: 'M', url: 'https://meuartigo.brasilescola.uol.com.br/x', content: 'texto' }, { title: 'F', url: 'https://falsogov.br/x', content: 'texto' }, { title: 'Bom', url: 'https://brasilescola.uol.com.br/biologia/x.htm', content: 'texto bom' }] }); }
      else if (/tira dúvidas/.test(o.payload)) { ultimo.duvida = JSON.parse(o.payload); const p = JSON.parse(ultimo.duvida.contents[0].parts[0].text); t = JSON.stringify({ candidates: [{ content: { parts: [{ text: JSON.stringify({ resposta: 'Resposta sobre ' + p.pergunta + '.', exemplo: 'Um exemplo.', fonte: p.trechos.length ? 1 : 7 }) }] } }] }); }
      else { ultimo.corpo = JSON.parse(o.payload); t = JSON.stringify({ candidates: [{ content: { parts: [{ text: JSON.stringify({ elogio: 'Sua opinião está clara.', cuidado: false, melhorar: ['Explique melhor o segundo motivo.'], trocas: [{ antes: 'Os ônibus demora', depois: 'Os ônibus demoram' }], notas: [120, 160, 9999, 130, 80].map(p => ({ pontos: p, comentario: 'Bom caminho.' })) }) }] } }] }); }
      return { getContentText: () => t, getResponseCode: () => c }; } },
  MailApp: { getRemainingDailyQuota: () => 100, sendEmail: (m, a, c) => { (ultimo.mail = ultimo.mail || []).push(typeof m === 'string' ? { to: m, subject: a, body: c } : m); } }, Session: { getEffectiveUser: () => ({ getEmail: () => 'dono@exemplo.com' }) },
  ScriptApp: { AuthMode: {}, requireAllScopes() {} }, Utilities: { sleep() {}, base64EncodeWebSafe: b => Buffer.from(b.map(x => x & 255)).toString('base64').replace(/\+/g, '-').replace(/\//g, '_'),  getUuid: () => cr.randomUUID(), formatDate: () => '22/12/2026 17:30', DigestAlgorithm: {}, Charset: {}, base64Encode: b => Buffer.from(b.map(x => x & 255)).toString('base64'),
    computeDigest: (a, t) => by(cr.createHash('sha256').update(t).digest()), computeHmacSha256Signature: (t, k) => by(cr.createHmac('sha256', k).update(t).digest()) } });
vm.runInContext(fs.readFileSync(__dirname + '/Codigo.gs', 'utf8'), g);
g.executar(); g.executar();
const post = o => JSON.parse(g.doPost({ postData: { contents: JSON.stringify(o) } }).t);
ab.KEY.d[1][1] = 'tecnica123'; ab.KEY.d[2][1] = 'shino12345'; pr.GEMINI_KEY = process.env.SEM_IA ? '' : 'x';
pr.TAVILY_KEY = pr.GEMINI_KEY;
module.exports = { post, ab, ca, g, pr, ultimo };
if (require.main === module) http.createServer((q, r) => {
  if (q.url === '/api') { let b = ''; q.on('data', x => b += x).on('end', () => { r.setHeader('Content-Type', 'application/json'); r.end(g.doPost({ postData: { contents: b } }).t); }); return; }
  if (q.url === '/abas') { r.end(JSON.stringify(Object.fromEntries(Object.entries(ab).map(([k, v]) => [k, v.d])))); return; }
  r.setHeader('Content-Type', 'text/html; charset=utf-8'); r.end(fs.readFileSync(__dirname + '/index.html', 'utf8').replace(/var API="[^"]*"/, 'var API="/api"'));
}).listen(8123);
