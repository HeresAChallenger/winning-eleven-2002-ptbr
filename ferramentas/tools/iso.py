import struct,os,sys
def ler(img='/root/work/en/en.bin'): return open(img,'rb')
def setor(f,l,n=1):
    f.seek(l*2352);d=f.read(n*2352);return b''.join(d[i*2352+24:i*2352+2072] for i in range(n))
def lista(f):
    p=setor(f,16);out=[]
    def pasta(l,z,c):
        d=setor(f,l,-(-z//2048))
        for b in range(0,z,2048):
            o=b
            while o<b+2048 and d[o]:
                L=d[o];nm=d[o+33:o+33+d[o+32]]
                if nm not in(b'\0',b'\1'):
                    a,s=struct.unpack_from('<I',d,o+2)[0],struct.unpack_from('<I',d,o+10)[0];n=c+nm.decode().split(';')[0]
                    if d[o+25]&2:pasta(a,s,n+'/')
                    else:out.append((n,a,s))
                o+=L
    pasta(*struct.unpack_from('<I',p,158),struct.unpack_from('<I',p,166)[0],'');return out
if __name__=='__main__':
    f=ler()
    for n,l,s in lista(f):
        f.seek(l*2352+18);sub=f.read(1)[0] if l*2352<306834864 else -1
        print(n,l,s,hex(sub))
        if s and sub in(8,9,0x89) :
            p='/root/work/fs/'+n;os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'wb').write(setor(f,l,-(-s//2048))[:s])
