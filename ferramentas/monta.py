import struct,sys,os,shutil
R='/root/work/';sys.path[:0]=[R+'tools',R+'pt']
from fonte_6x13 import LETRAS
from lz import dec
from PIL import Image,ImageFont,ImageDraw
import numpy as np
import iso,sel2
from keystone import *
ks=Ks(KS_ARCH_MIPS,KS_MODE_MIPS32|KS_MODE_LITTLE_ENDIAN)
import re
def asm(s,a):
    # o montador erra ao acaso em jal/j para rótulo: resolve o endereço aqui
    if re.search(r'\bjal?\s+[a-zA-Z_]',s):
        L=[x.strip() for x in s.split('\n')];n=0;P={}
        for l in L:
            if l.endswith(':'):P[l[:-1]]=a+n
            elif l and not l.startswith('.'):n+=4
        s='\n'.join(re.sub(r'^(jal?)\s+([a-zA-Z_]\w*)$',lambda m:'%s 0x%x'%(m[1],P[m[2]]),l) for l in L)
        b=asm(s,a);assert len(b)==n,(len(b),n);return b
    t='.set noreorder\n.set noat\n'+s;
    try:return bytes(ks.asm(t,a)[0])
    except Exception:
        for l in s.split('\n'):
            if l.strip() and ':' not in l and not l.strip().startswith(('b','j')):
                try:ks.asm(l,a)
                except Exception as e:print('ERRO',l,e)
        raise
ESP=0x7f
def cod(t):return t.replace(' ',chr(ESP)).encode('latin1')
def linhas(t):
    o=b''
    for i,l in enumerate(t.split('\n')):
        assert len(l)<=54,(len(l),l)
        b=cod(l);b+=bytes([ESP])*(len(b)&1);o+=(b'\n' if i else b'')+b
    return o
# ---------------- textos
def repoe(d,base,itens):
    refs={}
    for i in range(0,len(d)-3,4):refs.setdefault(struct.unpack_from('<I',d,i)[0],[]).append(i)
    livres=[]
    for o in itens:
        e=d.index(b'\0',o);f=(e+4)&~3
        assert base+o in refs,hex(o)
        livres.append([o,f]);d[o:f]=bytes(f-o)
    livres.sort();j=[]
    for a,b in livres:
        if j and j[-1][1]==a:j[-1][1]=b
        else:j.append([a,b])
    falta=0
    for o,t in sorted(itens.items(),key=lambda x:-len(x[1])):
        n=(len(t)+4)&~3
        c=[v for v in j if v[1]-v[0]>=n]
        if not c:falta+=n;print('sem lugar',hex(o),n);continue
        v=min(c,key=lambda v:v[1]-v[0]);a=v[0];v[0]+=n;d[a:a+len(t)]=t
        for r in refs[base+o]:struct.pack_into('<I',d,r,base+a)
    print('sobra',sum(b-a for a,b in j),'falta',falta)
    return [tuple(v) for v in j if v[1]>v[0]]
# ---------------- letras dos menus
MAI='ABCDEFGHIJKLMNOPQRSTUVWXYZ';MIN='abcdefghijklmnopqrstuvwxyz'
ACE='áâãàéêíóôõúçÁÂÃÉÊÍÓÔÕÚÇ'
FT='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def letra(c,E=16,cap=13.0,base=16):
    f=ImageFont.truetype(FT,1000);capr=729-0  # unidades: altura das maiúsculas por 1000
    im=Image.new('L',(1400,1700),0);ImageDraw.Draw(im).text((200,1200),c,font=f,fill=255,anchor='ls')
    ey=cap/688;ex=ey/1.74*1.02
    a=np.asarray(im,float)/255
    xs=np.where(a.any(0))[0];x0=xs[0]
    # célula de 11 x 20 com a tinta a partir da coluna 0
    out=np.zeros((20,12))
    for y in range(20):
        ya=1200+(y-base)/ey;yb=1200+(y+1-base)/ey
        if ya<0 or ya>=1700:continue
        faixa=a[int(max(0,ya)):int(min(1700,yb))].mean(0)
        for x in range(12):
            xa=x0+x/ex;out[y,x]=faixa[int(xa):int(xa+1/ex)].sum()*ex if xa<1400 else 0
    out=np.clip(out*1.25,0,1);w=int(np.where(out.max(0)>.12)[0][-1])+1
    return out,min(w,11)
