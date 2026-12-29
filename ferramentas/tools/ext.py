# lista todos os textos apontados por ponteiros (ou lui/addiu) em cada programa
import struct,sys
B={'SLPM_870.56':(0x80010000,0x800),'SELECT.BIN':(0x8007eb38,0),'SELECT2.BIN':(0x800cb000,0)}
K={0xe0+i:c for i,c in enumerate('ガギグゲゴザジズゼゾダヂヅデドバビブベボパピプペポヴ')}
def leg(b):
    o='';i=0
    while i<len(b):
        c=b[i]
        if (0x81<=c<=0x84 or 0x88<=c<=0x97) and i+1<len(b) and b[i+1]>=0x40:
            try:o+=b[i:i+2].decode('cp932');i+=2;continue
            except:pass
        o+=K.get(c) or (bytes([c]).decode('cp932') if 0xa1<=c<0xe0 else chr(c) if 32<=c<127 else '\\n' if c==10 else '<%02x>'%c);i+=1
    return o
if __name__=='__main__':
    import glob
    r=open('/root/work/r/ram_m.bin','rb').read()
    # bases dos demais: ponteiros da tabela inicial
    import collections
    for p in sys.argv[1:]:
        x=open('/root/work/fs/'+p,'rb').read()
        W=struct.unpack('<%dI'%(len(x)//4),x[:len(x)//4*4])
        # alvos de jal e funções (addiu sp,-n)
        f=[i*4 for i,w in enumerate(W) if w>>16==0x27bd and w&0x8000]
        j=collections.Counter(((w&0x3ffffff)<<2)|0x80000000 for w in W if w>>26==3)
        c=collections.Counter()
        for a,n in j.items():
            for g in f:c[a-g]+=1
        print(p,hex(len(x)),[(hex(b),n) for b,n in c.most_common(2)],len(f))
