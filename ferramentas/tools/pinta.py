# redesenha rótulos que são imagem
import numpy as np
from PIL import Image,ImageFont,ImageDraw
D='/usr/share/fonts/truetype/liberation/Liberation'
SANS,SERIF=D+'Sans-Bold.ttf',D+'Serif-Regular.ttf';ITAL=D+'Sans-BoldItalic.ttf';FINA=D+'Sans-Regular.ttf'
def alfa(t,cap,base,h,maxw,razao=.57,fonte=SANS,ganho=1.25,esp=0):
    """matriz 0..1 (h linhas) com o texto; razao = largura/altura do ponto; encolhe se passar de maxw"""
    f=ImageFont.truetype(fonte,400);cx=[f.getbbox('H',anchor='ls')];H=-cx[0][1];L=int(f.getlength(t))+200
    im=Image.new('L',(L,900),0);ImageDraw.Draw(im).text((100,600),t,font=f,fill=255,anchor='ls');a=np.asarray(im,float)/255
    xs=np.where(a.any(0))[0];a=a[:,xs[0]:xs[-1]+1];ey=cap/H;ex=ey*razao;W=a.shape[1]*ex
    if W>maxw:ex*=maxw/W;W=maxw
    W=int(np.ceil(W-1e-6));o=np.zeros((h,W))
    for y in range(h):
        p,q=600+(y-base)/ey,600+(y+1-base)/ey
        if q<=0 or p>=900:continue
        r=a[int(max(p,0)):int(min(q,900))].mean(0)
        for x in range(W):o[y,x]=r[int(x/ex):max(int((x+1)/ex),int(x/ex)+1)].mean() if x/ex<len(r) else 0
    return np.clip(o*ganho,0,1)
def lut(o,v):return np.array(v,np.uint8)[np.rint(o*(len(v)-1)).astype(int)]
def caixa(m,w,h,al='c',fundo=0,dy=0):
    r=np.full((h,w),fundo,np.uint8);x={'c':(w-m.shape[1])//2,'e':0,'d':w-m.shape[1]}[al];n=min(h,m.shape[0]);r[:n,x:x+m.shape[1]]=m[:n];return r
def sombra(o,cheio=8,som=2):
    p=np.rint(o*cheio).astype(int);s=np.zeros_like(p);s[1:,1:]=np.rint(o[:-1,:-1]*(som+1)).astype(int);s[:,1:]=np.maximum(s[:,1:],np.rint(o[:,:-1]*som).astype(int));return np.maximum(p,s).astype(np.uint8)
def contorno(o,dentro,borda,lim=.45):
    """letra cheia com contorno de 1 ponto"""
    m=np.pad(o>lim,1);b=np.zeros_like(m)
    for dy in(-1,0,1):
        for dx in(-1,0,1):b|=np.roll(np.roll(m,dy,0),dx,1)
    r=np.where(m,dentro,np.where(b,borda,0)).astype(np.uint8);return r
