from playwright.sync_api import sync_playwright
import glob,json,subprocess,time,urllib.request
sv=subprocess.Popen(['node','servidor.js']); time.sleep(1.5); U='http://localhost:8123/'
AXE=open('/home/claude/node_modules/axe-core/axe.min.js').read()
try:
  with sync_playwright() as p:
    mudou=1
    try: b=p.chromium.launch()
    except Exception: b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    er=[]; busc=[]
    def wiki(rt):
        busc.append(rt.request.url)
        pg=[{'index':1,'title':'Jacobina','extract':'Jacobina é um município brasileiro do interior e centro-norte do estado da Bahia, com muitas serras.'},{'index':3,'title':'Clube Jacobino','extract':'O Clube Jacobino (em francês: Club des Jacobins) foi um grupo político da Revolução Francesa. O clube deve seu nome a um convento.'}] if 'jacobino' in rt.request.url else [{'index':1,'title':'Hipotenusa','extract':'Hipotenusa é o lado mais longo de um triângulo retângulo, oposto ao ângulo reto. Outra frase aqui.'}] if 'hipotenusa' in rt.request.url.lower() else []
        rt.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},content_type='application/json',body=json.dumps({'query':{'pages':pg}}) if pg else '{}')
    def nova():
        g=b.new_context(viewport={'width':360,'height':740}).new_page(); g.on('pageerror',lambda e:er.append(str(e))); g.route('**/*wikipedia.org/**',wiki); g.goto(U); return g
    g=nova(); print('sem login:',g.locator('h1').inner_text()); g.screenshot(path='/home/claude/7.png',full_page=True); w=b.new_page(viewport={'width':1900,'height':950}); w.goto(U); w.evaluate('contato()'); w.screenshot(path='/home/claude/c1.png')
    for t in ['apresenta()','entrar()','criar()','contato()','acessivel()','icone()','privacidade()']:
        w.evaluate(t); f=w.evaluate('[].filter.call(tela.querySelectorAll("*"),function(e){var r=e.getBoundingClientRect();return r.width&&(r.left<0||r.right>innerWidth)}).length')
        if f: print('elemento fora do lugar em',t,f)
    w.evaluate('apresenta()'); w.screenshot(path='/home/claude/8.png',full_page=True); w.close(); g.evaluate('licao(LICOES[0])'); g.wait_for_timeout(80); print('tentou abrir aula:',g.locator('h1').inner_text(), g.locator('.q').count())
    g.click('#bconta'); g.click('button:has-text("Criar conta")')
    g.fill('#nome','Márcia'); g.fill('#nick','marcia'); g.fill('#cel','11987654321'); g.fill('#cidade','Guarulhos - SP'); g.fill('#email','marcia@exemplo.com'); g.fill('#senha','estudar2027'); g.fill('#senha2','estudar2027'); g.check('text=Li e aceito'); g.locator('button.p',has_text='Criar conta').click()
    g.wait_for_selector('.capa'); print(g.locator('.etq').inner_text().replace('\n',' | ')); g.screenshot(path='/home/claude/1.png',full_page=True)
    print('conta nova começa em:',g.evaluate('ANO[proxima().s]'),'| com lição da 5ª:',g.evaluate('(function(){var f=D.feitas,l=lista(5,"mat")[0];D.feitas={};D.feitas[id(l)]=1;var r=proxima().s;D.feitas=f;return r})()'))
    g.evaluate('D.inicio=5;guarda();inicio()')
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
    h.evaluate('D.feitas={};D.st={mat:"0001000100"};inicio()'); print('fraco:',h.locator('.aviso h2').all_inner_texts()); h.click('text=Fazer exercícios extras'); print('reforço:',h.locator('.q').count())
    h.evaluate('D.feitas={};for(var i=0;i<6;i++)D.st[NIV[0][i]]="1111111111111111111011111110";inicio()'); print('90% sem lições:',h.locator('.aviso').count())
    h.evaluate('nivel(0).forEach(function(l){D.feitas[id(l)]=1});inicio()'); print('90%:',h.locator('.aviso h2').all_inner_texts()); h.click('text=Ver como fazer a prova'); print(h.locator('h1').inner_text())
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
    print('contas armadas erradas:',h.evaluate('''(function(){var r=[],n=0;function L(t){return t.trim().replace(/[^0-9]/g,"")}
      for(var i=0;i<6000;i++){var op=["mais","menos","vezes","dividir"][i%4],a=R(1,99999),b=op==="dividir"?R(1,99):op==="vezes"?R(1,999):R(0,a);if(op==="vezes"&&b>a){var k=a;a=b;b=k}
        var P=armada(op,a,b),u=P[P.length-1],d=u[0],v=op==="mais"?a+b:op==="menos"?a-b:op==="vezes"?a*b:Math.floor(a/b);
        var ach=op==="dividir"?d[1].split("|")[1].trim():L(d[d.length-1]);n++;if(+ach!==v||P.some(function(p){return /undefined|NaN/.test(p[0].join("")+p[1])||p[1].length<5}))r.push([op,a,b,v,ach]);
        P.forEach(function(p){(p[1].match(/\\d+(?: [-+×] \\d+)+ = \\d+/g)||[]).forEach(function(x){if(/\\.\\d/.test(x))return;var y=x.split(" = ");if(eval(y[0].replace(/×/g,"*"))!=+y[1]&&!/\\d\\.\\d/.test(p[1]))r.push(x)})})}
      return [n,r.slice(0,5)]})()'''))
    h.evaluate('contas("menos",502,167)'); [h.click('text=Próximo passo') for _ in range(2)]; h.screenshot(path='/home/claude/a1.png',full_page=True)
    h.evaluate('contas("dividir",936,4)'); [h.click('text=Próximo passo') for _ in range(5)]; h.screenshot(path='/home/claude/a2.png',full_page=True)
    h.evaluate('D.feitas={};D.testou=0;D.inicio=0;teste(0)'); h.click('text=Começar o teste')
    for et in range(3):
        for i in range(4):
            p=h.locator('.q p').nth(i).inner_text()[3:]
            c=h.evaluate('p=>{for(var i=0;i<LICOES.length;i++)for(var j=0;j<4;j++)if(LICOES[i].q[j][0]===p)return LICOES[i].q[j][1]}',p)
            bs=h.locator('.q').nth(i).locator('button').all(); ([x for x in bs if x.inner_text()==c][0] if et<2 else bs[3]).click()
        h.click('text=Continuar')
    print('teste:',h.locator('h1').inner_text(),'|',h.locator('main p').first.inner_text()); h.click('text=Começar por aqui'); print('começa em:',h.evaluate('proxima().s')); h.screenshot(path='/home/claude/a3.png',full_page=True)
    h.evaluate('contato()'); h.fill('#resp','11988887777'); h.fill('#msg','Como vejo minhas notas?'); h.click('text=Enviar mensagem'); h.wait_for_selector('text=Mensagem enviada'); print('contato enviado'); 
    r=h.evaluate('''async()=>{var S=0,er=[],tp={};function dorme(){return new Promise(function(r){setTimeout(r,0)})}
      for(var i=0;i<ALFA.l.length;i++){alfaTreino(i);for(var g=0;g<20;g++){var q=tela.querySelector(".q");if(!q)break;
        var ped=q.querySelector("h1").textContent,ms=q.querySelector(".pecas"),mudo=[].slice.call(tela.querySelectorAll("button")).length,l=ALFA.l[i];
        var su=q.querySelector(".som"),alvo=su?su.getAttribute("aria-label").replace(/^[^:]*: /,""):"";tp[ped.slice(0,18)]=(tp[ped.slice(0,18)]||0)+1;
        if(ms){var ps=null;ALFA.l.forEach(function(z){z.i.forEach(function(x){if(x[0]===alvo)ps=x})});var pc=tipoA(ps)==="frase"?ps[0].split(/\\s+/):ps[1].split("-");pc.forEach(function(p){var b=[].filter.call(ms.children,function(b){return !b.disabled&&b.textContent===p})[0];if(!b){er.push([i,alvo,"sem peça "+p]);return}b.click()})}
        else if(q.querySelector("#txt")){q.querySelector("#txt").value=alvo;[].filter.call(q.querySelectorAll("button"),function(b){return b.textContent==="Conferir"})[0].click()}
        else{var bs=[].slice.call(q.querySelectorAll("button.l"));if(bs.length!==3||new Set(bs.map(function(b){return b.textContent})).size!==3)er.push([i,ped,"opções "+bs.length]);var c=l.x&&ped===l.x[1]?l.x[2]:/figura/.test(ped)?null:alvo;var em=q.querySelector(".emo.so");if(c===null)ALFA.l.forEach(function(z){z.i.forEach(function(x){if(x[2]===em.textContent&&bs.some(function(b){return b.textContent===x[0]}))c=x[0]})});var b=bs.filter(function(b){return b.textContent===c})[0];if(!b){er.push([i,ped,c]);bs[0].click()}else b.click()}
        S++;var ok=/Certo!/.test(q.textContent);if(!ok)er.push([i,ped,alvo,"não deu certo"]);var p=[].filter.call(q.querySelectorAll("button.p"),function(b){return /Próximo|resultado/.test(b.textContent)})[0];if(!p){er.push([i,ped,"sem próximo"]);break}p.click()}
        if(!D.feitas["A"+i])er.push([i,"não ficou feita"])}
      await dorme();return [S,alfaFeitas(),tp,er.slice(0,8)]}'''); print('ler e escrever:',r)
    h.evaluate('D.feitas={}')
    h.evaluate('licao(LICOES.filter(function(l){return l.t==="Teorema de Pitágoras"})[0])'); print('botões de ajuda:',h.locator('.ajb').count())
    q=h.locator('.q').first; q.locator('.ajb').click(); print('sugestões:',q.locator('.ajp button').all_inner_texts())
    for w in ['O que é hipotenusa?','catetu','abacaxi','jacobino','']:
        q.locator('.aj input').fill(w); q.locator('.aj > button.p').click(); print(repr(w),'->',q.locator('.aj [role=status]').inner_text().replace('\n',' | ')[:170])
    q.locator('.aj input').fill('hipotenusa'); q.locator('.aj input').press('Enter'); q.screenshot(path='/home/claude/vis/aj.png'); print('ajuda não responde a pergunta:',q.locator('button.ok').count()==0)
    q.locator('.aj button:has-text("Ver como faz a conta")').click(); print('conta:',q.locator('.aj h3').all_inner_texts(), 'passos',q.locator('.pas li').count())
    for w in ['jacobino','por que o céu é azul?','6 x 4','47 : 5','quanto é 10 - 2,5?','zzqqx']:
        q.locator('.aj input').fill(w); q.locator('.aj > button.p').click(); h.wait_for_timeout(250); h.wait_for_timeout(50); print('dúvida',repr(w),'->',q.locator('.aj [role=status]').inner_text().replace('\n',' | ')[:230])
    h.evaluate('window._api=API;API=""')
    for w in ['jacobino','por que o céu é azul?','hipotenusa']:
        q.locator('.aj input').fill(w); q.locator('.aj > button.p').click(); h.wait_for_timeout(250); print('sem planilha',repr(w),'->',q.locator('.aj [role=status]').inner_text().replace('\n',' | ')[-230:])
    h.evaluate('API=_api;inicio()'); h.click('text=Tirar dúvida'); h.locator('.aj input').fill('O que é mitocôndria?'); h.locator('.aj > button.p').click(); h.wait_for_timeout(300); h.screenshot(path='/home/claude/vis/duv.png',full_page=True)
    h.evaluate('D.st={};licao(lista(1,"mat")[0])'); [x.locator('button').first.click() for x in h.locator('.q').all()]; print('1ª série não conta:',h.evaluate('JSON.stringify(D.st)')); h.screenshot(path='/home/claude/vis/b1.png',full_page=True)
    h.evaluate('licao(lista(5,"mat")[0])'); h.click('text=Quero me aprofundar'); h.screenshot(path='/home/claude/vis/fu.png',full_page=True)
    print('fundo:',h.evaluate('''function(){var n=0,r=[];LICOES.forEach(function(l){if(l.s<5)return;licao(l);var b=[].filter.call(tela.querySelectorAll("button"),function(x){return x.textContent.indexOf("Quero me aprofundar")>=0})[0];if(!b){r.push(id(l));return}b.click();n++;if(!/Desafio: /.test(tela.textContent)||document.documentElement.scrollWidth>innerWidth)r.push(l.t)});return[n,r]}'''))
    for alvo,n in [('1',4),('4',2)]:
        h.evaluate('D.feitas={};D.testou=0;D.inicio=0;teste(0)'); h.click('text=Começar o teste'); e=0
        while h.locator('text=Continuar').count():
            bom=(alvo=='4' and e>=1)
            for i in range(4):
                p=h.locator('.q p').nth(i).inner_text()[3:]; c=h.evaluate('p=>{for(var i=0;i<LICOES.length;i++)for(var j=0;j<4;j++)if(LICOES[i].q[j][0]===p)return LICOES[i].q[j][1]}',p)
                bs=h.locator('.q').nth(i).locator('button').all(); c=c if any(x.inner_text()==c for x in bs) else print('REPETIDA',p,c,[x.inner_text() for x in bs]); [x for x in bs if (x.inner_text()==c)==bom or (bom and c is None) and x.inner_text() not in ('Ouvir','Preciso de ajuda')][0].click()
            h.click('text=Continuar'); e+=1
        print('teste desce, etapas',e,'|',h.locator('h1').inner_text(),'|',h.locator('main p').first.inner_text())
    h.evaluate('D.inicio=1;inicio()'); h.screenshot(path='/home/claude/vis/ini.png',full_page=True)
    print('ajuda em tudo:',h.evaluate('''function(){var r=[],tot=0;function v(n){var a=tela.querySelectorAll(".ajb");for(var i=0;i<a.length;i++)a[i].click();tot+=a.length;if(tela.querySelectorAll(".q").length>a.length)r.push(n);if(document.documentElement.scrollWidth>innerWidth)r.push(["largo",n])}
      LICOES.forEach(function(l){licao(l);v(l.t)});VEST.forEach(function(x){umVest(x);v(x.id)});for(var t in TREINO){treinar(t);v(t)};mais(LICOES[20]);v("mais");reforco("mat",0);v("reforco");return [tot,r.slice(0,6)]}'''))
    print('todas as explicações:',h.evaluate('''function(){var n=0,r=[];limpa("Contato",contato);AJUDA.forEach(function(a){tela.innerHTML="";explica(a,el("div","","aj"));n++;if(document.documentElement.scrollWidth>innerWidth||/undefined/.test(tela.textContent))r.push(a[0])});return [n,r]}'''))
    h.evaluate('licao(LICOES[60])'); h.locator('.q .ajb').first.click(); h.evaluate(AXE); print('acessibilidade da ajuda:',h.evaluate('axe.run().then(function(r){return r.violations.map(function(v){return v.id})})'))
    h.evaluate('redacao()'); h.click('text=Aprender passo a passo')
    for i in range(8):
        h.locator('.q button').first.click(); h.screenshot(path='/home/claude/2.png',full_page=True) if i==3 else 0
        h.locator('button.p').last.click()
    print('após os 8 passos:',h.locator('h1').inner_text()); h.click('text=transporte público')
    for i in range(7): h.fill('#txt',f'Este é o trecho {i}. A cidade precisa de mais ônibus e isso ajuda quem trabalha longe de casa todos os dias.'); h.locator('button.p').last.click()
    print('texto juntado:',h.input_value('#txt').count('trecho'),'partes'); h.click('text=Receber minha nota'); h.wait_for_selector('text=Sua nota'); print(h.locator('h2',has_text='Sua nota').inner_text()); h.screenshot(path='/home/claude/4b.png',full_page=True)
    h.evaluate('parcial("A cidade precisa de ônibus. "+"palavra ".repeat(160),el("div"))'); print(h.locator('h2',has_text='Nota da estrutura').inner_text())
    T=['alfa()','alfaNivel(0)','alfaLicao(1)','alfaLicao(100)','alfaPasso(1,[exA(ALFA.l[1].i[0],1,1)],0,0)','alfaPasso(17,[{t:"escrever",x:ALFA.l[17].i[0],i:17}],0,0)','contato()','contas()','contas("dividir",4705,23)','teste(0)','teste(5,0)','resultado(7,9,12)','icone()','apresenta()','redacao()','passo(3)','temas(true)','guia(1,3)','inicio()','entrar()','criar()','minha()','acessivel()','progresso()','serie(5)','licao(LICOES[0])','tirar()','serie(1)','treinos()','aprofunda(lista(5,"mat")[0],el("div","","folha"));tela.lastChild.querySelector(".ajb").click()','simulados()','simulado(0)','simulado(1)','serie(10)','tema(0)','prova(1)','privacidade()','vestibular()','umVest(VEST[0])']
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