def celula(c):
    m,w=letra(c);t=np.rint(m*8).astype(int)
    s=np.zeros_like(t);s[1:,1:]=np.rint(m[:-1,:-1]*3).astype(int);s[:,1:]=np.maximum(s[:,1:],np.rint(m[:,:-1]*2).astype(int))
    return np.maximum(t,s).astype(np.uint8),min(w,12)
def larguras():
    g={};k=0
    for c in MAI+MIN+ACE:
        if k in(46,47):k=48
        p,w=celula(c);g[c]=(k%21*12,k//21*20,w,p);k+=1
    assert k<=84,k
    return g
# ---------------- LZ
def enc(s):
    from functools import lru_cache
    n=len(s);INF=1<<30;custo=[0]*(n+1);esc=[None]*n
    # melhor casamento por posição
    tab={};longo=[None]*n;curto=[None]*n
    ult={}
    pos={}
    for i in range(n):
        k=s[i:i+3]
        best=(0,0)
        if len(k)==3:
            for j in reversed(pos.get(k,[])[-64:]):
                if i-j>1023:break
                l=3
                while l<34 and i+l<n and s[j+l]==s[i+l]:l+=1
                if l>best[0]:best=(l,i-j)
                if l==34:break
            pos.setdefault(k,[]).append(i)
        longo[i]=best
        b2=(0,0)
        for dd in range(1,min(16,i)+1):
            l=0
            while l<5 and i+l<n and s[i-dd+l]==s[i+l]:l+=1
            if l>b2[0]:b2=(l,dd)
        curto[i]=b2
    for i in range(n-1,-1,-1):
        c=9+custo[i+1];e=('l',1)
        for l in range(3,longo[i][0]+1):
            v=17+custo[i+l]
            if v<c:c=v;e=('L',l)
        for l in range(2,curto[i][0]+1):
            v=9+custo[i+l]
            if v<c:c=v;e=('S',l)
        for l in range(8,min(70,n-i)+1):
            v=9+8*l+custo[i+l]
            if v<c:c=v;e=('R',l)
        custo[i]=c;esc[i]=e
    o=bytearray();ctl=None;nb=8;i=0
    def bit(b):
        nonlocal ctl,nb
        if nb==8:o.append(0);ctl=len(o)-1;nb=0
        o[ctl]|=b<<nb;nb+=1
    while i<n:
        t,l=esc[i]
        if t=='l':bit(0);o.append(s[i])
        elif t=='L':dd=longo[i][1];bit(1);o.append((l-3)<<2|dd>>8);o.append(dd&255)
        elif t=='S':bit(1);o.append((l+6)<<4|(curto[i][1]-1))
        else:bit(1);o.append(l+0xb8);o+=s[i:i+l]
        i+=l
    bit(1);o.append(0xff)
    assert dec(bytes(o),0)[0]==s;return bytes(o)
def troca_folha(d,g):
    from imgs import tabela,B
    T=tabela(d)
    for a,k,x,y,w,h,p in T:
        if y==256 and x in(960,992):
            raw,e=dec(d,p);m=np.frombuffer(raw,np.uint8).reshape(128,64).copy();q=np.zeros((128,128),np.uint8);q[:,0::2]=m&15;q[:,1::2]=m>>4
            off=(x-960)*4;tela=np.zeros((128,256),np.uint8);tela[:,off:off+128]=q
            tela[0:80]=0
            for u,v,wd,c in g.values():
                tela[v:v+20,u:u+12]=c
            q=tela[:,off:off+128];m=(q[:,0::2]|q[:,1::2]<<4).astype(np.uint8).tobytes();n=enc(m)
            prox=min([t[6] for t in T if t[6]>p]+[len(d)])
            print('folha',x,'original',e-p,'novo',len(n),'espaço',prox-p)
            if len(n)<=prox-p:d[p:p+len(n)]=n
            else:
                while len(d)%4:d.append(0)
                z=len(d);d+=n;struct.pack_into('<I',d,a+12,z+B)
# ---------------- código
def codigo_exe(d):
    at=lambda v:v-0x80010000+0x800
    beec,fim=0x8003beec,0x8003c4cc
    d[at(beec):at(fim)]=bytes(fim-beec)
    car=[ESP]+list(range(0x21,0x7f))+[ord(c) for c in 'áâãàéêíóôõúçÁÂÃÀÉÊÍÓÔÕÚÇñü']
    idx=bytearray(0x100);gl=b''
    n=1;gl=bytes(8)
    for c in car[1:]:
        ch=chr(c)
        if ch in LETRAS:b=LETRAS[ch]
        elif ch in EXTRA:b=EXTRA[ch]
        else:continue
        r=[x>>3 for x in b[1:13]]
        gl+=struct.pack('<II',sum(v<<5*i for i,v in enumerate(r[:6])),sum(v<<5*i for i,v in enumerate(r[6:])));idx[c]=n;n+=1
    IDX=(beec+0x120);tabi=bytes(idx[0x21:0x100])
    TI=IDX;TG=(TI+len(tabi)+3)&~3
    code=asm(f'''
     velha:
      j 0x8003873c
      andi $a0,$a0,0xffff
     pt:
      srl $t0,$a0,8
      andi $t0,$t0,0xff
      sltiu $t1,$t0,0x80
      bnez $t1,novo
      sltiu $t1,$t0,0xa0
      bnez $t1,velha
      nop
     novo:
      lbu $t9,7($s7)
      li $t8,1
      li $a2,0xff
      beqz $t9,larga
      li $a3,8
      li $t8,0
      li $a2,0xcc
      li $a3,6
     larga:
      li $a1,2
     umaletra:
      sltiu $t1,$t0,0x21
      bnez $t1,vazio
      lui $t2,{(TI-0x21+0x8000)>>16}
      addu $t2,$t2,$t0
      lbu $t2,{((TI-0x21)&0xffff)-0x10000 if (TI-0x21)&0x8000 else (TI-0x21)&0xffff}($t2)
      b tem
      nop
     vazio:
      move $t2,$zero
     tem:
      sll $t2,$t2,3
      lui $t3,{(TG+0x8000)>>16}
      addu $t2,$t2,$t3
      addiu $t2,$t2,{(TG&0xffff)-0x10000 if TG&0x8000 else TG&0xffff}
      lui $t3,0x1f80
      ori $t3,$t3,0x370
      li $t4,12
     linha:
      li $t1,6
      beq $t4,$t1,recarga
      li $t1,12
      bne $t4,$t1,segue
      nop
     recarga:
      lw $t5,0($t2)
      addiu $t2,$t2,4
     segue:
      move $t6,$t8
      li $t7,16
     ponto:
      and $t1,$t5,$t7
      beqz $t1,apaga
      srl $t1,$t6,1
      addu $t1,$t1,$t3
      andi $t9,$t6,1
      sll $t9,$t9,2
      li $v1,0xf
      sllv $v1,$v1,$t9
      and $v1,$v1,$a2
      lbu $t9,0($t1)
      nop
      or $v1,$v1,$t9
      sb $v1,0($t1)
     apaga:
      srl $t7,$t7,1
      bnez $t7,ponto
      addiu $t6,$t6,1
      srl $t5,$t5,5
      addiu $t4,$t4,-1
      bnez $t4,linha
      addiu $t3,$t3,8
      addu $t8,$t8,$a3
      addiu $a1,$a1,-1
      bnez $a1,umaletra
      andi $t0,$a0,0xff
      j 0x80033418
      nop
    ''',beec)
    assert len(code)<=0x120,len(code)
    assert TG+len(gl)<=fim,(hex(TG+len(gl)),hex(fim))
    d[at(beec):at(beec)+len(code)]=code;d[at(TI):at(TI)+len(tabi)]=tabi;d[at(TG):at(TG)+len(gl)]=gl
    d[at(0x800331b8):at(0x800331b8)+4]=asm(f'jal {beec+8}',0x800331b8)[:4]
    print('letras',n,'livre',fim-TG-len(gl))
EXTRA={'ñ':LETRAS['ã'][:5]+LETRAS['n'][5:],'ü':b'\0\0\x50\x50\0'+LETRAS['u'][5:],'/':b'\0\0\x08\x08\x10\x10\x20\x40\x40\x80\x80\0\0','+':b'\0\0\0\0\x20\x20\xf8\x20\x20\0\0\0\0','%':b'\0\0\x48\xa8\x50\x10\x20\x40\x50\xa8\x90\0\0','&':b'\0\0\x40\xa0\xa0\x40\xa0\x98\x90\x90\x68\0\0',';':b'\0\0\0\0\x20\x70\x20\0\0\x30\x20\x40\0','=':b'\0\0\0\0\0\xf8\0\xf8\0\0\0\0\0'}
def fonte16(d,g):
    base=0x8007eb38;f=0x8008fae0;at=lambda v:v-base
    velho=bytes(d[at(0x800bebb8):at(0x800bebb8)+48])
    tab=[0]*0xe0
    def poe(c,u,v,w):
        tab[c-0x20]=(u,v,w)
    for i in range(1,16):poe(0x20+i,*velho[3*i:3*i+3])
    for i in range(10):poe(0x30+i,60+10*i,100,10)
    for c,(u,v,w,_) in g.items():poe(ord(c),u,v,w)
    T=f+0x28
    code=asm(f'''
      andi $v1,$a1,0xff
      sll $v0,$v1,1
      addu $v1,$v0,$v1
      lui $v0,{(T-0x60+0x8000)>>16}
      addu $v1,$v1,$v0
      lbu $v0,{lo(T-0x60)}($v1)
      lbu $a1,{lo(T-0x5f)}($v1)
      lbu $v1,{lo(T-0x5e)}($v1)
      sb $v0,1($a0)
      jr $ra
      nop
    ''',f) if 0 else None
    T=f+0x30
    code=asm(f'''
      andi $v1,$a1,0xff
      sll $v0,$v1,1
      addu $v1,$v0,$v1
      lui $v0,{(T-0x60+0x8000)>>16}
      addu $v1,$v1,$v0
      lbu $v0,{lo(T-0x60)}($v1)
      lbu $a1,{lo(T-0x5f)}($v1)
      sb $v0,1($a0)
      lbu $v1,{lo(T-0x5e)}($v1)
      sb $a1,2($a0)
      jr $ra
      sb $v1,3($a0)
    ''',f)
    tb=b''.join(bytes(t or (0,60,1)) for t in tab)
    assert len(code)<=0x30 and 0x30+len(tb)<=0x8008fdb0-f,(len(code),len(tb))
    d[at(f):at(0x8008fdb0)]=bytes(0x8008fdb0-f);d[at(f):at(f)+len(code)]=code;d[at(T):at(T)+len(tb)]=tb
def lo(v):v&=0xffff;return v-0x10000 if v&0x8000 else v
CRESCE=set()
def grava(saida,novos):
    shutil.copyfile(R+'en/en.bin',saida)
    f=open(saida,'r+b');L={n:(l,s) for n,l,s in iso.lista(f)};ini=sorted(l for l,_ in L.values())
    for n,d in novos.items():
        l,s=L[n];q=-(-len(d)//2048);lim=min(x for x in ini if x>l)-l
        assert q<=(lim if n in CRESCE else -(-s//2048)),(n,'cresceu',len(d),s)
        q0=-(-s//2048)
        for i in range(q):
            if q>q0 and i>=q0-1:f.seek((l+i)*2352+16);f.write((b'\0\0\x89\0' if i==q-1 else b'\0\0\x08\0')*2)   # setor livre é form 2: vira form 1 de dados
            f.seek((l+i)*2352+24);f.write(bytes(d[i*2048:i*2048+2048]).ljust(2048,b'\0'))
    f.close();open(saida[:-3]+'cue','w').write(open(R+'en/en.cue').read().replace('en.bin',os.path.basename(saida)))
if __name__=='__main__':
    ler=lambda n:bytearray(open(R+'fs/'+n,'rb').read())
    g=larguras();N={}
    exe=ler('SLPM_870.56');codigo_exe(exe);N['SLPM_870.56']=exe
    s=ler('SELECT.BIN');fonte16(s,g);N['SELECT.BIN']=s
    s2=ler('SELECT2.BIN');it={o:t.replace(' ','\x20').encode('latin1') for o,t in sel2.LETREIROS.items()};it.update({o:linhas(t) for o,t in sel2.DESCRICOES.items()})
    repoe(s2,0x800cb000,it);N['SELECT2.BIN']=s2
    for n in('BIN/DATSEL.BIN','BIN/DATSEL3.BIN'):
        x=ler(n);troca_folha(x,g);N[n]=x
    grava(R+'pt.bin',N)
