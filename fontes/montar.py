import json, re, subprocess, datetime, zoneinfo, base64, glob
B = '/home/claude/site/'
from ajuda import ler_ajuda, junta
AJ = ler_ajuda(B+'ajuda.txt'); completas = junta(B+'ajuda2.txt', AJ)
js = ''.join(open(B+f, encoding='utf8').read() for f in ['licoes.js', 'licoes2.js', 'licoes3.js', 'licoes4.js', 'licoes5.js', 'licoes6.js', 'vest.js'])
import monta_alfa
REP = monta_alfa.constroi(B); print('ler e escrever:', len(monta_alfa.O['l']), 'lições,', sum(len(l['i']) for l in monta_alfa.O['l']), 'palavras e frases, repetidas fora:', len(REP))
js += '\nvar ALFA=' + json.dumps(monta_alfa.O, ensure_ascii=False, separators=(',', ':')) + ';'
def ler(f):
    r, a = [], None
    for x in open(B+f, encoding='utf8').read().splitlines():
        if x.startswith('## '): s, m, t = x[3:].split(' ', 2); a = dict(s=int(s), m=m, t=t.strip(), x=[], q=[], p=[], d=None, e=''); r.append(a)
        elif re.match(r'[xeqpd]\| ', x):
            k, v = x[0], x[3:].strip()
            if k in 'qd':
                v = [y.strip() for y in v.split(' | ')]; assert len(v) == 5 and len(set(v[1:4])) == 3, v
            if k in 'xqp': a[k].append(v)
            else: a[k] = v
        else: assert not x.strip(), x
    return r
BASE = [{k: a[k] for k in 'smtxeq'} for a in ler('base.txt') + ler('mais1.txt')]; assert len(BASE) == 188
MAIS = ler('mais2.txt'); assert len(MAIS) == 74
js += '\nLICOES=' + json.dumps(BASE, ensure_ascii=False, separators=(',', ':')) + '.concat(LICOES,' + json.dumps([{k: a[k] for k in 'smtxeq'} for a in MAIS], ensure_ascii=False, separators=(',', ':')) + ');'
L = json.loads(subprocess.run(['node', '-'], input=js+';console.log(JSON.stringify(LICOES))', capture_output=True, text=True, check=True).stdout)
assert len(L) == 517 and all(sum(l['s'] == s for l in L) == 47 for s in range(1, 12))
assert len({(l['s'], l['m'], l['t']) for l in L}) == 517
FU = {(a['s'], a['m'], a['t']): a for a in ler('fundo1.txt') + ler('fundo2.txt') + MAIS}; assert len(FU) == 329
for l in L:
    if l['s'] > 4: a = FU[l['s'], l['m'], l['t']]; assert len(a['p']) == 2 and a['d']; l['fu'] = [a['p'], a['d']]
NUM = r'-?\d+(?:[.,]\d+)?'; n = 0
val = lambda s: s.replace('.', '').replace(',', '.')
for l in L:
    assert len(l['q']) == 4, l['t']
    for q in l['q']: assert len(q) == 5 and len(set(q[1:4])) == 3, q
    if l['m'] in ('mat', 'fis', 'qui'):
        for t in l['x'] + [l['e']] + [q[4] for q in l['q']] + (l['fu'][0] + [l['fu'][1][4]] if 'fu' in l else []):
            for m in re.finditer(rf'({NUM}(?: [-+×÷] {NUM})+) = ({NUM})', t):
                n += 1; a = re.sub(NUM, lambda k: val(k[0]), m[1]).replace('×', '*').replace('÷', '/')
                if abs(eval(a) - float(val(m[2]))) > 1e-9: raise SystemExit('ERRO: '+m[0])
for a in AJ:
    for t in [a[3]] + (a[5] + [a[6]] if len(a) > 4 else []):
        for m in re.finditer(rf'(?<![\w²³,.])({NUM}(?: [-+×÷] {NUM})+) = ({NUM}(?![\w]))', t):
            n += 1; x = re.sub(NUM, lambda k: val(k[0]), m[1]).replace('×', '*').replace('÷', '/')
            if abs(eval(x) - float(val(m[2].rstrip('.')))) > 1e-9: raise SystemExit('ERRO ajuda: '+a[0]+': '+m[0])
