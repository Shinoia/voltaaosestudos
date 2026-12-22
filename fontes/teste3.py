from playwright.sync_api import sync_playwright
import glob,json,subprocess,time,urllib.request
sv=subprocess.Popen(['node','servidor.js']); time.sleep(1.5); U='http://localhost:8123/'
AXE=open('/home/claude/node_modules/axe-core/axe.min.js').read()
try:
  with sync_playwright() as p:
    try: b=p.chromium.launch()
    except Exception: b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    er=[]
    def nova():
        g=b.new_context(viewport={'width':360,'height':740}).new_page(); g.on('pageerror',lambda e:er.append(str(e))); g.goto(U); return g
    g=nova(); print('sem login:',g.locator('h1').inner_text()); g.screenshot(path='/home/claude/7.png',full_page=True); w=b.new_page(viewport={'width':1100,'height':900}); w.goto(U); w.screenshot(path='/home/claude/8.png',full_page=True); w.close(); g.evaluate('licao(LICOES[0])'); g.wait_for_timeout(80); print('tentou abrir aula:',g.locator('h1').inner_text(), g.locator('.q').count())
    g.click('#bconta'); g.click('button:has-text("Criar conta")')
    g.fill('#nome','Márcia'); g.fill('#nick','marcia'); g.fill('#cel','11987654321'); g.fill('#senha','estudar2027'); g.fill('#senha2','estudar2027'); g.check('text=Li e aceito'); g.locator('button.p',has_text='Criar conta').click()
    g.wait_for_selector('.capa'); print(g.locator('.etq').inner_text().replace('\n',' | ')); g.screenshot(path='/home/claude/1.png',full_page=True)
    g.click('text=Começar:')
    for i in range(4):
        c=g.evaluate('i=>lista(5,"por")[0].q[i][1]',i); [x for x in g.locator('.q').nth(i).locator('button').all() if x.inner_text()==c][0].click()
    g.wait_for_timeout(4600); print('rodapé:',g.locator('#salvo').inner_text())
    h=nova(); h.click('text=Já tenho conta'); h.fill('#nick','marcia'); h.fill('#senha','estudar2027'); h.locator('button.p').click(); h.wait_for_selector('.capa'); print('outro aparelho:',h.locator('.etq').inner_text().split('\n')[-1])
    h.click('#bconta'); h.fill('#sa','estudar2027'); h.fill('#senha','outrasenha1'); h.fill('#senha2','outrasenha1'); h.click('button:has-text("Trocar a senha")'); h.wait_for_selector('text=Senha trocada'); print('trocou a senha')
    g.reload(); g.wait_for_selector('text=Entre de novo'); print('primeiro aparelho pediu para entrar de novo')
    # errou tudo: extras
    h.evaluate('licao(lista(5,"geo")[0])')
    for i in range(4):
        c=h.evaluate('i=>lista(5,"geo")[0].q[i][1]',i); [x for x in h.locator('.q').nth(i).locator('button').all() if x.inner_text()!=c][0].click()
    h.click('text=Fazer os extras'); print('extras:',h.locator('.q').count()); h.screenshot(path='/home/claude/2.png',full_page=True)
    # aluno fraco e aluno 90%
    h.evaluate('D.feitas={};D.st={mat:"0001000100"};inicio()'); print('fraco:',h.locator('.aviso h2').inner_text()); h.click('text=Fazer exercícios extras'); print('reforço:',h.locator('.q').count())
    h.evaluate('D.feitas={};for(var i=0;i<6;i++)D.st[NIV[0][i]]="1111111111111111111011111110";inicio()'); print('90% sem lições:',h.locator('.aviso').count())
    h.evaluate('nivel(0).forEach(function(l){D.feitas[id(l)]=1});inicio()'); print('90%:',h.locator('.aviso h2').inner_text()); h.click('text=Ver como fazer a prova'); print(h.locator('h1').inner_text())
    h.evaluate('inicio();prova(0)'); h.go_back(); h.wait_for_timeout(100); print('botão voltar do celular ->',h.locator('h1').inner_text()); h.evaluate('D.feitas={};serie(6)'); h.screenshot(path='/home/claude/3.png',full_page=True)
    print('extras em todas:',h.evaluate('LICOES.every(function(l){return extras(l).length>=4&&extras(l).every(function(q){return q.p&&q.o.length>1&&q.o.indexOf(q.c)>=0})})'))
    h.evaluate('LICOES.forEach(function(l){D.feitas[id(l)]=1});NIV[1].forEach(function(m){D.st["M"+m]="11111111111111111111"});inicio()'); h.click('text=Ver como fazer a prova'); print('médio pronto:','18 anos' in h.locator('main').inner_text())
    h.evaluate('D.st.Mfis="0000100001";D.st.Mbio="0000000000111111";inicio()'); print('médio fraco:',h.locator('.aviso h2').all_inner_texts()); h.click('text=Fazer exercícios extras'); print(h.locator('.q').count())
    h.evaluate('simulado(1)'); print('simulado médio:',h.locator('.q').count())
    for i in range(36): h.locator('.q').nth(i).locator('button').first.click()
    h.click('text=Terminar e corrigir'); print(h.locator('h1').inner_text()); h.evaluate('progresso()'); print(h.locator('.folha').last.inner_text())
    print('treinos ruins:',h.evaluate('''(function(){var r=[],n=0;for(var t in TREINO)for(var i=0;i<300;i++){var q=TREINO[t]();if(q.length!=5||q.some(function(x){return x===undefined||/NaN|undefined/.test(x)})||q[1]==q[2]||q[1]==q[3]||q[2]==q[3])r.push(q);(q[4].match(/(-?[\\d.]+(?: [-+×÷] [\\d.]+)+) = (-?[\\d.]+)/g)||[]).forEach(function(x){n++;var a=x.replace(/\\.$/,"").replace(/\\./g,"").split(" = ");if(eval(a[0].replace(/×/g,"*").replace(/÷/g,"/"))!=+a[1])r.push(x)})}return [Object.keys(TREINO).length,n,r.slice(0,4)]})()'''))
    print('lições:',h.evaluate('ordem().length+" "+LICOES.length+" "+LICOES.every(function(l){return NOME[l.m]&&IC[l.m]})+" ids "+Object.keys(LICOES.reduce(function(o,l){o[id(l)]=1;return o},{})).length'), 'treino órfão:',h.evaluate('Object.keys(TREINO).filter(function(t){return !LICOES.some(function(l){return l.t===t})})'))
    h.evaluate('D.feitas={};D.erros=[];D.st={};serie(10)'); h.screenshot(path='/home/claude/3.png',full_page=True)
    h.evaluate('redacao()'); h.click('text=Aprender passo a passo')
    for i in range(8):
        h.locator('.q button').first.click(); h.screenshot(path='/home/claude/2.png',full_page=True) if i==3 else 0
        h.locator('button.p').last.click()
    print('após os 8 passos:',h.locator('h1').inner_text()); h.click('text=transporte público')
    for i in range(7): h.fill('#txt',f'Este é o trecho {i}. A cidade precisa de mais ônibus e isso ajuda quem trabalha longe de casa todos os dias.'); h.locator('button.p').last.click()
    print('texto juntado:',h.input_value('#txt').count('trecho'),'partes'); h.click('text=Receber minha nota'); h.wait_for_selector('text=Sua nota'); print(h.locator('h2',has_text='Sua nota').inner_text()); h.screenshot(path='/home/claude/4b.png',full_page=True)
    h.evaluate('parcial("A cidade precisa de ônibus. "+"palavra ".repeat(160),el("div"))'); print(h.locator('h2',has_text='Nota da estrutura').inner_text())
    T=['apresenta()','redacao()','passo(3)','temas(true)','guia(1,3)','inicio()','entrar()','criar()','minha()','acessivel()','progresso()','serie(5)','licao(LICOES[0])','simulados()','simulado(0)','simulado(1)','serie(10)','tema(0)','prova(1)','privacidade()','vestibular()','umVest(VEST[0])']
    h.evaluate(AXE+';0'); bad={}
    for modo in ['','noite','contraste','dalt']:
        h.evaluate('m=>{["noite","contraste","dalt"].forEach(function(k){liga(k,false)});if(m)liga(m,true)}',modo)
        for t in T:
            h.evaluate(t)
            if t.startswith('umVest') or t.startswith('licao'): h.locator('.q button').first.click()
            for v in h.evaluate('axe.run(document,{runOnly:["wcag2a","wcag2aa","wcag21aa","wcag22aa"]}).then(r=>r.violations.map(v=>[v.id,v.nodes[0].html.slice(0,140),(v.nodes[0].any[0]||{}).message]))'): bad.setdefault((modo,v[0]),(t,v[1],v[2]))
    print('acessibilidade, falhas:',len(bad)); [print(k,v) for k,v in bad.items()]
    h.evaluate('liga("dalt",false);liga("noite",true);inicio()'); h.screenshot(path='/home/claude/4.png',full_page=True)
    for f in ('0','2'):
        h.evaluate('f=>raiz.setAttribute("data-fonte",f)',f)
        for t in T:
            h.evaluate(t); w=h.evaluate('document.documentElement.scrollWidth-innerWidth')
            if w>0: print('sobra lateral',f,t,w)
    adm=json.load(urllib.request.urlopen(U+'abas'))['KEY'][2]
    a=nova(); a.click('text=Já tenho conta'); a.fill('#nick','shino'); a.fill('#senha',adm[1]); a.locator('button.p').click(); a.wait_for_selector('.capa'); a.click('text=Progresso de todas'); a.click('text=(marcia)'); a.fill('#senha','novissima1'); a.click('text=Gravar senha nova'); a.wait_for_selector('text=(marcia)'); print('painel:',a.locator('button.l').first.inner_text()); a.click('text=(marcia)'); a.screenshot(path='/home/claude/6.png',full_page=True)
    d=b.new_page(viewport={'width':1100,'height':760}); d.goto('file:///home/claude/site/demonstracao.html'); d.wait_for_selector('.capa'); d.screenshot(path='/home/claude/5.png')
    print('erros js:',er); b.close()
finally: sv.kill()
