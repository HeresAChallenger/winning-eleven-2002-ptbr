import struct,sys
from ext import leg
BASE={'SLPM_870.56':(0x80010000,0x800),'SELECT.BIN':(0x8007eb38,0),'SELECT2.BIN':(0x800cb000,0),'SELECT3.BIN':(0x800cb000,0),'SELECT4.BIN':(0x800fc000,0),'SELECT5.BIN':(0x800fc000,0),'SELECT7.BIN':(0x800fc000,0),'SELECT8.BIN':(0x800cb000,0),'SELECTC.BIN':(0x800fc000,0),'SELFORM.BIN':(0x8014a000,0),'REPLAYS.BIN':(0x8014a000,0),'RESULT.BIN':(0x80149800,0),'TRAINING.BIN':(0x8014a000,0),'ENTER.BIN':(0x8007eb38,0),'PKMATCH.BIN':(0x80149800,0),'GAME.BIN':(0x8007eb38,0)}
def le(n):return open('/root/work/fs/'+n,'rb').read()
def refs(n):
    """alvo -> lista de ('p',pos) ou ('c',lui,addiu)"""
    d=le(n);b,o=BASE[n];R={}
    W=struct.unpack('<%dI'%(len(d)//4),d[:len(d)//4*4])
    for i,w in enumerate(W):
        if 0x80010000<=w<0x80200000:R.setdefault(w,[]).append(('p',i*4))
        elif w>>26==9:
            rs=w>>21&31;im=w&0xffff;im-=(im&0x8000)<<1
            if rs in(0,29):continue
            for k in range(1,14):
                if i-k<0:break
                v=W[i-k]
                if v>>26==15 and v>>16&31==rs:
                    a=((v&0xffff)<<16)+im
                    if 0x80010000<=a<0x80200000:R.setdefault(a,[]).append(('c',(i-k)*4,i*4))
                    break
    return R
def textos(n,R=None):
    d=le(n);b,o=BASE[n];R=R or refs(n);out=[]
    for a in sorted(R):
        i=a-b+o
        if o<=i<len(d) and (i==0 or i%4==0):
            e=d.find(b'\0',i);s=d[i:e]
            if 1<=len(s)<500:
                if any(c<32 and c not in(1,2,3,4,5,6,7,8,9,10,11,12,13) for c in s):continue
                out.append((i,s,R[a]))
    return out
def cara(s):
    # parece texto de menu?
    t=leg(s);n=len(s);k=sum(0xa1<=c<0xfb for c in s);a=sum(48<=c<123 or c==32 for c in s)
    j=sum(0x3000<=ord(c)<0xa000 or 0xff00<=ord(c)<0xff60 for c in t)
    return j>=2 or (n>=2 and (k+a+sum(0x80<=c<0xa0 for c in s)+sum(c in b".-/&'()%+,:!?$#*" for c in s))>=n)
if __name__=='__main__':
    for n in sys.argv[1:]:
        for i,s,r in textos(n):
            if cara(s):print('%05x %3d %s %s'%(i,len(s),'p'*sum(x[0]=='p' for x in r)+'c'*sum(x[0]=='c' for x in r),leg(s)))