print('contas conferidas:', n, 'explicações completas:', completas)
VS, VP = '0042', '0013'
agora = datetime.datetime.now(zoneinfo.ZoneInfo('America/Sao_Paulo'))
def bloco(d, h, v, xs): return [(d, h, v, t, x) for t, x in xs]
LOG = bloco(agora.strftime('%d/%m/%Y'), agora.strftime('%H:%M'), VS+'-'+VP, [
    ('Criado', 'Português do dia a dia: 200 frases em dez níveis'),
    ('Criado', 'Ciências do dia a dia: 200 perguntas em dez níveis')])
LOG += bloco('30/12/2026', '15:18', '0041-0013', [
    ('Site', 'Matemática: 46 problemas com texto mais claro'),
    ('Site', 'Leitura: 20 textos com palavras difíceis explicadas')])
LOG += bloco('30/12/2026', '12:57', '0040-0013', [
    ('Criado', 'Matemática do dia a dia: 200 problemas em dez níveis')])
LOG += bloco('30/12/2026', '12:02', '0039-0013', [
    ('Criado', 'Treino de leitura: 100 textos e 300 perguntas')])
LOG += bloco('29/12/2026', '23:49', '0038-0013', [
    ('Pedido', 'Pedido: aluno exclui a própria conta e tudo dele'),
    ('Planilha', 'Excluir conta apaga também notas de redação e mensagens')])
LOG += bloco('27/12/2026', '17:07', '0036-0012', [
    ('Pedido', 'Pedido: mais ENEM, FUVEST e questões de concurso'),
    ('Criado', 'Mais 194 questões do ENEM e da FUVEST'),
    ('Criado', 'Treino para concurso: 86 questões de português e matemática')])
LOG += bloco('27/12/2026', '11:36', '0035-0012', [
    ('Pedido', 'Pedido: 200 questões fáceis do ENEM no curso'),
    ('Criado', 'Mais 200 questões do ENEM com explicação simples'),
    ('Site', 'Vestibular agora separado por matéria'),
    ('Site', 'Aviso de direitos autorais no rodapé e no GitHub')])
LOG += bloco('27/12/2026', '02:10', '0034-0012', [
    ('Site', 'Revisão em tela de celular, sem erro')])
LOG += bloco('27/12/2026', '01:30', '0033-0012', [
    ('Pedido', 'Pedido: mais lições e questões para a vida'),
    ('Criado', 'Ler e escrever: 400 lições, eram 240'),
    ('Criado', 'Textos e perguntas novos em todos os níveis'),
    ('Site', 'Exercícios novos: ficha, texto livre, ditado e lacuna'),
    ('Site', 'Questões do Encceja dentro do curso')])
LOG += bloco('27/12/2026', '01:03', '0032-0012', [
    ('Pedido', 'Pedido: aumentar o curso Paulo Freire'),
    ('Criado', 'Ler e escrever: 240 lições, eram 140'),
    ('Site', 'Descobrir palavras juntando famílias de sílabas')])
LOG += bloco('26/12/2026', '19:42', '0031-0012', [
    ('Pedido', 'Pedido: questões do Encceja no Estuda Legal'),
    ('Site', 'Prova do Encceja: 1.994 questões, por nível e matéria'),
    ('Site', 'Quem erra vê uma lição que pode ajudar')])
LOG += bloco('26/12/2026', '13:41', '0030-0012', [
    ('Pedido', 'Pedido: experimentar o curso sem conta'),
    ('Site', 'Cinco perguntas para experimentar sem conta')])
LOG += bloco('26/12/2026', '00:36', '0029-0012', [
    ('Pedido', 'Pedido: avisos de contato saindo do e-mail do site'),
    ('Planilha', 'Mensagens do site chegam em contato@estudaevai.com.br')])
LOG += bloco('25/12/2026', '23:55', '0029-0011', [
    ('Pedido', 'Pedido: e-mails saindo do domínio estudaevai.com.br'),
    ('Planilha', 'Senha nova sai de estudalegal@estudaevai.com.br')])
LOG += bloco('25/12/2026', '23:28', '0029-0010', [
    ('Pedido', 'Pedido: e-mail obrigatório ao criar conta'),
    ('Site', 'Criar conta agora exige e-mail')])
