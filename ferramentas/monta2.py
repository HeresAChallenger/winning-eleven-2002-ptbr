import sys,struct,os
if os.environ.get('PYTHONHASHSEED')!='0':os.execve(sys.executable,[sys.executable]+sys.argv,{**os.environ,'PYTHONHASHSEED':'0'})
R='/root/work/';sys.path[:0]=[R+'tools',R+'pt']
import monta as M,numpy as np
from monta import asm,enc,lo,ESP
from PIL import Image,ImageFont,ImageDraw
from lista import BASE
from folhas import Arq
import grupos,fontes_pt
import sel2,sel2b,sel,exe as pexe,linhas as pl,paises,clubes
BASE.setdefault('ENDING.BIN',(0x8007eb38,0))
TOK={'{f}':b'\x81\x40','{o}':b'\x81\x9b','{d}':b'\x81\xa2','{x}':b'\x81\x7e','{O}':b'\x81\x9c','{X}':b'\x81\x9a','{Q}':b'\x81\xa1','{T}':b'\x81\xa3'}
def larga(t,maxl=54):
    """texto da caixa de ajuda: pares de letras; símbolos de botão alinhados em par"""
    o=b'';S=[]
    for l in t.split('\n'):
        vis=lambda x:len(x.replace('{','').replace('}',''))+x.count('{')
        while vis(l)>maxl:
            q=max(i for i,c in enumerate(l) if c==' ' and vis(l[:i])<=maxl-1);S.append(l[:q]);l=l[q+1:]
        S.append(l)
    for i,l in enumerate(S):
        b=b'';o_=b'';k=0
        while k<len(l):
            if l[k:k+3] in TOK:
                if len(b)&1:b+=bytes([ESP])
                b+=TOK[l[k:k+3]];k+=3
            elif l[k]=='·':o_+=b' ';k+=1
            elif l[k]=='\x0b':o_+=b'\x0b';k+=1
            else:b+=l[k].replace(' ',chr(ESP)).encode('latin1');k+=1
        if len(b)&1:b+=bytes([ESP])
        assert len(b)<=maxl,(len(b),l);o+=(b'\n' if i else b'')+o_+b
    return o
def repoe(n,d,itens,livres=(),vazios=(),fixos=()):
    """itens {posição:bytes}; livres [(a,b)] extra; vazios: textos aposentados (apontam para texto vazio)"""
    b,f0=BASE[n];refs={}
    for i in range(0,len(d)-3,4):refs.setdefault(struct.unpack_from('<I',d,i)[0],[]).append(i)
    L=[list(x) for x in livres]
    for o in list(itens)+list(vazios):
        e=d.index(b'\0',o);f=(e+4)&~3;assert b+o-f0 in refs,(n,hex(o),'sem ponteiro')
        L.append([o,f]);d[o:f]=bytes(f-o)
    L.sort();j=[]
    for x,y in L:
        if j and j[-1][1]>=x:j[-1][1]=max(y,j[-1][1])
        else:j.append([x,y])
    uni={}
    for o,t in itens.items():uni.setdefault(bytes(t) if o not in fixos else (o,bytes(t)),[]).append(o)
    if vazios:uni.setdefault(b'',[]).extend(vazios)
    falta=0
    for t,os_ in sorted(uni.items(),key=lambda x:-len(x[0] if isinstance(x[0],bytes) else x[0][1])):
        t=t if isinstance(t,bytes) else t[1];q=(len(t)+4)&~3;c=[v for v in j if v[1]-v[0]>=q]
        if not c:falta+=q;print('SEM LUGAR',n,hex(os_[0]),t[:30]);continue
        v=min(c,key=lambda v:v[1]-v[0]);a=v[0];v[0]+=q;d[a:a+len(t)]=t
        for o in os_:
            for r in refs[b+o-f0]:struct.pack_into('<I',d,r,b+a-f0)
    print(n,'sobra',sum(y-x for x,y in j),'falta',falta)
    return [(b+x-f0,y-x) for x,y in j if y>x]
