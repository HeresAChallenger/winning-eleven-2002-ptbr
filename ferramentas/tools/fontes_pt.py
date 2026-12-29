# troca as rotinas de letra do jogo por uma busca simples em tabela, com as letras acentuadas
import sys,struct,numpy as np
sys.path.insert(0,'/root/work/tools')
from letras_jogo import *
def hl(a):
    l=a&0xffff;l=l-0x10000 if l&0x8000 else l;return (a+0x8000)>>16&0xffff,l
def tab_func(asm,f,tam,buscas,cod2,tipo):
    """buscas: tabela 1 byte (0x20-0xff) (u,v,w); cod2: {lead:(ini,[(u,v,w)...])}"""
    T1=b''.join(bytes(x) for x in buscas)
    for passo in(0,1):
        base=f+(tam if passo==0 else L);pos={};q=base
        pos[0]=q;q+=len(T1)
        for k,(i,t) in cod2.items():pos[k]=q;q+=3*len(t)
        s=''
        if tipo=='f7':s+=' addiu $t2,$zero,2\n sb $t2,0($a0)\n'
        s+=' lbu $t0,0($a1)\n move $v0,$zero\n'
        for k in cod2:s+=f' addiu $t1,$zero,{k}\n beq $t0,$t1,d{k:x}\n nop\n'
        if tipo=='f7':s+=' addiu $t1,$t0,-0xde\n sltiu $t1,$t1,2\n beqz $t1,n1\n nop\n addiu $t2,$zero,0x1f\n sb $t2,0($a0)\n n1:\n'
        h,l=hl(pos[0]-0x20*3);s+=f' lui $t2,{h}\n addiu $t2,$t2,{l}\n'
        s+=' com:\n sll $t1,$t0,1\n addu $t0,$t0,$t1\n addu $t2,$t2,$t0\n lbu $t0,0($t2)\n lbu $t1,1($t2)\n sb $t0,1($a0)\n lbu $t0,2($t2)\n sb $t1,2($a0)\n jr $ra\n sb $t0,3($a0)\n'
        for k,(i,t) in cod2.items():
            h,l=hl(pos[k]-i*3);s+=f' d{k:x}:\n lbu $t0,1($a1)\n lui $t2,{h}\n addiu $t2,$t2,{l}\n b com\n addiu $v0,$zero,1\n'
        c=asm(s,f);L=len(c)
    d=c+T1+b''.join(b''.join(bytes(x) for x in t) for _,t in cod2.values())
    assert len(d)<=tam,(len(d),tam);return d.ljust(tam,b'\0')