LOG += bloco('25/12/2026', '23:20', '0028-0010', [
    ('Site', 'Aviso sobre senha retirado da Privacidade')])
LOG += bloco('25/12/2026', '23:04', '0027-0010', [
    ('Pedido', 'Pedido: senhas embaralhadas e Esqueci a senha'),
    ('Site', 'Esqueci a senha manda senha nova por e-mail'),
    ('Planilha', 'Senhas da KEY embaralhadas entre ##'),
    ('Planilha', 'KEY ganhou a coluna E-mail')])
LOG += bloco('25/12/2026', '22:45', '0026-0009', [
    ('Pedido', 'Pedido: cidade obrigatória nos sites de estudo'),
    ('Site', 'Criar conta agora pede a cidade'),
    ('Planilha', 'KEY ganhou a coluna Cidade')])
LOG += bloco('24/12/2026', '22:41', '0025-0008', [
    ('Site', 'Conta nova começa na 1ª série, não na 5ª')])
LOG += bloco('24/12/2026', '18:50', '0024-0008', [
    ('Pedido', 'Pedido: 47 lições em cada série, como no médio'),
    ('Criado', 'Criadas 182 lições da 1ª à 8ª série')])
LOG += bloco('24/12/2026', '18:45', '0023-0008', [
    ('Pedido', 'Pedido: trocar a Wikipédia por fontes mais confiáveis'),
    ('Site', 'Wikipédia retirada da resposta das dúvidas'),
    ('Planilha', 'Dúvida pesquisada em 29 sites confiáveis')])
LOG += bloco('24/12/2026', '18:05', '0022-0007', [
    ('Pedido', 'Pedido: 1ª à 4ª série, aprofundar lições, tirar dúvidas'),
    ('Criado', 'Criadas 80 lições da 1ª à 4ª série'),
    ('Criado', 'Parte aprofundada e desafio em 255 lições'),
    ('Site', 'Tirar dúvida responde na hora, pesquisando na internet'),
    ('Site', 'Teste inicial indica também as primeiras séries'),
    ('Planilha', 'Dúvida de estudo não vai mais por e-mail')])
LOG += bloco('24/12/2026', '17:25', '0021-0006', [
    ('Pedido', 'Pedido: usar o domínio estudalegal.com.br'),
    ('Site', 'Site publicado em estudalegal.com.br, com cadeado')])
LOG += bloco('24/12/2026', '01:15', '0020-0006', [
    ('Site', 'Link do rodapé agora se chama Mais sites')])
LOG += bloco('24/12/2026', '01:00', '0019-0006', [
    ('Site', 'Link HUB no rodapé leva ao Estuda e Vai')])
LOG += bloco('23/12/2026', '22:29', '0018-0006', [
    ('Pedido', 'Pedido: explicação da ajuda mais clara'),
    ('Site', 'Ajuda com desenho, passo a passo e exemplo pronto')])
LOG += bloco('23/12/2026', '22:12', '0017-0006', [
    ('Pedido', 'Pedido da dona Márcia: ajuda com palavras difíceis'),
    ('Site', 'Botão Preciso de ajuda explica palavras em cada pergunta')])
LOG += bloco('23/12/2026', '22:00', '0016-0006', [
    ('Pedido', 'Pedido: trocar o nome para Estuda Legal'),
    ('Site', 'Nome Estuda Legal no site, app e link')])
LOG += bloco('23/12/2026', '21:55', '0015-0006', [
    ('Pedido', 'Pedido: logo no estilo do Nobusão'),
    ('Site', 'Logo EL no topo, ícones e link')])
LOG += bloco('23/12/2026', '21:50', '0014-0006', [
    ('Pedido', 'Pedido: página 404, robots e sitemap'),
    ('Site', 'Página 404 própria, robots e sitemap')])
LOG += bloco('22/12/2026', '23:07', '0013-0006', [
    ('Pedido', 'Pedido: trazer o curso Paulo Freire do Nobusão'),
    ('Criado', 'Curso de ler e escrever com 140 lições e voz')])