# ------------------------------------------------ folha das palavras (960,256)
MEN='áâãàéêíóôõúç';SIM='-.:/&,ªº\'()?!+'
def cel16():
    g={};k=0
    for c in M.MAI+M.MIN+M.ACE+SIM:
        if k in(46,47):k=48
        p,w=M.celula(c);g[c]=(k%21*12,k//21*20,w+(0 if c not in"-.:/,'" else 1),p);k+=1
    assert k<=105;return g,k
CAP=13.;BASEL=14
def palavra(t):
    f=ImageFont.truetype(M.FT,1000);L=int(f.getlength(t))+300;im=Image.new('L',(L,1700),0);ImageDraw.Draw(im).text((100,1200),t,font=f,fill=255,anchor='ls')
    a=np.asarray(im,float)/255;ey=CAP/688;ex=ey/1.74*(.93 if len(t)<14 else .86);x0=np.where(a.any(0))[0][0];W=int(L*ex)+2;o=np.zeros((18,W))
    for y in range(18):
        ya=int(1200+(y-BASEL)/ey);yb=int(1200+(y+1-BASEL)/ey);r=a[max(ya,0):yb].mean(0) if yb>0 else np.zeros(L)
        for x in range(W):o[y,x]=r[int(x0+x/ex):int(x0+(x+1)/ex)].sum()*ex
    o=np.clip(o*1.25,0,1);w=int(np.where(o.max(0)>.12)[0][-1])+2;o=o[:,:w]
    p=np.rint(o*8).astype(int);s=np.zeros_like(p);s[1:,1:]=np.rint(o[:-1,:-1]*3).astype(int);s[:,1:]=np.maximum(s[:,1:],np.rint(o[:,:-1]*2).astype(int))
    return np.maximum(p,s).astype(np.uint8)
def folha960():
    g,k=cel16();T=np.zeros((256,256),np.uint8)
    for u,v,w,c in g.values():T[v:v+20,u:u+12]=c
    uk=(k%21)*12 if k>84 else 0
    faixas=[[uk,252,80],[160,256,100],[0,60,100],[0,256,120],[8,232,138],[8,232,156],[0,256,174],[0,256,192],[0,256,210],[0,256,228]]
    ps=set()
    for l,v,_ in pl.LIN.values():
        for x in list(l.values())+list(v.values()):ps.add(x[0] if isinstance(x,tuple) else x)
    pos={}
    for t,p in sorted(((t,palavra(t)) for t in ps),key=lambda z:-z[1].shape[1]):
        w=p.shape[1];c=[f for f in faixas if f[1]-f[0]>=w]
        assert c,('folha cheia',t);f=min(c,key=lambda f:f[1]-f[0]);T[f[2]:f[2]+18,f[0]:f[0]+w]=p;pos[t]=(f[0],f[2],w);f[0]+=w
    print('folha 960: sobra',sum(f[1]-f[0] for f in faixas));return g,T,pos
def poe960(A,T):
    P=(960,256);z=A.le(P,0,0,256,256);n=T.copy()
    n[100:120,60:160]=z[100:120,60:160]
    for u in(0,232):n[152:168,u:u+8]=z[152:168,u:u+8]
    A.poe(P,0,0,n)
def linhas_opcoes(d,g,pos):
    b=BASE['SELECT2.BIN'][0]
    def sp(o,t,x,y):u,v,w=pos[t];struct.pack_into('<BBBBhh',d,o,w,18,u,v,x,y)
    def nada(o):struct.pack_into('<BBBB',d,o,1,1,250,18)
    for a,(rot,val,sx) in pl.LIN.items():
        o0=a-b;G=grupos.grupo(d,o0);y=G[0][5]
        if sx is not None:struct.pack_into('<h',d,o0+4,sx)
        x0=(sx if sx is not None else G[0][4])+8;x1=G[1][4];s=next((i for i,e in enumerate(G) if e[6]==8),len(G))
        for i in range(2,s):
            if i in rot:sp(o0+10*i,rot[i][0],rot[i][1],y)
            elif a in(0x800f8240,0x800f87cc) and i==9:
                u,v,w,_=g['/'];struct.pack_into('<BBBBhh',d,o0+10*i,w,20,u,v,G[i][4]+3,y-2)
            else:nada(o0+10*i)
        if a==0x800f80b8:
            sp(o0+100,'Sim',0,y);sp(o0+110,'Não',0,y);val={10:'Sim',11:'Não'}
            for i,c in zip(range(12,24),'A-H1-8A-D1-4'):
                e=G[i]
                if c.isdigit():u,v,w=60+10*int(c),100,10
                else:u,v,w,_=g[c]
                struct.pack_into('<BBBBhh',d,o0+10*i,w,20,u,v,(59,70,81)[(i-12)%3],y-2)
        usa=set()
        if a==0x800f71a0:
            for q in((13,14,15),(16,17,18),(19,20,21),(22,23,24)):
                W=[pos[val[i][0] if isinstance(val[i],tuple) else val[i]][2] for i in q];x=(x0+x1-sum(W)-2)//2
                for i,w in zip(q,W):sp(o0+10*i,val[i][0] if isinstance(val[i],tuple) else val[i],x,y);x+=w+1
            usa|=set(range(13,25))
        for i,t in val.items():
            if i in usa:continue
            sp(o0+10*i,t,(x0+x1-pos[t][2])//2,y)
        if val and a!=0x800f80b8:
            for i in range(s+1,len(G)):
                if i not in val:nada(o0+10*i)
def nomes(d,g,ini,fim):
    b=BASE['SELECT2.BIN'][0];p=ini
    for a,t in pl.NOMES.items():
        G=grupos.grupo(d,a-b);W=sum(5 if c==' ' else g[c][2] for c in t);y=G[0][5]
        x=38-W//2 if a<0x800f7db0 else 156-W
        refs=[i for i in range(0,len(d)-3,4) if struct.unpack_from('<I',d,i)[0]==a];assert refs
        q=[]
        for c in t:
            if c==' ':x+=5;continue
            u,v,w,_=g[c];q.append((w,20,u,v,x,y));x+=w
        for r in refs:struct.pack_into('<I',d,r,b+p)
        for i,e in enumerate(q):struct.pack_into('<BBBBhhBB',d,p,*e,255 if i==len(q)-1 else 0,G[0][7]);p+=10
        p=(p+3)&~3
    assert p<=fim,(hex(p),hex(fim));print('nomes até',hex(p));return p
def imm(d,n,l):
    b,o=BASE[n]
    for a,v,w in l:
        i=a-b+o;assert struct.unpack_from('<H',d,i)[0]==v,(hex(a),d[i:i+4].hex(),v);struct.pack_into('<H',d,i,w)
def l1(t):return t.encode('latin1')
def sup(t):return bytes(fontes_pt.SUP.get(c,ord(c)) for c in t)
def tudo_liberado(d):
    """INIT.BIN monta o arquivo de opções padrão: já nasce com tudo liberado (bits 0-10 em +0x14, e +0xc para o jogo não anunciar de novo)"""
    antes=[0x24020002,0xa1200010,0xa1630007,0xa16004fe,0xa5220012,0x24020010,0xa1600501,0xa163000e,0xa1220002,0x24020002,0xa1620012,0x91230000]
    depois=[0x240207ff,0xa5620014,0xa562000c,0xa1200010,0xa1630007,0xa16004fe,0xa5280012,0x24020010,0xa1600501,0xa163000e,0xa1220002,0xa1680012]
    assert list(struct.unpack_from('<12I',d,0x6d0))==antes,[hex(x) for x in struct.unpack_from('<12I',d,0x6d0)];struct.pack_into('<12I',d,0x6d0,*depois)
def tudo():
    ler=lambda n:bytearray(open(R+'fs/'+n,'rb').read());N={};AR={}
    def P(n):return N.setdefault(n,ler(n))
    def arq(n):return AR.setdefault(n,Arq(n))
    g,T,pos=folha960()
    tudo_liberado(P('INIT.BIN'))
    # EXE
    e=P('SLPM_870.56');M.codigo_exe(e)
    at=lambda n:(lambda v:v-BASE[n][0]+BASE[n][1])
    fontes_pt.fonte7(asm,e,at('SLPM_870.56'),arq)
    it={o:sup(t) for o,t in pexe.T.items()};it.update({o:larga(t) for o,t in pexe.M.items()})
    ex=[]
    for o,(fim,ini,fi) in pexe.BARRA.items():
        z=bytes(e[o:fim]).rstrip(b'\0');q=z.index(b'\r');it[o]=l1(ini)+z[q+1:]
        if fi:assert b'\x91\xac\x82\xa2' in it[o];it[o]=it[o].replace(b'   \x91\xac\x82\xa2',b' '+l1(fi))
        ex.append((o,fim));e[o:fim]=b'A'*(fim-o-1)+b'\0'
    for o,t in{0x42448:b'OFF',0x4244c:b'ON'}.items():pass
    repoe('SLPM_870.56',e,it,fixos={o for o,t in pexe.T.items() if '\t' in t or 'Controle' in t or t=='Computador'}|set(pexe.BARRA));imm(e,'SLPM_870.56',pexe.REMENDOS)
    en=P('ENTER.BIN');imm(en,'ENTER.BIN',pexe.ENTER)
    # SELECT
    s=P('SELECT.BIN');M.fonte16(s,g);fontes_pt.fonte1(asm,s,at('SELECT.BIN'),arq)
    it={o:larga(t,56) for o,t in sel.M.items()};it.update({o:l1(t) for o,t in sel.L.items() if o!=0x1808})
    it.update({o:larga(t) for o,t in paises.paises(s,0xac0,0x1044).items()});it.update({o:larga(clubes.FULL[paises.REG_INV[t]]) for o,t in paises.paises(s,0xac0,0x1044).items() if t in paises.REG_INV});it.update({o:l1(t) for o,t in paises.maiusculas(s,0x1040,0x142c).items()});vagos=repoe('SELECT.BIN',s,it)
    fontes_pt.fonteplaca(asm,s,at('SELECT.BIN'),arq,vagos);fontes_pt.editor(asm,P('SELECT8.BIN'),at('SELECT8.BIN'))
    # SELECT2
    d=P('SELECT2.BIN');it={}
    for D in(sel2.LETREIROS,sel2b.L):it.update({o:l1(t) for o,t in D.items() if t is not None})
    for D in(sel2.DESCRICOES,sel2b.D):it.update({o:larga(t) for o,t in D.items()})
    it.update({o:l1(t) for o,t in paises.maiusculas(d,0x16b8,0x180c).items()});linhas_opcoes(d,g,pos)
    VZ=[o for o in sel2b.VAZIO];Q=0x3100
    # os nomes ocupam o começo dos textos aposentados
    import copy
    V=[]
    for o in VZ:
        f=(d.index(b'\0',o)+4)&~3;V.append((o,f))
    for o,f in V:d[o:f]=bytes(f-o)
    # quem aponta para texto aposentado: anota antes, porque os nomes novos reaproveitam os mesmos endereços
    b=BASE['SELECT2.BIN'][0];APO=[i for i in range(0,len(d)-3,4) if struct.unpack_from('<I',d,i)[0]-b in VZ]
    p=nomes(d,g,0x2558,Q)
    fora=[(max(a,p),f) for a,f in V if f>p]
    emp=[(o,f) for o,f in V]
    # ponteiros aposentados
    b=BASE['SELECT2.BIN'][0];zero=(p+3)&~3;d[zero:zero+4]=bytes(4)
    for i in APO:struct.pack_into('<I',d,i,b+zero)
    repoe('SELECT2.BIN',d,it,fixos=(0x4c98,0x4c9c),livres=[(max(a,zero+4),f) for a,f in fora if f>zero+4])
    for n in('BIN/DATSEL.BIN','BIN/DATSEL3.BIN'):poe960(arq(n),T)
    sc=P('SELECTC.BIN');fontes_pt.fonte_ed(asm,sc,at('SELECTC.BIN'),arq)
    extras(P,arq,g,pos,at)
    import nomes_jogo;nomes_jogo.tudo(P,asm,at)
    z=P('ENDING.BIN');repoe('ENDING.BIN',z,{o:l1(clubes.FINAL[t]) for o,t in paises.maiusculas(z,0x4e8,0x63c).items()})
    for n in('SELECT.BIN','SELECT8.BIN','REPLAYS.BIN'):clubes.siglas(P(n))
    import functools;enc1=functools.lru_cache(None)(enc)
    for n,A in AR.items():N[n]=A.fecha(enc1)
    return N
def extras(P,arq,g,pos,at):
    import menusimg
    menusimg.menus(arq);menusimg.grupos_ingles(arq);menusimg.grupos_menus(P('SELECT2.BIN'),BASE['SELECT2.BIN'][0])
    import ligaimg
    ligaimg.tudo(P,arq,repoe,larga,l1,imm)
    import partidaimg
    partidaimg.tudo(P,larga,sup);partidaimg.imagens(arq);partidaimg.grandes(P,arq);partidaimg.rotulos(arq);partidaimg.nomes_estadio(arq)
    import edicao
    edicao.tudo(P,larga,sup);edicao.letras(P,arq)
if __name__=='__main__':M.grava(R+'pt.bin',tudo())
