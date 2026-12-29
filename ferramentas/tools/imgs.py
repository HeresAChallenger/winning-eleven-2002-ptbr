# decodifica as tabelas de imagem de um arquivo BIN/ carregado em 0x800f0000
import struct,sys
sys.path.insert(0,'/root/work/tools')
from lz import dec
from PIL import Image
import numpy as np
B=0x800f0000
def tabela(d,b=B):
    o=[];vis=set()
    n=4
    for t in struct.unpack('<4I',d[:16]):
        a=t-b
        while 0<=a<len(d)-15 and a not in vis:
            vis.add(a);k,x,y,w,h,z,p=struct.unpack('<HHHHHHI',d[a:a+16])
            if k not in(9,10):break
            o.append((a,k,x,y,w,h,p-b));a+=16
    return o
def bpp4(raw,w,h):
    a=np.frombuffer(raw[:w*2*h].ljust(w*2*h,b'\0'),np.uint8).reshape(h,w*2);r=np.zeros((h,w*4),np.uint8);r[:,0::2]=a&15;r[:,1::2]=a>>4;return r
if __name__=='__main__':
    for f in sys.argv[1:]:
        d=open('/root/work/fs/BIN/%s.BIN'%f,'rb').read();V=np.zeros((512,4096),np.uint8);V[:]=0
        xs=[]
        for a,k,x,y,w,h,p in tabela(d):
            try:r,e=dec(d,p)
            except IndexError:print('erro',hex(a));continue
            if len(r)!=w*h*2:print(f,hex(a),k,x,y,w,h,len(r),w*h*2)
            if k==10:V[y:y+h,x*4:x*4+w*4]=bpp4(r,w,h)*17;xs.append(x)
        for x0 in sorted({x//64*64 for x in xs}):
            for y0 in(0,256):
                t=V[y0:y0+256,x0*4:x0*4+256]
                if t.any():Image.fromarray(t).resize((512,512)).save('/root/work/tex/%s_%d_%d.png'%(f,x0,y0))
