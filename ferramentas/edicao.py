# modo de edição: textos do SELECTC e do SELECT8
from lista import le,refs
from partidaimg import repoe2
from tools.pinta import *
import struct
B8,BC=0x800cb000,0x800fc000
def tudo(P,larga,sup):
    import edi,partida,sel
    # a letra da edição só tem estas maiúsculas acentuadas; os códigos de SUP seriam lidos como metade de ideograma
    sup_,ME=sup,{'Á':0xf2,'É':0xec,'Ó':0xee}
    def sup(t):
        assert not set(t)&set('ÂÃÀÇÊÍÔÕÚ'),t
        return b''.join(bytes([ME[c]]) if c in ME else sup_(c) for c in t)
    dc=P('SELECTC.BIN')
    # caixas dos menus: a borda direita acompanha os textos em português
    for a,v,w in((0x80109a00,-0x52,-0x2c),(0x80109a30,-0x52,-0x2c),(0x80109a40,-0x52,-0x2c),(0x80109a78,-0x53,-0x2d),(0x80109a88,-0x53,-0x2d),(0x80109e04,-0x52,-0x3a),(0x80109e34,-0x52,-0x3a),(0x80109e44,-0x52,-0x3a),(0x80109e78,-0x53,-0x3b),(0x80109f44,-0x53,-0x3b),(0x80109ec0,-0x52,-0x3a),(0x80109ef0,-0x52,-0x3a),(0x80109f00,-0x52,-0x3a),(0x80109f34,-0x53,-0x3b)):
        assert struct.unpack_from('<h',dc,a-BC)[0]==v,hex(a);struct.pack_into('<h',dc,a-BC,w)
    d=P('SELECTC.BIN');r=le('SELECTC.BIN');s=le('SELECT.BIN');J={bytes(s[o:s.index(b'\0',o)]):t for o,t in sel.M.items()};R=refs('SELECTC.BIN');it={}
    i=0x74
    while i<0x2828:
        e=r.index(b'\0',i);t=edi.C.get(i) or (J.get(r[i:e]) if e-i>4 else None)
        if t:it[i]=larga(t,56)
        i=(e+4)&~3
    i=0x282c
    while i<0x2cd8:
        e=r.index(b'\0',i);t=r[i:e]
        q=partida.nome(t.decode('cp932')) if t else None
        if q:it[i]=sup(q)
        elif t:print('edição sem nome',hex(i),t.decode('cp932'))
        i=(e+4)&~3
    R0={o for o in it if 0x800fc000+o not in R}
    if R0:print('sem referência',[hex(x) for x in R0])
    repoe2('SELECTC.BIN',d,{o:t for o,t in it.items() if o not in R0})
    d=P('SELECT8.BIN');it={o:sup(t) for o,t in edi.R.items()};it[0x838]=sup('Três dedos')+b'\x0b\x08\n\n'+sup(edi.R[0x7c8])
    for a,x,y in((0x800d1424,0xcc,0x4c),(0x800d1434,0xd8,0x49),(0x800d1444,0xb0,0x56)):
        assert d[a-B8]==x;d[a-B8]=y
    assert d[0x2f0:0x2f4]==b'\xcc\xd8\xb0\0';d[0x2f0:0x2f3]=b'LIV'
    v='未登録'.encode('cp932')+b'\0'
    for n in('SELECTC.BIN','SLPM_870.56'):
        q=P(n);i=-1;k=0
        while (i:=q.find(v,i+1))>=0:q[i:i+7]=b'Vazio\0\0';k+=1
        print(n,'vazios',k)
    def fixo(o,t,n):assert len(t)<n,(hex(o),len(t),n);d[o:o+n]=t.ljust(n,b'\0')
    k=d.index(b'\0',0x6d8);d[0x6d8:k]=(d[0x6d8:k].replace(b'\xc0\xb2\xcc\xdf',b'')).ljust(k-0x6d8,b'\0')
    a=sup('O.K.\nLetras\nKata\nHira\nKanji\nL2')+b'\x81\xa9\nR2\x81\xa8\n'
    fixo(0x1cb44,a+sup('Padrão\nVoltar\nApagar\n'),60);fixo(0x1cb80,a+b'\r@@@'+sup('Padrão')+b'\r\x80\x80\x80\n'+sup('Voltar\nApagar\n'),68);fixo(0x1cbc4,sup('O.K.\n\n\n\nNúmero\n\n\n\nVoltar\n\n'),28)
    m=sup('\n170 cm\n25\nNão     \nNO word');d[0x1c6b4:0x1c6b4+64]=sup('Japão')+m+sup('Outro')+m
    C=codigos();ti=lambda t:bytes(C[c] for c in t)
    for o,t in edi.NOMES.items():it[o]=ti(t)
    V={}
    for a,t in edi.TIT.items():
        o=struct.unpack_from('<I',d,a-B8)[0]-B8;V.setdefault(o,[]).append((a,ti(t)))
    R=refs('SELECT8.BIN');sep=[]
    for o,l in V.items():
        todos=[x[1] for x in R[B8+o]]
        if len(l)==len(todos):it[o]=l[0][1]
        else:sep+=l
    repoe2('SELECT8.BIN',d,it,extra=sep)

FIXAS='12-J.AESTW'
def codigos():
    import edi
    cs=sorted(set(''.join(edi.TIT.values())+''.join(edi.NOMES.values())+'J1 J2 EAST WEST -.U'))
    C={};x=0xa1
    for c in cs:
        if ord(c)<128:C[c]=ord(c)
        else:C[c]=x;x+=1
    return C
def letras(P,arq):
    """tabela e desenho da letra dos títulos"""
    d=P('SELECTC.BIN');C=codigos();assert len(C)<=56,len(C)
    PG=(768,256);A=arq('BIN/EDT_2D.BIN');A.limpa(PG,0,128,240,60);T=[(0x20,0,128,10)];u,v=10,128
    for c,k in sorted(C.items()):
        if c==' ':continue
        o=alfa(c,8.4,9.6,12,30,1.45,ITAL,1.35);p=lut(o,(0,6,8,0xa,0xc,0xd,0xf));w=p.shape[1]+2
        m=np.zeros((12,w),np.uint8);s=np.zeros((12,w),np.uint8);m[:,:w-2]=p;s[1:,2:]=(o[:-1]>.45)*1;s[1:,1:w-1]|=((o[:-1]>.45)*1).astype(np.uint8)
        m=np.where(m>0,m,s).astype(np.uint8)
        if u+w>240:u=0;v+=12
        assert v<=176;A.poe(PG,u,v,m);T.append((k,u,v,w));u+=w
    t=b''.join(bytes(x) for x in T)
    i=0x8010d1f4-BC;d[i:i+224]=t.ljust(224,b'\0')
    i=0x8010c134-BC;assert d[i:i+2]==b'\x22\x00';d[i]=len(T)
    P7=(704,256)
    for n,s in enumerate(('ATAQUE','DEFESA','FORÇA','VELOC.','TÉCNICA')):A.poe(P7,0,n*8,caixa(lut(alfa(s,6.2,7,8,71,1.5,FINA,1.7),(0,0,0xa,0xa)),72,8,'d'))
    A.limpa(P7,0,64,240,42)
    for n,s in enumerate(('É preciso ter menos de 3 com 24 anos ou mais.','Já há 3 inscritos com essa idade: por isso o','jogador não pode voltar.')):A.poe(P7,0,64+14*n,caixa(lut(alfa(s,7.6,10,14,238,1.3,FINA,1.5),(0,0,0xa,0xa)),240,14,'e'))