LOG += bloco('22/12/2026', '22:38', '0012-0006', [
    ('Pedido', 'Pedido: visual novo no estilo lousa'),
    ('Site', 'Visual lousa, quadros com ícones, ícone e cartão novos')])
LOG += bloco('22/12/2026', '19:08', '0011-0006', [
    ('Site', 'Corrigido campo solto na página de contato')])
LOG += bloco('22/12/2026', '19:05', '0010-0006', [
    ('Site', 'Cartão com imagem ao enviar o link')])
LOG += bloco('22/12/2026', '18:09', '0009-0006', [
    ('Pedido', 'Pedido: contato, teste inicial, contas, ícone e avisos'),
    ('Site', 'Teste inicial indica a série de cada aluno'),
    ('Site', 'Conta armada mostrada passo a passo'),
    ('Site', 'Ícone na tela do celular e uso sem internet'),
    ('Criado', 'Criadas mais 54 lições do ensino médio'),
    ('Planilha', 'Aba CONTATO com aviso por e-mail'),
    ('Planilha', 'Aba AVISOS aparece na página inicial do site'),
    ('Planilha', 'Senhas da KEY ficam visíveis')])
LOG += bloco('22/12/2026', '17:48', '0008-0005', [
    ('Pedido', 'Pedido: página inicial com informações e motivos para estudar'),
    ('Site', 'Página de apresentação com conteúdo, motivos, dúvidas e fontes')])
LOG += bloco('22/12/2026', '17:37', '0007-0005', [
    ('Site', 'Login do site ligado à planilha')])
LOG += bloco('22/12/2026', '17:34', '0006-0005', [
    ('Pedido', 'Pedido: boas-vindas com o nome da pessoa'),
    ('Site', 'Página inicial dá boas-vindas com o nome do cadastro')])
LOG += bloco('22/12/2026', '17:27', '0005-0005', [
    ('Pedido', 'Pedido: redação ensinada com nota e aulas com login'),
    ('Site', 'Redação passo a passo, escrita guiada e nota'),
    ('Site', 'Aulas liberadas somente depois do login'),
    ('Site', 'Painel para gerenciar alunos e rodapé no padrão novo'),
    ('Planilha', 'Criadas abas REDAÇÕES e NOMES e coluna Situação')])
LOG += bloco('22/12/2026', '17:24', '0004-0004', [
    ('Pedido', 'Pedido: incluir até a conclusão do ensino médio'),
    ('Criado', 'Criadas 87 lições do 1º ao 3º ano'),
    ('Criado', 'Simulado do médio e mais 17 questões de vestibular'),
    ('Planilha', 'PROGRESSO mostra fundamental, médio e matéria para reforçar')])
LOG += bloco('22/12/2026', '17:19', '0003-0003', [
    ('Site', 'Retirados LOG e crédito da página do site'),
    ('Pedido', 'Pedido: visual bonito, acessibilidade, login e progresso'),
    ('Site', 'Visual novo com capa de caderno e cores suaves'),
    ('Site', 'Acessibilidade: contraste, daltônico, dislexia, voz, Libras e noturno'),
    ('Site', 'Login, criação de conta e troca de senha'),
    ('Site', 'Indicação da prova oficial com 90% de acertos'),
    ('Site', 'Exercícios extras para quem precisa de mais prática'),
    ('Planilha', 'Criadas abas KEY e PROGRESSO com senhas embaralhadas')])
LOG += bloco('22/12/2026', '17:12', '0002-0002', [
    ('Pedido', 'Pedido: curso intensivo com questões do ENEM e FUVEST'),
    ('Site', 'Meta semanal de 220 exercícios e revisão dos erros'),
    ('Criado', 'Criados simulado de 30 perguntas e página de redação'),
    ('Criado', 'Criado treino de matemática com contas sempre novas'),
    ('Criado', 'Incluídas 28 questões reais do ENEM e da FUVEST'),
    ('Criado', 'Criada a 8ª série com 30 lições')])
LOG += bloco('22/12/2026', '17:01', '0001-0001', [
    ('Pedido', 'Pedido: site com todas as matérias da 5ª à 7ª'),
    ('Criado', 'Criadas 84 lições em seis matérias'),
    ('Planilha', 'Planilha criada com abas LOG e MANUAL')])
