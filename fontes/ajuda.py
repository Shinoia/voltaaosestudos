import re, json
def ler_ajuda(arq):
    r=[]; vistos=set()
    for n,l in enumerate(open(arq,encoding='utf8'),1):
        l=l.strip()
        if not l or l[0]=='#': continue
        m=re.match(r'\[([a-z ]*)\] (.+?): (.+)$',l); assert m,(n,l)
        ms=m[1].split(); assert set(ms)<=set('mat por cie his geo ing bio fis qui soc'.split()),(n,ms)
        fs=[x.strip() for x in m[2].split(',')]; assert len(m[3].split())<=48,(n,len(m[3].split()),fs[0])
        for k in fs:
            for a in ms or ['']:
                if (a,k.lower()) in vistos: print('repetida:',a,k)
                vistos.add((a,k.lower()))
        r.append([fs[0],m[1],fs[1:],m[3]])
    return r
def junta(arq, r):
    '''ajuda2.txt: versao completa (desenho, passos e conclusao). Troca o texto curto.'''
    n=0; usados=set()
    for b in re.split(r'^## ',open(arq,encoding='utf8').read(),flags=re.M)[1:]:
        L=[x.strip() for x in b.strip().split('\n')]; cab,_,des=L[0].partition('::'); cab=cab.strip(); m=None
        if '/' in cab: m,cab=cab.split('/',1)
        a=[e for e in r if e[0]==cab and (m is None or m in e[1].split())]; assert len(a)==1,(cab,len(a),[e[1] for e in a])
        a=a[0]; assert id(a) not in usados,cab; usados.add(id(a))
        tx=[x for x in L[1:] if x[:2] not in ('- ','> ')]; ps=[x[2:] for x in L[1:] if x[:2]=='- ']; fi=[x[2:] for x in L[1:] if x[:2]=='> ']
        assert len(tx)==1 and len(fi)==1,cab
        a[3]=tx[0]; a+=[des.strip(),ps,fi[0]]; n+=1
    return n
if __name__=='__main__': print(len(ler_ajuda('ajuda.txt')))
