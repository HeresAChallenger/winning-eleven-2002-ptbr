# folhas de imagem 4bpp dentro dos BIN/*: abre, desenha e regrava comprimido
import struct,numpy as np
from imgs import tabela,B
from lz import dec
class Arq:
    def __init__(s,n,base=B):
        s.n=n;s.base=base;s.d=bytearray(open('/root/work/fs/'+n,'rb').read());s.T=tabela(s.d,base);s.q={};s.so=None
    def _b(s,x,y):
        for i,t in enumerate(s.T):
            a,k,tx,ty,w,h,p=t
            if (s.so is None or a in s.so) and k==10 and tx<=x<tx+w and ty<=y<ty+h:
                if i not in s.q:
                    m=np.frombuffer(dec(s.d,p)[0],np.uint8).reshape(-1,w*2);z=np.zeros((len(m),w*4),np.uint8);z[:,0::2]=m&15;z[:,1::2]=m>>4;s.q[i]=[z,z.copy()]
                return s.q[i][0],(x-tx)*4,y-ty,w*4,h
        raise KeyError((s.n,x,y))
    def le(s,pag,u,v,w,h):
        o=np.zeros((h,w),np.uint8)
        for y in range(h):
            x=0
            while x<w:
                z,cx,cy,W,H=s._b(pag[0]+(u+x)//4,pag[1]+v+y);cx+=(u+x)%4;n=min(W-cx,w-x);o[y,x:x+n]=z[cy,cx:cx+n];x+=n
        return o
    def poe(s,pag,u,v,m):
        h,w=m.shape;assert u+w<=256 and v+h<=256,(s.n,u,v,w,h)
        for y in range(h):
            x=0
            while x<w:
                z,cx,cy,W,H=s._b(pag[0]+(u+x)//4,pag[1]+v+y);cx+=(u+x)%4;n=min(W-cx,w-x);z[cy,cx:cx+n]=m[y,x:x+n];x+=n
    def limpa(s,pag,u,v,w,h):s.poe(pag,u,v,np.zeros((h,w),np.uint8))
    def fecha(s,enc,log=print):
        """regrava; o que não couber no próprio lugar vai para as sobras das outras imagens ou, em último caso, o fim"""
        P=sorted({t[6] for t in s.T}|{t[0] for t in s.T});grandes=[];sobra=[]
        for i,(z,o) in s.q.items():
            if (z==o).all():continue
            a,k,x,y,w,h,p=s.T[i];n=enc((z[:,0::2]|z[:,1::2]<<4).astype(np.uint8).tobytes());prox=min([v for v in P if v>p]+[len(s.d)])
            assert sum(t[6]==p for t in s.T)==1,(s.n,'imagem repetida')
            if len(n)<=prox-p:s.d[p:p+len(n)]=n;sobra.append([(p+len(n)+3)&~3,prox])
            else:grandes.append((n,a));sobra.append([p,prox]);log(s.n,x,y,len(n),"de",prox-p)
        for n,a in sorted(grandes,key=lambda v:-len(v[0])):
            c=[v for v in sobra if v[1]-v[0]>=len(n)]
            if c:v=min(c,key=lambda v:v[1]-v[0]);q=v[0];v[0]=(q+len(n)+3)&~3;s.d[q:q+len(n)]=n
            else:
                while len(s.d)%4:s.d.append(0)
                q=len(s.d);s.d+=n;log(s.n,'NO FIM DO ARQUIVO',len(n))
            struct.pack_into('<I',s.d,a+12,q+s.base)
        return s.d