MAN = [
    ('Criar conta', 'Pede nome, usuário, celular, cidade, e-mail e senha. Conta nova entra como USER.'),
    ('Trocar a senha', 'Em Minha conta, a pessoa informa a senha atual e a nova.'),
    ('Apagar a conta', 'Em Minha conta, com a senha. Apaga cadastro, progresso, redações e mensagens da pessoa.'),
    ('Senha esquecida', 'A pessoa recebe uma nova por e-mail. Sem e-mail, digite outra na KEY e avise.'),
    ('Senha embaralhada', 'Fica entre ## e ninguém lê. A digitada na KEY se embaralha no próximo login.'),
    ('KEY', 'Contas do sistema. Administradores no topo e alunos a partir da linha 21.'),
    ('PROGRESSO', 'Mostra lições, exercícios e aproveitamento de cada aluno. Não altere a coluna Dados.'),
    ('Alunos', 'ADMIN altera dados, senha e acesso. SUPREME também muda perfil e apaga contas.'),
    ('Aproveitamento', 'Porcentagem de acertos nas últimas 40 respostas de cada matéria.'),
    ('Indicação da prova', 'Aparece com 90% de acertos e quase todas as lições feitas.'),
    ('Exercícios extras', 'Aparecem quando a matéria fica abaixo de 60% de acertos.'),
    ('CONTATO', 'Mensagens do site, a mais nova no topo. O aviso chega em contato@estudaevai.com.br.'),
    ('AVISOS', 'Com SIM na coluna Mostrar, o aviso aparece no site em até 5 minutos.'),
    ('Ler e escrever', 'Curso no método Paulo Freire, com 400 lições em vinte níveis, textos e voz.'),
    ('Escrever no curso', 'Fichas, bilhetes e cartas com exemplo. O texto do aluno não fica guardado.'),
    ('Descobrir palavras', 'Dentro da lição: junte as sílabas da palavra e forme outras.'),
    ('Primeiras séries', 'São 188 lições da 1ª à 4ª. Não contam para a indicação da prova.'),
    ('Tirar dúvida', 'O aluno pergunta e vê a resposta na hora, pesquisada em sites confiáveis, sem e-mail.'),
    ('TAVILY_KEY', 'Chave da busca das dúvidas, ao lado da GEMINI_KEY. São 1.000 buscas grátis por mês.'),
    ('Preciso de ajuda', 'A mesma busca, dentro de cada pergunta, com desenho e passos quando houver.'),
    ('Quero me aprofundar', 'Botão em cada lição da 5ª em diante. Abre mais conteúdo e um desafio.'),
    ('Teste inicial', 'Quatro perguntas por etapa. Indica a série para começar, sem valer nota.'),
    ('Conta armada', 'Mostra a conta um passo por vez. A pessoa pode escolher os números.'),
    ('Ícone no celular', 'Ensina a colocar o site na tela inicial, como um aplicativo.'),
    ('Meta da semana', 'São 220 exercícios por semana. A meta do dia se ajusta sozinha.'),
    ('Revisar perguntas', 'Guarda as perguntas erradas. Quando acerta, a pergunta sai da lista.'),
    ('Treinar contas', 'Escolha o assunto de matemática. As contas mudam toda vez.'),
    ('Prova do Encceja', 'Escolha a matéria, treine 10 questões ou faça uma prova de 30.'),
    ('Questões de vestibular', 'São 439 questões reais do ENEM e da FUVEST, por matéria, com solução explicada.'),
    ('Matemática do dia a dia', 'São 200 problemas em 10 níveis, com a conta passo a passo e o erro comum.'),
    ('Treino de leitura', 'São 100 textos em 10 níveis, com 3 perguntas cada. Dá para ouvir o texto.'),
    ('Português do dia a dia', 'São 200 frases em 10 níveis: escolha a palavra que completa. Tem explicação.'),
    ('Ciências do dia a dia', 'São 200 perguntas em 10 níveis sobre saúde, água, energia e natureza.'),
    ('Treino para concurso', 'São 86 questões de português e matemática, de nível fundamental e médio, com solução explicada.'),
    ('Simulado', 'Do fundamental ou do médio, com todas as matérias. A correção aparece no final.'),
    ('Redação', 'Ensina em oito passos, ajuda a escrever e dá nota até 1.000.'),
    ('GEMINI_KEY', 'Chave da correção. Fica em Configurações do projeto, Propriedades do script.'),
    ('RESEND_KEY', 'Chave do envio de e-mail (Resend). Fica em Configurações do projeto, Propriedades do script.'),
    ('REDAÇÕES', 'Guarda só as notas. São três correções por aluno a cada dia.'),
    ('NOMES', 'Nomes livres no Registro.br. Execute de novo para consultar os que faltam.'),
    ('Situação', 'Na KEY, BLOQUEADO impede a entrada. ATIVO libera a conta.'),
    ('Acessibilidade', 'Letra, contraste, noturno, daltônico, dislexia, botões maiores, voz e Libras.')]
