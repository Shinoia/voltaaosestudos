import json,re,subprocess,unicodedata,collections,sys
B=sys.argv[1] if len(sys.argv)>1 else '/home/claude/site/'
V='aeiouáéíóúâêôãõàü';A='áéíóúâêôãõ'
def silabas(w):
    """separa em sílabas no mesmo jeito do curso (sa-lá-ri-o)"""
    s=w.lower();n=len(s);nuc=[];i=0
    while i<n:
        c=s[i]
        if c in V:
            if c=='u' and i and s[i-1] in 'qg' and i+1<n and s[i+1] in 'eiéíêaoáãâ' and (s[i-1]=='q' or s[i+1] in 'eiéíê' or re.search('guar|água|ígua|guo',s)) : i+=1;continue
            j=i+1
            if j<n and s[j] in V:
                p=s[i:j+1]
                if p in('ão','ãe','õe'): j+=1
                elif c not in 'iuíú' and s[j] in 'iu' and not (j+1<n and s[j+1:j+3]=='nh') and not (j==n-2 and s[j+1] in 'rlzmn') and not (j+1<n and s[j+1] in 'nm' and (j+2>=n or s[j+2] not in V)): j+=1
                elif p in('ui','iu') and not (j+1<n and s[j+1] in 'rnlzm' and (j+2>=n or s[j+2] not in V)): j+=1
            nuc.append((i,j));i=j
        else: i+=1
    if not nuc: return [w]
    cut=[0]
    for (a,b),(c,d) in zip(nuc,nuc[1:]):
        m=s[b:c]
        # 'qu/gu' do começo da sílaba seguinte
        g=re.search(r'[qg]u$',m)
        base=m[:-1] if g else m
        if len(base)==0: k=0
        elif len(base)==1: k=0
        else:
            u=base[-2:]
            if u in('ch','lh','nh') or (u[1] in 'rl' and u[0] in 'bcdfgptv'): k=len(base)-2
            else: k=len(base)-1
        cut.append(b+k)
    cut.append(n);return [w[x:y] for x,y in zip(cut,cut[1:])]
src=open(B+'alfa.js',encoding='utf8').read()
O=json.loads(re.search(r'var ALFA=(\{.*\});',src,re.S)[1])
if __name__=='__main__':
    ok=ruim=0
    for l in O['l']:
        for w,s,e in l['i']:
            if re.search(r'^Frase|fam|vogais',s,re.I) or '-' in w: continue
            if s.lower()=='-'.join(silabas(w)).lower(): ok+=1
            else: ruim+=1;print(w,s,'-'.join(silabas(w)))
    print(ok,ruim)
ESP={'proibida':'pro-i-bi-da','ruína':'ru-í-na','raiz':'ra-iz','juiz':'ju-iz','cafezinho':'ca-fe-zi-nho','ciúme':'ci-ú-me','baú':'ba-ú','açaí':'a-ça-í','saída':'sa-í-da','gratuito':'gra-tui-to'}
def eh_emoji(t): return bool(t) and not re.search(r'[A-Za-zÀ-ú0-9.,!?]',re.sub(r'[0-9]\ufe0f\u20e3','',t))
def item(t,e0,maius=False):
    t=t.strip();m=t.rsplit(' ',1);e=''
    if len(m)==2 and eh_emoji(m[1]): t,e=m[0].strip(),m[1]
    fr=' ' in t or re.search(r'[.!?]$',t)
    if fr: return [t,'Frase com %d palavras'%len(t.split()),e or e0]
    if '-' in t: return [t,t,e]   # hífen: sem exercício de sílabas (tratado no site)
    return [t,ESP.get(t.lower()) or '-'.join(silabas(t)),e]
def perg(p):
    a=[y.strip() for y in p.split('|')];assert len(a)%4==0,p
    r=[a[i:i+4] for i in range(0,len(a),4)]
    for q in r: assert len(set(q[1:]))==3 and all(q),q
    return r
