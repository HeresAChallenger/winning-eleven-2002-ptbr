# compara a imagem original com a traduzida e gera a receita do aplicador (sem conteúdo do jogo)
import sys,struct,json,zlib,base64,hashlib
sys.path[:0]=['/root/work/tools','/root/work']
import iso
from imgs import tabela
from lz import dec
R='/root/work/';NOVO=sys.argv[1] if len(sys.argv)>1 else R+'pt.bin'
b64=lambda b:base64.b64encode(bytes(b)).decode()
def esqueleto(d,p):
    """fluxo comprimido com as cores zeradas: fica só a estrutura das repetições"""
    o=bytearray();c=0;q=p
    while 1:
        c>>=1
        if not c&0x100:c=d[p]|0xff00;o.append(d[p]);p+=1
        a=d[p]
        if not c&1:o.append(0);p+=1;continue
        if not a&0x80:o+=d[p:p+2];p+=2
        elif not a&0x40:o.append(a);p+=1
        else:
            o.append(a);p+=1
            if a==0xff:return bytes(o),p
            n=a-0xb8;o+=bytes(n);p+=n
def nib(b):
    r=bytearray()
    for x in b:r+=bytes((x&15,x>>4))
    return r
def difimg(a,b):
    a=nib(a);b=nib(b);assert len(a)==len(b);o=bytearray();i=u=0;n=len(a)
    while i<n:
        if a[i]==b[i]:i+=1;continue
        j=i;k=i+1
        while k<n and k-j<5:
            if a[k]!=b[k]:j=k
            k+=1
        e=j+1;v=b[i:e];o+=struct.pack('<HH',(i-u)&0xffff,len(v)) if i-u<0xffff else struct.pack('<HIH',0xffff,i-u,len(v))
        v=v+b'\0'*(len(v)&1);o+=bytes(v[x]|v[x+1]<<4 for x in range(0,len(v),2));u=e;i=e
    return bytes(o)
def ops(a,b,tr,G):
    """b a partir de a: c=copia, l=novo, s=imagem"""
    O=[];lit=bytearray();i=0;tr=sorted(tr);t=0
    def fim():
        if lit:O.append(['l',b64(lit)]);lit.clear()
    while i<len(b):
        if t<len(tr) and i==tr[t][0]:fim();O.append(['s',tr[t][2]]);i=tr[t][1];t+=1;continue
        lim=tr[t][0] if t<len(tr) else len(b)
        n=0
        while i+n<lim and i+n<len(a) and a[i+n]==b[i+n]:n+=1
        m=(n,i) if n>=4 else (0,0)
        if n<16 and i+12<=lim:
            for p in G.get(b[i:i+12],())[:8]:
                k=12
                while i+k<lim and p+k<len(a) and a[p+k]==b[i+k]:k+=1
                if k>m[0]+8:m=(k,p)
        z=0
        while i+z<lim and b[i+z]==0:z+=1
        if z>=m[0] and z>7:fim();O.append(['z',z]);i+=z
        elif m[0]:
            fim();O.append(['c',m[1],m[0]]);i+=m[0]
        else:lit.append(b[i]);i+=1
    fim();return O
A=open(R+'en/en.bin','rb');B=open(NOVO,'rb');S=[];nl=0
L=sorted(iso.lista(A),key=lambda x:x[1])
for n,l,s in L:
    if not s or s>4e6:continue
    q=q0=-(-s//2048)
    # setores livres depois do arquivo, quando ele cresceu
    f=min([x[1] for x in L if x[1]>l and x[2]]+[l+q0+64])-l
    if f>q0:
        a=iso.setor(A,l,f);b=iso.setor(B,l,f)
        while f>q0 and a[(f-1)*2048:f*2048]==b[(f-1)*2048:f*2048]:f-=1
        q=f
    a=iso.setor(A,l,q);b=iso.setor(B,l,q)
    if a==b:continue
    I=[];tr=[]
    if n.startswith('BIN/'):
        bs=0x800c8000 if '/GDC_' in n else 0x800f0000;ta=tabela(a,bs);tb=tabela(b,bs);assert len(ta)==len(tb)
        for x,y in zip(ta,tb):
            assert x[:6]==y[:6]
            if x[1]!=10:continue
            da,_=dec(a,x[6]);db,fb=dec(b,y[6])
            if da==db:assert x[6]==y[6];continue
            sk,e=esqueleto(b,y[6]);assert e==fb
            if y[6] in [t[0] for t in tr]:continue
            tr.append((y[6],e,len(I)));I.append([x[6],b64(sk),b64(difimg(da,db))])
    G={}
    for p in range(len(a)-12):G.setdefault(a[p:p+12],[]).append(p)
    O=ops(a,b,tr,G);x=sum(len(o[1])*3//4 for o in O if o[0]=='l');nl+=x
    S.append({'n':n,'t':s,'q':q,'a':hashlib.sha1(a).hexdigest(),'d':hashlib.sha1(b).hexdigest(),'i':I,'o':O});print(n,len(O),'novos',x,'imagens',len(I))
j=json.dumps(S,separators=(',',':')).encode();z=zlib.compress(j,9);open('receita.b64','w').write(b64(z));print('total novo',nl,'receita',len(j),'->',len(z))
