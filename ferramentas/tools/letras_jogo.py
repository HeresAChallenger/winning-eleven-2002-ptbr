# fontes do jogo (partida e edição): minúsculas copiadas da folha da edição, acentos desenhados por cima
import sys,struct,numpy as np
sys.path.insert(0,'/root/work/tools')
from folhas import Arq
from fonte_orig import *
MIN='abcdefghijklmnopqrstuvwxyz';ACE='áâãàéêíóôõúç'
BASEL=dict(zip(ACE,'aaaaeeiooouc'))
def H(s):return np.array([[0 if c=='.' else int(c,16) for c in l] for l in s.split()],np.uint8)
AC={'á':H('...5555 ..5af5. ..5ff..'),'â':H('..555.. .5a9a5. .5f5ff.'),'ã':H('.55555. 5a99a5. 5f5ff..'),'à':H('.555... .5fa5.. ..5ff..')}
AC.update({'é':AC['á'],'ê':AC['â'],'í':H('.5555 5af5. 5ff..'),'ó':AC['á'],'ô':AC['â'],'õ':AC['ã'],'ú':AC['á']})
def mede_ed(m,c):
    m.mem_write(0x1f8000b8,bytes(64))
    for r,v in((4,c),(5,0),(6,0),(7,0),(29,0x80310000),(31,0x80320000)):m.reg_write(UC_MIPS_REG_0+r,v)
    m.emu_start(0x8010bb04,0x80320000,count=20000);x=m.mem_read(0x1f8000b8,32);return x[0xe],x[0xf],x[8]
def maq_ed():
    m=maquina();m.mem_write(0xfc000,le('SELECTC.BIN'));return m
def glifos():
    m=maq_ed();E=Arq('BIN/EDT_2D.BIN');P=(704,256);g={}
    for c in MIN:
        u,v,w=mede_ed(m,ord(c));g[c]=E.le(P,u,v,w,12)
    for c in ACE:
        b=g[BASEL[c]].copy()
        if c=='ç':
            b=np.vstack([b[1:],np.zeros((1,b.shape[1]),np.uint8)]);b[10,3:6]=(5,0xa,5);b[11,2:6]=(5,0xa,0xf,0);b[9:10,3:6]=np.maximum(b[9:10,3:6],5)
        elif c=='í':
            b[:5]=0;b[1:4,1:6]=AC['í'];b[4,0:6]=(0,5,5,5,5,0)
        else:
            a=AC[c];b[:4]=0 if c in'' else b[:4];x=1;h,w=a.shape;b[0:3,x:x+w]=np.maximum(b[0:3,x:x+w],a)
        g[c]=b
    return g