def constroi(D):
    avis=[];vistos={}
    for i,l in enumerate(O['l']):
        for w,_,_ in l['i']: vistos.setdefault(w.lower(),i+1)
    for x in open(D+'alfa_mais.txt',encoding='utf8').read().splitlines():
        n,r=x.split('|',1);l=O['l'][int(n)-1];assert not l.get('p'),n
        for t in r.split(';'):
            it=item(t,l['e'])
            if it[0].lower() in vistos: avis.append(('repetida',n,it[0],vistos[it[0].lower()]));continue
            vistos[it[0].lower()]=int(n);l['i'].append(it)
    for x in open(D+'alfa_perg.txt',encoding='utf8').read().splitlines():
        n,r=x.split('|',1);O['l'][int(n)-1]['y']=perg(r)
    O['l'][139].update(t='Revisão do nível 7',e='🏅',d='Revise o que aprendeu no nível 7. Depois vêm textos maiores, contas, celular, direitos e histórias.')
    le=lambda f:[x.split('|',1) for x in open(D+f,encoding='utf8').read().splitlines()]
    for n,r in le('alfa_escrita.txt'):
        p,m,k=[y.strip() for y in r.split('|')];assert len(m.split())>=int(k),n;O['l'][int(n)-1]['w']=[p,m,int(k)]
    L=sum([open(D+f,encoding='utf8').read().splitlines() for f in('alfa_novo.txt','alfa_vida1.txt','alfa_vida2.txt','alfa_vida3.txt')],[]);j=0
    while j<len(L):
        x=L[j]
        if x.startswith('= '): assert len(O['l'])%20==0,(x,len(O['l']));O['n'].append(x[2:]);j+=1;continue
        if x.startswith('R '):
            t,e,d=[y.strip() for y in x[2:].split('|')];O['l'].append(dict(t=t,e=e,d=d,i=[],p=1));j+=1;continue
        if not x.strip(): j+=1;continue
        assert x.startswith('# '),x
        t,e,d=[y.strip() for y in x[2:].split('|')];l=dict(t=t,e=e,d=d,i=[])
        for y in L[j+1].split(';'):
            it=item(y,e)
            if len(O['l'])+1-vistos.get(it[0].lower(),1000 if len(O['l'])<240 else -99)<(1000 if len(O['l'])<240 else 40) and it[0].lower() in vistos: avis.append(('repetida',len(O['l'])+1,it[0],vistos[it[0].lower()]));continue
            vistos[it[0].lower()]=len(O['l'])+1;l['i'].append(it)
        assert L[j+2].startswith('> '),L[j+2]
        tx,r=L[j+2][2:].split(' | ',1);q=perg(r);l['x']=[tx.strip()]+q[0];l['y']=q[1:];O['l'].append(l);j+=3
        while j<len(L) and L[j][:2] in('W ','F ','E ','! '):
            c,r=L[j][0],L[j][2:].strip();j+=1
            if c=='!': l['h']=r
            elif c=='W': p,m,k=[y.strip() for y in r.split('|')];assert len(m.split())>=int(k),r;l['w']=[p,m,int(k)]
            elif c=='F':
                a=[y.strip() for y in r.split('|')];l['f']=[a[0]]+[y.rsplit('=',1) for y in a[1:]];assert all(len(z)==2 and all(z) for z in l['f'][1:]),r
            else:
                l['r']=[]
                for z in r.split(','):
                    q=json.load(open('/root/sites/voltaaosestudos/encceja/f-%s.json'%z[:3],encoding='utf8'))[int(z[3:])];assert '![' not in q['p'] and not q.get('g');l['r'].append([q['p'],q['o'],q['c'],q['f']])
    for n,r in le('alfa_curto.txt'):
        l=O['l'][int(n)-1];assert not l.get('x') and not l.get('p'),n;t,r=r.split('|',1);q=perg(r);l['x']=[t]+q[0];l['y']=q[1:]
    for n,r in le('alfa_perg2.txt'):
        l=O['l'][int(n)-1];assert l.get('x'),n;l['y']=l.get('y',[])+perg(r)
    assert len(O['l'])==400 and len(O['n'])==20,(len(O['l']),len(O['n']))
    for i,l in enumerate(O['l']): assert (i%20==19)==bool(l.get('p')),i+1; assert l.get('p') or len(l['i'])>=6,(i+1,l['t'],len(l['i']))
    # palavras para a "ficha da descoberta": só sílabas simples (consoante + vogal)
    def limpo(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c) or c=='\u0327')
    S=re.compile(r'^(?:ch|lh|nh|[bcdfgjlmnprstvxzç])[aeiou]$',re.I);X={}
    todas=[w for w in open(D+'alfa_lexico.txt',encoding='utf8').read().split()]+[w for l in O['l'] for w,s,e in l['i'] if not s.startswith('Frase') and ' ' not in w]
    for w in todas:
        w=w.lower();p=[unicodedata.normalize('NFC',limpo(s)) for s in (ESP.get(w) or '-'.join(silabas(w))).split('-')]
        if 2<=len(p)<=4 and all(S.match(unicodedata.normalize('NFC',s)) for s in p) and not re.search('[ãõ]',w): X['-'.join(p)]=w if '-'.join(p) not in X else X['-'.join(p)]
    O['d']=X
    assert not [w for l in O['l'] for w,s,e in l['i'] if '-' in w and ' ' not in w and not re.search('[.!?]$',w)]
    # palavra geradora de cada lição: a que mais rende palavras
    on=lambda s:s[:-1]+('i' if s[:-1] in('c','g') and s[-1] in 'ei' else '')
    for i,l in enumerate(O['l']):
        b=(0,None)
        for k,(w,s,e) in enumerate(l['i']):
            if s.startswith('Frase') or ' ' in w or '-' in w: continue
            p=[unicodedata.normalize('NFC',limpo(z.lower())) for z in s.split('-')]
            f={on(z) for z in p if S.match(z)}
            if len(f)<2 or len(p)>4 or not all(S.match(z) for z in p): continue
            n=sum(all(on(z) in f for z in c.split('-')) for c in X)
            if n>=5 and (n+(12 if k==0 else 0))>b[0]: b=(n+(12 if k==0 else 0),'-'.join(p),n)
        if b[1]: l['g']=b[1]
    return avis
if __name__=='__main__':
    a=constroi(B);print(len(a));[print(*x) for x in a]
    it=[x for l in O['l'] for x in l['i']];print('itens',len(it),'palavras',sum(not x[1].startswith('Frase') and ' ' not in x[0] for x in it),'frases',sum(x[1].startswith('Frase') for x in it),'perguntas',sum((1 if l.get('x') else 0)+len(l.get('y',[])) for l in O['l']),'léxico',len(O['d']),'fichas',sum('g' in l for l in O['l']))
    print([ (i+1,l['g']) for i,l in enumerate(O['l']) if 'g' in l][:60])
    print(' '.join(x[1] for l in O['l'] for x in l['i'][4:] if not x[1].startswith('Frase')))
    json.dump(O,open('/tmp/alfa_final.json','w'),ensure_ascii=False)
