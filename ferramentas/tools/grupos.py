# grupos de sprites {w,h,u,v,dx s16,dy s16,fim,clut}: acha pelos ponteiros e desenha
import struct,sys,os
sys.path.insert(0,'/root/work/tools')
from lista import BASE,le
import numpy as np
from PIL import Image,ImageDraw
def grupo(d,i):
    o=[]
    while i+10<=len(d) and len(o)<120:
        w,h,u,v,x,y,f,c=struct.unpack_from('<BBBBhhBB',d,i)
        if f not in(0,8,255):return None
        if f!=8:
            if not(1<=w<=255 and 1<=h<=128 and u+w<=256 and v+h<=256 and abs(x)<340 and abs(y)<260):return None
        o.append((w,h,u,v,x,y,f,c));i+=10
        if f==255:return o
    return None
def todos(n):
    d=le(n);b,o=BASE[n];R={}
    for i in range(0,len(d)-3,4):
        a=struct.unpack_from('<I',d,i)[0]
        if b<=a<b+len(d)-o and a%2==0:
            g=grupo(d,a-b+o)
            if g:R.setdefault(a,[g,[]])[1].append(i)
    return R
def folha(raw,x,y):
    v=np.fromfile(raw,'<u2')[:1024*512].reshape(512,1024);p=v[y:y+256,x:x+64];q=np.zeros((256,256),np.uint8)
    for i in range(4):q[:,i::4]=p>>4*i&15
    return q*17
def desenha(g,F):
    L=[e for e in g if e[6]!=8]
    x0=min(e[4] for e in L);y0=min(e[5] for e in L);W=max(e[4]+e[0] for e in L)-x0;H=max(e[5]+e[1] for e in L)-y0
    im=np.zeros((H,W),np.uint8)
    for w,h,u,v,x,y,f,c in L[::-1]:
        s=F[v:v+h,u:u+w];t=im[y-y0:y-y0+h,x-x0:x-x0+w];m=s>0;t[m]=s[m]
    return Image.fromarray(im)
def folhao(R,F,out,filtro=lambda a,g:True,larg=1500,esc=1):
    K=[(a,desenha(g[0],F)) for a,g in sorted(R.items()) if filtro(a,g[0])];S=Image.new('L',(larg,6000));D=ImageDraw.Draw(S);x=y=0;hm=0
    for a,im in K:
        im=im.resize((im.width*esc,im.height*esc));w=max(im.width,50)+6
        if x+w>larg:x=0;y+=hm+2;hm=0
        S.paste(im,(x,y+10));D.text((x,y),'%05x'%(a&0xfffff),fill=255);x+=w;hm=max(hm,im.height+11)
    S.crop((0,0,larg,min(6000,y+hm))).save(out);print(len(K),y+hm)
if __name__=='__main__':
    n,raw,x,y,out=sys.argv[1:6];R=todos(n);folhao(R,folha(raw,int(x),int(y)),out,lambda a,g:True)