assert all(len(r[4].split()) <= 10 for r in LOG), [r for r in LOG if len(r[4].split()) > 10]
assert all(len(r[1].split()) <= 16 for r in MAN)
NOMES = 'voltaaosestudos voltaestudar bravolta aulamansa estudocalmo volteiestudar agoraestudo'.split()
for p in 'volta estuda aprende aula licao caderno escola saber lapis turma prova diploma'.split():
    for q in 'facil livre jacomecou depressa comigo mais certo legal bom ideal amigo claro novo vivo total'.split(): NOMES.append(p+q)
NOMES = [n for n in dict.fromkeys(NOMES) if len(n) <= 15]; assert len(NOMES) >= 150, len(NOMES)
J = lambda o: json.dumps(o, ensure_ascii=False)
fonte = ''
for w in (400, 700):
    b = base64.b64encode(open(glob.glob(f'/home/claude/node_modules/@fontsource/atkinson-hyperlegible/files/*-latin-{w}-normal.woff2')[0], 'rb').read()).decode()
    fonte += f'@font-face{{font-family:"Atkinson Hyperlegible";font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b}) format("woff2")}}\n'
h = open(B+'modelo.html', encoding='utf8').read()
for i, k in enumerate(['f-lin', 'f-mat', 'f-cie', 'f-hum', 'm-lin', 'm-mat', 'm-cie', 'm-hum']):
    e = json.load(open(f'/root/sites/voltaaosestudos/encceja/{k}.json', encoding='utf8')); assert all(len(q['o']) == 4 and 0 <= q['c'] < 4 for q in e)
    ids = {str(l['s'])+l['m']+l['t'] for l in L}; assert all(q.get('l') is None or q['l'] in ids for q in e), k
    assert h.count(f'/*NENC{i}*/') == 1; h = h.replace(f'/*NENC{i}*/', str(len(e)))
for a, b in [('/*FUNDO*/', 'var FUNDO='+json.dumps({str(l['s'])+l['m']+l['t']: l['fu'] for l in L if 'fu' in l}, ensure_ascii=False, separators=(',', ':'))+';'), ('/*AJUDA*/', 'var AJUDA='+json.dumps(AJ, ensure_ascii=False, separators=(',', ':'))+';'), ('/*FONTE*/', fonte), ('/*LICOES*/', js), ('/*VS*/', VS), ('/*VS3*/', VS[-3:]), ('/*VP3*/', VP[-3:])]: h = h.replace(a, b)
VN = json.load(open('/root/sites/voltaaosestudos/vestibular/enem.json', encoding='utf8')); assert len(VN) == 480 and all(len(set(q['a'])) == 5 and 0 <= q['c'] < 5 and q['e'] for q in VN)
CN = sum('f' in q for q in VN); h = h.replace('/*VTOT*/', str(45 + len(VN) - CN)).replace('/*CTOT*/', str(CN))
open(B+'index.html', 'w', encoding='utf8').write(h)
open(B+'demonstracao.html', 'w', encoding='utf8').write(h.replace('var DEMO=false', 'var DEMO=true'))
g = open(B+'Codigo.modelo.gs', encoding='utf8').read()
for a, b in [('/*LOG*/', J(LOG)), ('/*MANUAL*/', J(MAN)), ('/*NOMES*/', J(NOMES)), ('/*VP*/', VP)]: g = g.replace(a, b)
open(B+'Codigo.gs', 'w', encoding='utf8').write(g)