SUP={'Á':0x84,'Â':0x85,'Ã':0x86,'À':0x87,'Ç':0x88,'É':0x89,'Ê':0x8a,'Í':0x8b,'Ó':0x8c,'Ô':0x8d,'Õ':0x8e,'Ú':0x8f}
MAIB=dict(zip(SUP,'AAAACEEIOOOU'))
def sup7(b,c):
    b=b.copy();k={'Á':'á','É':'á','Í':'á','Ó':'á','Ú':'á','Â':'â','Ê':'â','Ô':'â','Ã':'ã','Õ':'ã','À':'à'}.get(c)
    if not k:
        b=np.vstack([b[1:],np.zeros((1,b.shape[1]),np.uint8)]);b[10,4:7]=(5,0xa,5);b[11,3:7]=(5,0xa,0xf,0);return b
    r=[i for i in range(12) if i not in(4,8)];b=np.vstack([np.zeros((2,b.shape[1]),np.uint8),b[r]])[:12]
    a=AC[k];h,w=a.shape;x=max(0,min((b.shape[1]-w)//2+1,b.shape[1]-w));w=min(w,b.shape[1]);b[0:3,x:x+w]=np.maximum(b[0:3,x:x+w],a[:,:w]);return b
NOVAS='åæèëïñöøüäð';MAI=dict(zip('ÉÓÁÖÜ',(0xec,0xee,0xf2,0xf9,0xfb)))
BN=dict(zip(NOVAS,'aaeeinoouab'))
def eszett(b):
    """ß no lugar do ð, com a altura da letra b"""
    if b.shape[0]==12 and b.dtype!=bool:return np.vstack([np.zeros((3,8),np.uint8),np.array([[int(v,16) for v in l] for l in '05555500 55dffc50 59f55f95 59f5dc50 59f5fc50 59f55f95 59f55f95 59f9fd50 55555550'.split()],np.uint8)])
    k=np.flatnonzero((b>=(6 if b.dtype!=bool else 1)).any(1));a,n=int(k[0]),int(k[-1]-k[0]+1)
    m=['.##..','#..#.','#..#.','#.#..','#..#.','#...#','#...#','#.##.'];r=[m[round(i*7/(n-1))] for i in range(n)]
    z=np.zeros((b.shape[0],5 if b.dtype==bool else 6),b.dtype)
    for i,l in enumerate(r):
        for j,q in enumerate(l):
            if q=='#':z[a+i,j]=1 if b.dtype==bool else 7
    return np.pad(z,((0,0),(1,1))) if b.dtype==bool else z   # as letras do placar trazem a margem do contorno
def nova(b,c,topo=3):
    """acento novo sobre a letra minúscula b (12 linhas na 7 e na edição, 16 na 1)"""
    b=b.copy();h,w=b.shape
    if c=='ð':return eszett(b)
    if c=='ø':
        k=np.flatnonzero((b>=(6 if h==16 else 1)).any(1));a,z=k[0],k[-1]
        for y in range(a,z+1):
            x=int(round((w-2)*(z-y)/(z-a)));b[y,min(x,w-1)]=max(7 if h==16 else 0xf,b[y,min(x,w-1)])
        return b
    if h==16:M={'¨':H('.7.7. .8.8. .3.3.'),'°':H('.77.. 7..7. .77..'),'~':H('.77.7 .7877 ..3.3'),'`':H('.67.. ..76. ...33')}
    else:M={'¨':H('.ff.ff. .ff.ff. .55.55.'),'°':H('..fff.. .f5.f5. ..fff..'),'~':AC['ã'],'`':AC['à']}
    a=M['¨' if c in'ëïöüä' else '°' if c=='å' else '~' if c=='ñ' else '`']
    if c=='ï':b[:5]=0
    ink=np.flatnonzero(b.any(0));x=max(0,min((ink[0]+ink[-1]+1-a.shape[1])//2+(h==12),w-a.shape[1]));k=min(a.shape[1],w)
    lin=np.flatnonzero(b[4:].any(1))[0]+4 if h==16 else 4
    y=int(h==16);b[y:y+3,x:x+k]=np.maximum(b[y:y+3,x:x+k],a[:,:k]);return b
def juntaae(a,e):
    z=a.shape[1]*6//10;j=e.shape[1]*3//10;return np.hstack([a[:,:z],e[:,j:]])
def fonte7(asm,exe,at,arq):
    """partida: folha 640,0 de DAT2D"""
    m=maquina();g=glifos();P=(640,0);A=arq('BIN/DAT2D.BIN')
    t=[]
    for c in range(0x20,0x100):
        r=chama(m,0x80032848,bytes([c]),True) if c<0x80 or 0xa1<=c<0xe0 else (0,0,0,0,0);t.append(r[1:4])
    A.limpa(P,0,120,252,12);A.limpa(P,0,132,232,12)
    x,y=0,120
    for c in MIN+ACE:
        b=g[c];w=b.shape[1]
        if y==120 and x+w>250:x,y=0,132
        A.poe(P,x,y,b);t[ord(c)-0x20]=(x,y,w);x+=w
    for c,k in SUP.items():
        u,v,w=t[ord(MAIB[c])-0x20];b=sup7(A.le(P,u,v,w,12),c)
        A.poe(P,x,y,b);t[k-0x20]=(x,y,w);x+=w
    print('f7 até',x,y);assert x<=232
    x,y=0,208;A.limpa(P,0,208,250,12)
    def novo(cod,b):
        nonlocal x
        A.poe(P,x,y,b);t[cod-0x20]=(x,y,b.shape[1]);x+=b.shape[1]
    for c in NOVAS:novo(ord(c),juntaae(g['a'],g['e']) if c=='æ' else nova(g[BN[c]],c))
    for c,k in MAI.items():
        if c in SUP:t[k-0x20]=t[SUP[c]-0x20];continue
        u,v,w=t[ord('O' if c=='Ö' else 'U')-0x20];b=A.le(P,u,v,w,12);r=[i for i in range(12) if i not in(4,8)]
        b=np.vstack([np.zeros((2,w),np.uint8),b[r]])[:12];b[0:2,2:4]=0xf;b[0:2,6:8]=0xf;novo(k,b)
    assert x<=250
    s2=[(0,0,0)]*(0xa3-0x7e)
    for k in(0x7e,0x9b,0xa2,0xa0):s2[k-0x7e]=chama(m,0x80032848,bytes([0x81,k]),True)[1:4]
    d=tab_func(asm,0x80032848,0x80032c64-0x80032848,t,{0x81:(0x7e,s2)},'f7')
    exe[at(0x80032848):at(0x80032c64)]=d
def fonte1(asm,sel,at,arq):
    """nomes nas listas e controles: folha 640,256 de DATSEL"""
    m=maquina();P=(640,256);A=arq('BIN/DATSEL.BIN')
    t=[chama(m,0x8008ef60,bytes([c]),True)[1:4] if 0x20<=c<0x80 or 0xa1<=c<0xe0 else (0,0,0) for c in range(0x20,0x100)]
    AP={'´':H('....76. ...763. ...33..'.replace('.','.')),'^':H('..77... .7667.. .33.33.'),'~':H('.77.7.. .7877.. ..3.33.'),'`':H('..67... ...76.. ...33..')}
    qual=dict(zip(ACE,'´^~`´^´´^~´,'))
    x=0;A.limpa(P,0,128,14*9,16)
    for c in ACE:
        u,v,w=t[ord(BASEL[c])-0x20];b=np.zeros((16,9),np.uint8);b[:,:w]=A.le(P,u,v,w,16);w=max(w,8)
        if c=='ç':b[14,3:6]=(7,6,3);b[15,3:6]=(6,7,3)
        else:
            a=AP[qual[c]];
            if c=='í':b[:4]=0
            # acento centrado na tinta da letra e um ponto mais perto dela
            k=np.flatnonzero((b[5:12]>=6).any(0));ka=np.flatnonzero((a>=6).any(0));d=int(round((k[0]+k[-1]-ka[0]-ka[-1])/2+.01))+(c in'áéíóú' and c!='í');q0=max(0,-d);d=max(d,0);n=min(7-q0,9-d)
            b[1:4,d:d+n]=np.maximum(b[1:4,d:d+n],a[:,q0:q0+n])
        A.poe(P,x,128,b);t[ord(c)-0x20]=(x,128,w);x+=9
    A.limpa(P,x,128,12*9+20,16)
    for c,k in SUP.items():
        u,v,w=t[ord(MAIB[c])-0x20];b=np.zeros((16,9),np.uint8);b[:,:w]=A.le(P,u,v,w,16)
        q={'Á':'´','É':'´','Í':'´','Ó':'´','Ú':'´','Â':'^','Ê':'^','Ô':'^','Ã':'~','Õ':'~','À':'`'}.get(c)
        if q:
            r=[i for i in range(16) if i not in(4,8,11)];b=np.vstack([np.zeros((3,9),np.uint8),b[r]])[:16];b[0:3,0:7]=np.maximum(b[0:3,0:7],AP[q])
        else:b[14,3:6]=(7,6,3);b[15,3:6]=(6,7,3)
        A.poe(P,x,128,b);t[k-0x20]=(x,128,max(w,8));x+=9
    x,y=0,112;A.limpa(P,0,112,130,16)
    def novo(cod,b):
        nonlocal x
        A.poe(P,x,y,b);t[cod-0x20]=(x,y,b.shape[1]);x+=b.shape[1]
    q=lambda l:A.le(P,*t[ord(l)-0x20],16)
    for c in NOVAS:novo(ord(c),juntaae(q('a'),q('e')) if c=='æ' else nova(q(BN[c]),c))
    for c,k in MAI.items():
        if c in SUP:t[k-0x20]=t[SUP[c]-0x20];continue
        b=q('O' if c=='Ö' else 'U');r=[i for i in range(16) if i not in(4,8,11)]
        b=np.vstack([np.zeros((3,8),np.uint8),b[r]])[:16];b[0:2,1]=7;b[0:2,4]=7;novo(k,b)
    # largura de cada letra pelo desenho, em vez de 8 fixos (algarismos ficam iguais para as colunas)
    for c in range(0x21,0x100):
        u,v,w=t[c-0x20]
        if not w or 0x30<=c<0x3a or 0x80<=c<0x84 or 0xa1<=c<0xe0:continue
        k=np.flatnonzero(A.le(P,u,v,w,16).any(0))
        if len(k):t[c-0x20]=(u+int(k[0]),v,int(k[-1]-k[0])+2)
    # a coluna de espaço depois da letra não pode ter tinta da vizinha: quem tiver ganha casa própria
    livres=[[x,130,112],[(len(ACE)+len(SUP))*9,254,128]];feito={}
    for c in range(0x21,0x100):
        u,v,w=t[c-0x20]
        if not w or 0x30<=c<0x3a or 0x80<=c<0x84 or 0xa1<=c<0xe0:continue
        if u+w<=256 and not A.le(P,u+w-1,v,1,16).any():continue
        if (u,v,w) not in feito:
            f=next((f for f in livres if f[1]-f[0]>=w),None);print('casa nova',hex(c),chr(c),(u,v,w),livres);assert f
            b=np.zeros((16,w),np.uint8);b[:,:w-1]=A.le(P,u,v,w-1,16);A.poe(P,f[0],f[2],b);feito[u,v,w]=(f[0],f[2],w);f[0]+=w
        t[c-0x20]=feito[u,v,w]
    t[0]=(*t[0][:2],5)
    c2={}
    for k,i,n in((0x82,0x9f,83),(0x83,0x40,87)):c2[k]=(i,[chama(m,0x8008ef60,bytes([k,i+j]),True)[1:4] for j in range(n)])
    import json;json.dump({c:t[c-0x20][2] for c in range(0x20,0x100)},open('/root/work/larg_f1.json','w'))
    d=tab_func(asm,0x8008ef60,0x8008f480-0x8008ef60,t,c2,'f1');sel[at(0x8008ef60):at(0x8008f480)]=d
def fonte_ed(asm,sc,at,arq):
    """edição: folha 704,256"""
    m=maq_ed();P=(704,256);t=[];g=glifos()
    for c in range(0x20,0x100):t.append(mede_ed(m,c) if c<0x80 or 0xa1<=c<0xe0 else (0,0,0))
    x=64
    for c in ACE:
        for n in('EDT_2D','EDTR_2D','DATSEL','DATSEL3'):
            A=arq('BIN/%s.BIN'%n)
            if x==64:A.limpa(P,64,242,180,12)
            A.poe(P,x,242,g[c])
        t[ord(c)-0x20]=(x,242,g[c].shape[1]);x+=g[c].shape[1]
    # ideogramas que a letra da edição não usa mais: apagar abre espaço no arquivo
    KJ={mede_ed(m,hi<<8|lo) for hi in list(range(0x88,0xa0))+list(range(0xe0,0xeb)) for lo in range(0x40,0xfd)}
    for n in('EDT_2D','EDTR_2D','DATSEL','DATSEL3'):
        for u,v,w in KJ:
            if w:arq('BIN/%s.BIN'%n).limpa(P,u,v,w,12)
    x=0
    def novo(cod,b):
        nonlocal x
        for n in('EDT_2D','EDTR_2D','DATSEL','DATSEL3'):arq('BIN/%s.BIN'%n).poe(P,x,106,b)
        t[cod-0x20]=(x,106,b.shape[1]);x+=b.shape[1]
    A=arq('BIN/EDT_2D.BIN')
    for c in NOVAS:novo(ord(c),juntaae(g['a'],g['e']) if c=='æ' else nova(g[BN[c]],c))
    for c,k in MAI.items():
        u,v,w=t[ord(dict(zip('ÉÓÁÖÜ','EOAOU'))[c])-0x20];b=A.le(P,u,v,w,12)
        if c in 'ÖÜ':
            r=[i for i in range(12) if i not in(4,8)];b=np.vstack([np.zeros((2,w),np.uint8),b[r]])[:12];b[0:2,2:4]=0xf;b[0:2,6:8]=0xf
        else:b=sup7(b,c)
        novo(k,b)
    dup=[(k,mede_ed(m,k)) for k in(0x819b,0x817e,0x81a2,0x81a0,0x81a8,0x81aa,0x81ab,0x81a9)]
    f=0x8010bb04;tam=0x8010c0d8-f
    for passo in(0,1):
        T=f+(tam if passo==0 else L);T2=T+672;h,l=hl(T-0x60);h2,l2=hl(T2)
        c=asm(f'''
         lui $t1,0x1f80
         andi $t0,$a0,0xffff
         sltiu $v0,$t0,0x100
         bnez $v0,um
         nop
         lui $t2,{h2}
         addiu $t2,$t2,{l2}
         addiu $t3,$zero,8
        volta:
         lhu $t4,0($t2)
         nop
         beq $t4,$t0,achou
         addiu $t3,$t3,-1
         bnez $t3,volta
         addiu $t2,$t2,6
         b fim
         sh $zero,0xc0($t1)
        achou:
         b fim2
         addiu $t2,$t2,2
        um:
         addiu $t4,$zero,7
         sltiu $v0,$t0,0x21
         bnez $v0,fim
         sh $t4,0xc0($t1)
         lui $t2,{h}
         addiu $t2,$t2,{l}
         sll $t3,$t0,1
         addu $t3,$t3,$t0
         addu $t2,$t2,$t3
        fim2:
         lbu $t3,0($t2)
         lbu $t4,1($t2)
         sb $t3,0xc6($t1)
         sb $t4,0xc7($t1)
         lbu $t3,2($t2)
         nop
         sh $t3,0xc0($t1)
        fim:
         andi $v1,$a3,0xff
         addiu $v0,$zero,1
         beq $v1,$v0,sai
         lhu $v0,0xc0($t1)
         addiu $v1,$zero,0x1b
         sh $v1,0xc4($t1)
         addiu $v1,$zero,0x1f1
         sh $v1,0xca($t1)
         addiu $v1,$zero,0xc
         sw $zero,0xb8($t1)
         sh $zero,0xc8($t1)
         sh $a1,0xbc($t1)
         sh $a2,0xbe($t1)
         sh $v1,0xc2($t1)
        sai:
         jr $ra
         nop
        ''',f);L=len(c)
    d=c+b''.join(bytes(x) for x in t)+b''.join(struct.pack('<H',k)+bytes(q)+b'\0' for k,q in dup)
    assert len(d)<=tam,(len(d),tam);sc[at(f):at(f)+tam]=d.ljust(tam,b'\0')
    for v in(0x8010acb0,0x8010ad2c,0x8010ae94,0x8010c888):
        a=at(v);assert sc[a]==0xe0 and sc[a+3]==0x2c,hex(v);sc[a:a+2]=b'\0\x01'

def contorno(m):
    """miolo 8 com contorno 15 em volta, como nas letras do placar"""
    p=np.pad(m,1);d=np.zeros_like(p)
    for y in(-1,0,1):
        for x in(-1,0,1):d|=np.roll(np.roll(p,y,0),x,1)
    d=d[1:-1,1:-1];return np.where(m,8,np.where(d,15,0)).astype(np.uint8)
RISCO={'´':[(1,2),(2,1)],'`':[(1,1),(2,2)],'^':[(1,1),(1,2),(2,0),(2,3)],'~':[(1,1),(1,3),(2,0),(2,2)],'¨':[(2,0),(2,3)],'°':[(0,1),(0,2),(1,0),(1,3),(2,1),(2,2)]}
# mesmos sinais para letra de largura ímpar, para o centro cair no mesmo ponto
IMPAR={'^':[(1,1),(2,0),(2,2)],'~':[(1,1),(1,2),(1,4),(2,0),(2,3)],'¨':[(2,0),(2,2)],'°':[(0,1),(1,0),(1,2),(2,1)]}
QUAL=dict(zip('áâãàéêíóôõúåèëïñöüäÉÓÁÖÜ','´^~`´^´´^~´°`¨¨~¨¨¨´´´¨¨'))
import unicodedata
def fonteplaca(asm,sel,at,arq,vagos):
    """nome do jogador no placar da partida: letras de largura própria, folha 896,256"""
    P=(896,256);F=[arq('BIN/DATSEL.BIN'),arq('BIN/DATSEL3.BIN')];A=F[0];tb=at(0x800bc8e0)
    lin=lambda c:0 if c<0x3a else 12 if c<0x52 else 24 if c<0x6d else 36
    def le(c):
        c=ord(c);u,w=sel[tb+2*(c-32)],sel[tb+2*(c-32)+1];return A.le(P,u,lin(c),w,12)
    G={chr(c):le(chr(c)) for c in range(0x21,0x7b)}
    def corta(b):
        k=np.flatnonzero(b.any(0));return b[:,k[0]:k[-1]+1]
    for F_ in F:F_.limpa(P,0,48,256,12)
    x=0;T=bytearray(64)
    for c in ACE+NOVAS+''.join(MAI):
        if c=='æ':
            m=corta(G['a'])==8;e=corta(G['e'])==8;m=np.hstack([m[:,:-1],e[:,2:]])
        else:
            b={'ø':'o','ð':'b'}.get(c) or unicodedata.normalize('NFD',c)[0];m=corta(G[b])==8
            if c=='ð':m=eszett(m)
            elif c=='ç':m[11,m.shape[1]//2]=1
            elif c=='ø':
                r=np.flatnonzero(m.any(1));w=m.shape[1]
                for y in range(r[0],r[-1]+1):m[y,1+round((w-3)*(r[-1]-y)/(r[-1]-r[0]))]=1
            else:
                if b.isupper():
                    r=[i for i in range(12) if i not in(3,8)];m=np.vstack([np.zeros((2,m.shape[1]),bool),m[r]])[:12]
                    m[2:3]=0
                    m=np.vstack([m[1:],np.zeros((1,m.shape[1]),bool)]) if 0 else m
                if c in'íï':
                    m[:3]=0;m=np.pad(m,((0,0),(1,1)))
                k=QUAL[c];R=IMPAR.get(k,RISCO[k]) if m.shape[1]%2 else RISCO[k];lw=max(q for _,q in R)+1;o=(m.shape[1]-lw+(k=='´'))//2
                for y,q in R:m[max(y-(1 if b.isupper() else 0),0),o+q]=1
        b=contorno(m);w=b.shape[1];assert x+w<=256
        for F_ in F:F_.poe(P,x,48,b)
        k=MAI.get(c,ord(c))-0xe0;T[2*k:2*k+2]=bytes((x,w));x+=w
    K=[]   # recorte de cada letra: a tabela original segue valendo para as outras telas
    for c in range(0x21,0x7b):
        b=G[chr(c)];k=np.flatnonzero(b.any(0));K.append((int(k[0])<<4|int(k[-1]-k[0]+1)) if len(k) else 8)
    D=0x80088794;FIM=0x80088ad4
    import json;json.dump({**{c:K[c-0x21]&15 for c in range(0x21,0x7b)},**{0xe0+k:T[2*k+1] for k in range(32)}},open('/root/work/larg_placa.json','w'))
    f=lambda mede:asm(f"""
     move $t8,$ra
     jal 0x801f6000
     nop
     move $ra,$t8
     move $t0,$a0
     nao:
     lbu $t1,0($t0)
     addiu $t0,$t0,1
     beqz $t1,novo
     addiu $t2,$t1,-0x80
     sltiu $t2,$t2,0x20
     beqz $t2,nao
     nop
     addiu $sp,$sp,-0x50
     j 0x80086e14
     sw $s7,0x44($sp)
     novo:
     addiu $sp,$sp,-0x48
     sw $ra,0x44($sp)
     sw $s0,0x20($sp)
     sw $s1,0x24($sp)
     sw $s2,0x28($sp)
     sw $s3,0x2c($sp)
     sw $s4,0x30($sp)
     sw $s5,0x34($sp)
     move $s0,$a0
     sh $a1,0x18($sp)
     sh $a2,0x1a($sp)
     addiu $t0,$zero,24
     sh $t0,0x1c($sp)
     addiu $t0,$zero,12
     sh $t0,0x1e($sp)
     lui $a0,0x8014
     ori $a0,$a0,0x1000
     jal 0x80038bec
     addiu $a1,$zero,0xb00
     lbu $t0,0($s0)
     move $s1,$s0
     beqz $t0,limpo
     addiu $s3,$zero,1
     move $s5,$zero
     soma:
     jal {mede}
     lbu $a0,0($s1)
     addiu $s1,$s1,1
     lbu $t0,0($s1)
     addu $s3,$s3,$v0
     bnez $t0,soma
     addiu $s5,$s5,1
     move $s4,$zero
     slti $t0,$s3,97
     bnez $t0,cabe
     nop
     addiu $s4,$zero,1
     subu $s3,$s3,$s5
     cabe:
     addiu $t0,$zero,96
     subu $s2,$t0,$s3
     bgez $s2,meio
     sra $s2,$s2,1
     move $s2,$zero
     meio:
     letra:
     jal {mede}
     lbu $a0,0($s0)
     addiu $t0,$zero,0x20
     lbu $t1,0($s0)
     subu $s3,$v0,$s4
     beq $t0,$t1,prox
     lbu $t0,0x11($sp)
     lbu $t1,0x12($sp)
     srl $t2,$t0,2
     addiu $t2,$t2,896
     sh $t2,8($sp)
     addiu $t1,$t1,256
     sh $t1,10($sp)
     addiu $t1,$zero,4
     sh $t1,12($sp)
     addiu $t1,$zero,12
     sh $t1,14($sp)
     lw $a0,8($sp)
     lw $a1,12($sp)
     sw $a0,0x38($sp)
     sw $a1,0x3c($sp)
     addiu $a0,$sp,0x38
     jal 0x800392c4
     lui $a1,0x8014
     jal 0x80038fb8
     move $a0,$zero
     lbu $t0,0x11($sp)
     lbu $t9,0x13($sp)
     andi $t0,$t0,3
     move $t1,$zero
     lui $t8,0x8014
     lui $v1,0x8014
     lin:
     move $t2,$zero
     col:
     addu $t3,$t0,$t2
     srl $t4,$t3,1
     addu $t4,$t4,$t8
     lbu $t5,0($t4)
     andi $t3,$t3,1
     beqz $t3,par
     addu $t6,$s2,$t2
     srl $t5,$t5,4
     par:
     andi $t5,$t5,15
     beqz $t5,pula
     slti $t7,$t6,96
     beqz $t7,pula
     sll $t7,$t1,7
     addu $t6,$t6,$t7
     addu $t6,$t6,$v1
     lbu $t7,0x1400($t6)
     addiu $t3,$zero,8
     beq $t7,$t3,pula
     nop
     sb $t5,0x1400($t6)
     pula:
     addiu $t2,$t2,1
     bne $t2,$t9,col
     nop
     addiu $t1,$t1,1
     addiu $t3,$zero,12
     bne $t1,$t3,lin
     addiu $t8,$t8,8
     prox:
     addu $s2,$s2,$s3
     addiu $s0,$s0,1
     lbu $t0,0($s0)
     nop
     bnez $t0,letra
     nop
     limpo:
     lui $a1,0x8014
     ori $a1,$a1,0x1000
     addiu $t0,$a1,0x400
     move $t1,$a1
     addiu $t2,$zero,12
     junta:
     addiu $t3,$zero,48
     dois:
     lbu $t4,0($t0)
     lbu $t5,1($t0)
     addiu $t0,$t0,2
     sll $t5,$t5,4
     or $t4,$t4,$t5
     sb $t4,0($t1)
     addiu $t3,$t3,-1
     bnez $t3,dois
     addiu $t1,$t1,1
     addiu $t2,$t2,-1
     bnez $t2,junta
     addiu $t0,$t0,32
     jal 0x80039264
     addiu $a0,$sp,0x18
     jal 0x80038fb8
     move $a0,$zero
     lw $ra,0x44($sp)
     lw $s0,0x20($sp)
     lw $s1,0x24($sp)
     lw $s2,0x28($sp)
     lw $s3,0x2c($sp)
     lw $s4,0x30($sp)
     lw $s5,0x34($sp)
     jr $ra
     addiu $sp,$sp,0x48
    larg:
     move $t8,$ra
     jal 0x801f6000
     nop
     move $ra,$t8
     move $t0,$a0
     simples:
     lbu $t1,0($t0)
     addiu $t0,$t0,1
     beqz $t1,larg2
     addiu $t2,$t1,-0x80
     sltiu $t2,$t2,0x20
     beqz $t2,simples
     nop
     addiu $sp,$sp,-0x30
     j 0x80086d30
     sw $s0,0x18($sp)
     larg2:
     addiu $sp,$sp,-0x50
     sw $ra,0x44($sp)
     sw $s0,0x20($sp)
     sw $s1,0x24($sp)
     sw $s2,0x28($sp)
     move $s0,$a0
     andi $s1,$a1,0xff
     move $s2,$zero
     outra:
     lbu $a0,0($s0)
     addiu $s0,$s0,1
     beqz $a0,fimlarg
     nop
     beqz $s1,fimlarg
     nop
     jal {mede}
     addiu $s1,$s1,-1
     b outra
     addu $s2,$s2,$v0
     fimlarg:
     move $v0,$s2
     lw $ra,0x44($sp)
     lw $s0,0x20($sp)
     lw $s1,0x24($sp)
     lw $s2,0x28($sp)
     jr $ra
     addiu $sp,$sp,0x50
    """,D)
    g=lambda tab,a:asm(f"""
     nop
     sltiu $t0,$a0,0xe0
     bnez $t0,velho
     sll $t0,$a0,1
     lui $t1,{hl(tab-0x1c0)[0]}
     addu $t0,$t0,$t1
     lbu $t1,{hl(tab-0x1c0)[1]}($t0)
     lbu $t2,{hl(tab-0x1c0)[1]+1}($t0)
     addiu $t3,$zero,48
     sb $t1,0x11($sp)
     sb $t3,0x12($sp)
     sb $t2,0x13($sp)
     jr $ra
     addiu $v0,$t2,-1
     velho:
     sw $ra,0x40($sp)
     sw $a0,0x3c($sp)
     addiu $t1,$zero,0x20
     beq $a0,$t1,vazio
     addiu $a1,$sp,0x10
     jal 0x800869cc
     nop
     lw $t0,0x3c($sp)
     lbu $v0,0x13($sp)
     addiu $t1,$t0,-0x21
     sltiu $t1,$t1,0x5a
     beqz $t1,inteira
     lui $t1,{hl(tab+64-0x21)[0]}
     addu $t1,$t1,$t0
     lbu $t2,{hl(tab+64-0x21)[1]}($t1)
     lbu $t0,0x11($sp)
     srl $t1,$t2,4
     addu $t0,$t0,$t1
     sb $t0,0x11($sp)
     andi $v0,$t2,15
     sb $v0,0x13($sp)
     inteira:
     lw $ra,0x40($sp)
     beqz $v0,vazio
     nop
     jr $ra
     addiu $v0,$v0,-1
     vazio:
     lw $ra,0x40($sp)
     addiu $v0,$zero,4
     jr $ra
     nop
    """,a)
    m=len(g(D,D));V=[v for v in vagos if v[1]>=m+154];assert V,(m+154,vagos)
    M=min(V,key=lambda v:v[1])[0];sel[at(M):at(M)+m+154]=g(M+m,M)+T+bytes(K)
    import re
    c=f(M);L=corpo_larg(c)
    print('placa',len(c),'de',FIM-D,'mede',m+154);assert len(c)<=FIM-D
    sel[at(D):at(D)+len(c)]=c
    sel[at(0x80086e0c):at(0x80086e14)]=asm(f'j {D}\n nop',0x80086e0c)
    sel[at(0x80086d28):at(0x80086d30)]=asm(f'j {D+L}\n nop',0x80086d28)
def corpo_larg(c):
    """onde começa a rotina de largura (depois da que desenha)"""
    k=struct.pack('<I',0x27bd0048);i=c.index(k);assert c.count(k)==1;return i+4
def editor(asm,s8,at):
    """Editar nomes: a lista usa a rotina nova e o campo de edição recebe o nome por extenso, sem acento e com até 10 letras"""
    ini,fim=0x800cec34,0x800cf0dc
    dob=''.join({'æ':'a','ø':'o','ð':'s'}.get(chr(c),unicodedata.normalize('NFD',chr(c))[0]) for c in range(0xe0,0x100))
    dob=bytearray(ord(x) if ord(x)<128 else 0x2d for x in dob)
    for c,k in MAI.items():dob[k-0xe0]=ord(unicodedata.normalize('NFD',c)[0])
    q=lambda F:asm(f"""
     andi $a1,$a1,0xff
     andi $a2,$a2,0xff
     sll $a2,$a2,6
     addiu $a2,$a2,0x200
     addiu $t0,$zero,21
     coluna:
     sltu $t1,$a1,$t0
     bnez $t1,pronto
     nop
     addiu $a1,$a1,-21
     b coluna
     addiu $a2,$a2,24
     pronto:
     sll $t1,$a1,3
     sll $t2,$a1,2
     move $a1,$a2
     j 0x80086e0c
     addu $a2,$t1,$t2
     abre:
     lui $t0,0x800e
     ori $t0,$t0,0x84b8
     lui $t5,{hl(F+32)[0]}
     addiu $t5,$t5,{hl(F+32)[1]}
     addiu $t6,$zero,3
     campo:
     move $t1,$t0
     move $t2,$t5
     addiu $t3,$zero,10
     guarda:
     lbu $t4,0($t1)
     addiu $t1,$t1,1
     sb $t4,0($t2)
     addiu $t3,$t3,-1
     bnez $t3,guarda
     addiu $t2,$t2,1
     move $t8,$ra
     jal 0x801f6000
     move $a0,$t5
     move $ra,$t8
     move $t1,$a0
     move $t7,$t0
     addiu $t8,$zero,12
     letra:
     lbu $t2,0($t1)
     addiu $t1,$t1,1
     beqz $t2,acaba
     addiu $t3,$t2,-0x80
     sltiu $t3,$t3,0x20
     beqz $t3,comum
     sltiu $t3,$t2,0xe0
     sb $t2,0($t7)
     lbu $t2,0($t1)
     addiu $t1,$t1,1
     addiu $t7,$t7,1
     b poe
     addiu $t8,$t8,-1
     comum:
     bnez $t3,poe
     lui $t3,{hl(F-0xe0)[0]}
     addu $t3,$t3,$t2
     lbu $t2,{hl(F-0xe0)[1]}($t3)
     poe:
     addiu $t8,$t8,-1
     sb $t2,0($t7)
     bgtz $t8,letra
     addiu $t7,$t7,1
     acaba:
     sb $zero,0($t7)
     addiu $t0,$t0,16
     addiu $t6,$t6,-1
     bnez $t6,campo
     addiu $t5,$t5,12
     move $s1,$zero
     jr $ra
     move $s0,$zero
     grava:
     lui $t0,0x800e
     ori $t0,$t0,0x84c8
     lui $t5,{hl(F+44)[0]}
     addiu $t5,$t5,{hl(F+44)[1]}
     addiu $t6,$zero,2
     compara:
     move $t1,$t0
     move $t2,$a1
     igual:
     lbu $t3,0($t1)
     lbu $t4,0($t2)
     addiu $t1,$t1,1
     bne $t3,$t4,difere
     addiu $t2,$t2,1
     bnez $t3,igual
     nop
     b copia
     move $a1,$t5
     difere:
     addiu $t0,$t0,16
     addiu $t6,$t6,-1
     bnez $t6,compara
     addiu $t5,$t5,12
     copia:
     move $t1,$a1
     move $t2,$zero
     conta:
     lbu $t3,0($t1)
     addiu $t1,$t1,1
     bnez $t3,conta
     addiu $t2,$t2,1
     slti $t2,$t2,12
     bnez $t2,cru
     lui $t5,{hl(F+68)[0]}
     addiu $t5,$t5,{hl(F+68)[1]}
     addiu $t3,$zero,2
     sb $t3,0($t5)
     move $t0,$a1
     move $t2,$zero
     move $t3,$zero
     addiu $t4,$zero,9
     move $t6,$t5
     junta:
     slti $t7,$t3,7
     beqz $t7,solta
     nop
     lbu $t1,0($t0)
     move $t7,$zero
     beqz $t1,soma
     nop
     addiu $t0,$t0,1
     ori $t7,$t1,0x20
     addiu $t7,$t7,-0x60
     addiu $t8,$t7,-1
     sltiu $t8,$t8,26
     bnez $t8,soma
     nop
     addiu $t7,$zero,27
     addiu $t8,$zero,0x20
     beq $t1,$t8,soma
     nop
     addiu $t7,$zero,28
     addiu $t8,$zero,0x2e
     beq $t1,$t8,soma
     nop
     addiu $t7,$zero,29
     addiu $t8,$zero,0x2d
     beq $t1,$t8,soma
     nop
     addiu $t7,$zero,30
     addiu $t8,$zero,0x27
     bne $t1,$t8,cru
     nop
     soma:
     sll $t2,$t2,5
     or $t2,$t2,$t7
     b junta
     addiu $t3,$t3,5
     solta:
     addiu $t3,$t3,-7
     srlv $t7,$t2,$t3
     ori $t7,$t7,0x80
     addiu $t6,$t6,1
     sb $t7,0($t6)
     addiu $t4,$t4,-1
     bnez $t4,junta
     nop
     move $a1,$t5
     cru:
     j 0x800cf2a0
     nop
    """,ini)
    n=len(q(ini));c=q(ini+n)+bytes(dob)+bytes(48);print('editor',len(c),'de',fim-ini);assert len(c)<=fim-ini
    s8[at(ini):at(fim)]=c.ljust(fim-ini,b'\0')
    W=[struct.unpack_from('<I',c,i)[0] for i in range(0,n,4)]
    abre=ini+4*(W.index(0x01000000|0,0) if 0 else next(i for i,w in enumerate(W) if w==0x3c08800e))
    grava=ini+4*[i for i,w in enumerate(W) if w==0x3c08800e][1]
    def troca(pc,velho,novo):
        a=at(pc);assert s8[a:a+len(velho)]==velho,(hex(pc),bytes(s8[a:a+len(velho)]).hex());s8[a:a+len(novo)]=novo
    troca(0x800cf1c8,asm('jal 0x800cedac',0x800cf1c8)[:4],bytes(4))
    troca(0x800cf220,asm('jal 0x800cee5c',0x800cf220)[:4],asm(f'jal {ini}',0x800cf220)[:4])
    # 12 letras no campo: contagem ao abrir e limite ao digitar
    for pc,v,w in((0x800d7d70,10,12),(0x800d7064,10,12),(0x800d708c,11,13)):
        a=at(pc);assert struct.unpack_from('<H',s8,a)[0]==v;struct.pack_into('<H',s8,a,w)
    a=at(0x800d7cf4);print('abre',bytes(s8[a:a+8]).hex());s8[a:a+8]=asm(f'jal {abre}\n nop',0x800d7cf4)[:8]
    troca(0x800d8970,asm('jal 0x800cf2a0',0x800d8970)[:4],asm(f'jal {grava}',0x800d8970)[:4])
