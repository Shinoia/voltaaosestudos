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
if __name__=='__main__': print(len(ler_ajuda('ajuda.txt')))
