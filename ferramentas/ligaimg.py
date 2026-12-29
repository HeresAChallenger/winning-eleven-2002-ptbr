# telas da liga, da copa e da Liga Mestre: letras das tabelas, títulos e rótulos (DAT_LC) e grupos de sprites
from tools.pinta import *
import struct
from folhas import Arq
import clubes
_so=sombra
def sombra(o):return np.array([0,0,0,3,3,5,5,8,8],np.uint8)[_so(o)]
A1=(832,0);A2=(896,0)
CARS='ABCDEFGHIJKLMNOPQRSTUVWXYZÁÂÉÍÓÚabcdefghijklmnopqrstuvwxyzáâãçéêíóôõú.-'
rot=lambda s,w,al='e',cap=11,h=16,base=13,r=.72:caixa(sombra(alfa(s,cap,base,h,w-1,r)),w,h,al)
PEDACOS=(' Juni',' Kiev',' Unit','adri','ver','ill','or','en','al','ar','st','ti')
def letras_tabela(A,d,b):
    """as 84 posições das antigas letras katakana viram as letras latinas; devolve {letra:código}"""
    A.limpa(A2,0,0,256,48);faixas=[(0,list(range(0xb1,0xcc))),(16,[0xa6]+list(range(0xcc,0xe8))),(32,list(range(0xa7,0xb1))+list(range(0xe8,0xfa)))]
    # pedaços de nomes de clubes são uma peça só: a tela só desenha 128 peças de texto
    M={};x=[0,0,0];ims=[]
    for c in list(CARS)+list(PEDACOS):
        m=sombra(alfa(c,10,13,16,99,.74));e=3 if c[0]==' ' else 0;w=m.shape[1]+1+e
        ims.append((w,c,caixa(np.pad(m,((0,0),(e,0))),w,16,'e')))
    for w,c,m in sorted(ims,key=lambda z:(-z[0],z[1])):
        k=max((i for i in range(3) if faixas[i][1] and x[i]+w<=256),key=lambda i:(256-x[i])/len(faixas[i][1]));v,l=faixas[k];q=l.pop(0)
        A.poe(A2,x[k],v,m);struct.pack_into('<H',d,0x800cd1d8+2*q-b,w);d[0x800cd326+q-b]=x[k];M[c]=q;x[k]+=w
    print('letras da tabela até',x);return M
def cod(t,M):
    if t in clubes.MED.values():
        o=b'';i=0
        while i<len(t):
            p=next((p for p in PEDACOS if t.startswith(p,i)),t[i]);o+=bytes([M.get(p,ord(p[0]))]);i+=len(p)
        return o
    return bytes(M.get(c,ord(c)) for c in t)
class Livre:
    """distribui imagens pelas faixas livres (u0,u1,v,h)"""
    def __init__(s,A,P,f):
        s.A,s.P,s.f=A,P,[list(x) for x in f]
        for a,b,v,h in f:A.limpa(P,a,v,b-a,h)
    def poe(s,m):
        h,w=m.shape;c=[f for f in s.f if f[1]-f[0]>=w and f[3]>=h];assert c,('sem lugar',w,h,s.f)
        f=min(c,key=lambda f:f[1]-f[0]);s.A.poe(s.P,f[0],f[2],m);r=(f[0],f[2]);f[0]+=w;return r
def titulo(s,maxw=112):return lut(alfa(s,14,16,20,maxw,.57,ITAL,1.35),(0,0,5,3,1,1))
def titulos(A,d,b,T,TD):
    L=Livre(A,A2,[(0,128,128,24),(0,128,152,20),(0,40,176,20)]+[(128,256,128+20*i,20) for i in range(6)])
    P={}
    pede={}
    for a,t in T.items():pede.setdefault(t if t!='Tabela e jogos' else 'Tabela',0)
    pede.pop('Classificação geral',0)
    ims={t:titulo(t) for t in list(pede)+['geral','D1','D2']}
    for t,m in sorted(ims.items(),key=lambda z:-z[1].shape[1]):P[t]=(L.poe(m),m.shape[1])
    def grava(a,ps):
        x=-57-sum(P[p][1] for p in ps)//2-3*(len(ps)-1);x=max(x,-136);n=0
        while d[a-b+10*n+8]!=255:n+=1
        esp=n+1;pecas=[]
        for p in ps:
            (u,v),w=P[p];pecas.append((w,20,u,v,x,-214));x+=w+6
        assert len(pecas)<=esp,(hex(a),esp,ps)
        c=d[a-b+9]
        for i,e in enumerate(pecas):struct.pack_into('<BBBBhhBB',d,a-b+10*i,*e,255 if i==len(pecas)-1 else 0,c)
    return grava,L
def titulos_aplica(A,d,b,T,TD):
    grava,L=titulos(A,d,b,T,TD)
    for a,t in T.items():
        if t=='Tabela e jogos':grava(a,['Tabela'])
        elif t=='Classificação geral':
            # só há lugar para uma peça neste grupo
            grava(a,['Classificação'])
        else:grava(a,[t])
    for a,t in TD.items():grava(a,['D1' if a<0x800df198 else 'D2',t])
    print('títulos: sobra',[(f[1]-f[0]) for f in L.f])
def rotulos(A):
    p1=lambda u,v,w,s,al='e',**k:A.poe(A1,u,v,rot(s,w,al,**k));p2=lambda u,v,w,s,al='e',**k:A.poe(A2,u,v,rot(s,w,al,**k))
    for v,s in((0,'OK'),(16,'Ajuda'),(32,'Cancelar')):p1(16,v,48,s)
    p1(80,0,16,'V','c');p1(96,0,16,'E','c');p1(112,0,16,'D','c');p1(96,16,16,'GP','c');p1(112,16,16,'GC','c');p1(80,32,16,'Dia','c');p1(104,32,16,'Pts','c')
    p1(48,48,24,'Les.','c');p1(80,48,40,'Turno','c')
    p1(0,64,32,'Gols','c');p1(32,64,40,'Chutes','c');p1(72,64,40,'Assist.','c')
    # palavras em inglês e ordinais
    br=lambda s,w,h,cap,base,al='e':caixa(contorno(alfa(s,cap,base,h,w-3,.62,SANS,1.3),0xf,9)[1:h+1],w,h,al)
    A.poe(A1,128,0,br('Fase',40,16,12,14));A.poe(A1,208,0,br('Grupo',48,24,13,15));A.poe(A1,208,24,br('Dia',40,16,12,14))
    A.poe(A1,128,48,caixa(lut(alfa('Jogos',9.5,14,16,64,.62,SANS),(0,0xd,0xe,0xf)),66,16,'e'))
    for u,w in((128,16),(144,16),(160,16),(176,12)):A.poe(A1,u,80,br('º',w,16,15,17))
    L=Livre(A,A1,[(0,120,96,16),(128,240,96,16),(0,32,112,16),(48,240,112,16)]);A.limpa(A1,240,96,16,16);A.limpa(A1,240,112,16,16);W={}
    p1(32,112,16,'V','c')
    for s in('Rodada','Semifinal','Quartas','Eliminado','Campeão','Vice','Final','Finalista','Classificado','Aprov.','V seguidas','3º lugar','º dia'):
        m=sombra(alfa(s,11,13,16,54,.52));W[s]=(*L.poe(m),m.shape[1])
    print('rótulos: sobra',[f[1]-f[0] for f in L.f])
    for u,v,w,s in((0,48,48,'Ataque'),(48,48,56,'Defesa'),(0,64,64,'Equilíbrio'),(64,64,40,'Fôlego'),(0,80,40,'Veloc.'),(40,80,32,'Acel.'),(104,48,24,'Passe'),(72,80,48,'Chute'),(0,96,56,'Precisão'),(56,96,40,'Salto'),(0,112,48,'Cabeceio'),(48,112,48,'Técnica'),(128,48,40,'Drible'),(96,96,32,'Efeito'),(168,48,48,'Reação'),(104,64,24,'Altura'),(96,112,32,'Custo'),(216,48,40,'Pontos'),(144,64,32,'Restam'),
        (0,200,32,'Livre'),(80,208,24,'JPN'),(104,192,24,'Sel.'),(104,208,24,'res.'),(0,240,32,'base'),(32,240,48,'Pontos'),(80,240,48,'bônus')):p2(u,v,w,s)
    G=lambda s,w:caixa(sombra(alfa(s,17,20,24,w-1,.62)),w,24,'e')
    A.limpa(A2,128,104,32,24);A.poe(A2,160,104,G('Pontos',64));A.poe(A2,224,104,G('Total',32))
    return W
def grupos4(d,b,W,G):
    """G: {endereço: função(lista)->lista} com peças (w,h,u,v,x,y,cor)"""
    import grupos
    for a,f in G.items():
        g=grupos.grupo(d,a-b);n=f([list(e[:6])+[e[7]] for e in g]);assert len(n)<=len(g),hex(a)
        n+= [[1,1,250,100,0,0,65]]*(len(g)-len(n))
        for i,e in enumerate(n):struct.pack_into('<BBBBhhBB',d,a-b+10*i,*e[:6],255 if i==len(n)-1 else 0,e[6])
def _tira(L,*uv):return [e for e in L if (e[2],e[3]) not in uv]
def _pal(W,s,x,y,c=65):u,v,w=W[s];return [w,16,u,v,x,y,c]
def dias(d,W):
    """calendário da Copa: '7日目(第2節)' é montado letra a letra pelo programa; vira '7º dia  Rodada 2'"""
    from monta import asm
    b=0x800fc000;ini,fim=0x80123550,0x8012372c
    def peca(x,s=None):
        if s:u,v,w=W[s];t=0xd;uv=f'addiu $v0,$zero,{u}\n sb $v0,0xe($t4)\n addiu $v0,$zero,{v}\n sb $v0,0xf($t4)\n sh $a0,0x10($t4)\n sh $a2,0x12($t4)'
        else:w=8;t=0xc;uv='sll $v0,$t8,3\n sb $v0,0xe($t4)\n addiu $v0,$zero,0x20\n sb $v0,0xf($t4)\n addiu $v0,$zero,0x60\n sh $v0,0x10($t4)\n addiu $v0,$zero,0x1f8\n sh $v0,0x12($t4)'
        return f'''
     addiu $v0,$zero,{x}
     sw $zero,0($t4)
     sh $v0,4($t4)
     sh $a1,6($t4)
     addiu $v0,$zero,{w}
     sh $v0,8($t4)
     sh $a0,0xa($t4)
     addiu $v0,$zero,{t}
     sh $v0,0xc($t4)
     {uv}
     sb $v1,0x14($t4)
     sb $v1,0x15($t4)
     sb $v1,0x16($t4)
     addiu $t4,$t4,0x18'''
    c=asm('''
     addiu $a1,$t7,-3
     addiu $a0,$zero,0x10
     addiu $a2,$zero,0x1f4
     addiu $v1,$zero,0x80
     lui $t0,0x8000'''+peca(-145,'º dia')+peca(-104,'Rodada')+peca(-104+W['Rodada'][2]+2)+'''
     sw $t0,0($t4)
     sw $t0,0x18($t4)
     sw $t0,0x30($t4)
     sw $t0,0x48($t4)
     j 0x80123804
     addiu $t4,$t4,0x48
''',ini)
    assert len(c)<=fim-ini,len(c);d[ini-b:fim-b]=c.ljust(fim-ini,b'\0')
    # 第N節 sozinho: 'Rodada N'
    ini,fim=0x8012372c,0x80123804
    c=asm('''
     addiu $a1,$a2,0xa
     addiu $a0,$zero,0x10
     addiu $a2,$zero,0x1f4
     addiu $v1,$zero,0x80
     andi $t8,$t1,0xff'''+peca(-162,'Rodada')+peca(-162+W['Rodada'][2]+2)+'''
     lui $t0,0x8000
     j 0x80123818
     sw $t0,0($t4)
''',ini)
    assert len(c)<=fim-ini,len(c);d[ini-b:fim-b]=c.ljust(fim-ini,b'\0')
def grupos45(P4,P5,W):
    dias(P4,W)
    b=0x800fc000;KL=((224,96),(240,96));K={}
    def rodada(L):
        k=[e for e in L if (e[2],e[3])==(224,96)][0];return _tira(L,*KL)+[_pal(W,'Rodada',k[4]-24,k[5])]
    for a in(0x8013991c,0x8013993c):K[a]=rodada
    so=lambda L:_tira(L,(240,96))
    def seg(L):
        k=[e for e in L if (e[2],e[3])==(192,96)][0];return _tira(L,(240,96),(192,96),(32,112))+[_pal(W,'V seguidas',k[4]-8,k[5])]
    for a in(0x801399b8,0x80139aa8,0x80139d5c):K[a]=so
    for a in(0x80139a1c,0x80139a30):K[a]=seg
    def ae4(L):return [_pal(W,'Aprov.',84,-168),_pal(W,'V seguidas',124,-168)]+L[4:]
    K[0x80139ae4]=ae4
    um=lambda s:(lambda L:[_pal(W,s,L[0][4],L[0][5])]);K[0x80139cdc]=um('Finalista');K[0x80139d04]=um('Classificado');K[0x80139d38]=um('Eliminado')
    def f8c(L):
        L=[list(e) for e in L];L[1][4]=-87;L[2][4]=-87;L[0]=[1,1,250,100,0,0,65];L[3]=[1,1,250,100,0,0,65]
        L[4][4]=-36;L[5][4]=-84;L[6][4]=-36;L[7][4]=-84;return L
    K[0x80139f8c]=f8c;grupos4(P4,b,W,K)
    K={0x8010aa50:um('Campeão'),0x8010aa64:um('Vice'),0x8010aa84:um('Semifinal'),0x8010aaac:um('Quartas'),0x8010aad4:um('Eliminado'),
       0x8010aae0:lambda L:[_pal(W,'Final',0,0),_pal(W,'3º lugar',-10,180)]};grupos4(P5,b,W,K)
def tudo(P,arq,repoe,larga,l1,imm):
    import sel3
    d=P('SELECT3.BIN');b=0x800cb000;A=arq('BIN/DAT_LC.BIN')
    M=letras_tabela(A,d,b);it={o:larga(t) for o,t in sel3.M.items()}
    it.update({o:cod(t,M) for o,t in sel3.nomes(d).items()});it.update({o:l1(t) for o,t in sel3.INGLES.items()})
    e=cod('Edit.',M);d[0x1a4:0x1ac]=e.ljust(8,b'\0');d[0x198+2]=ord('-') if 0 else M['-']
    imm(d,'SELECT3.BIN',[(0x800d09dc,2,4)])
    titulos_aplica(A,d,b,sel3.TIT,sel3.TITD);W=rotulos(A);grupos45(P('SELECT4.BIN'),P('SELECT5.BIN'),W)
    repoe('SELECT3.BIN',d,it);aberturas(arq,d,b,list(ID))
AB={'AF':('Copa da África','Abertura da copa',('Mata-mata com 7 países','da África','Rumo ao topo da África!')),
'AS':('Copa da Ásia','Abertura da copa',('Mata-mata com 6 países','da Ásia e da Oceania','Rumo ao topo da Ásia!')),
'AM':('Copa América','Abertura da copa',('Mata-mata com 11 países das Américas','do Norte, Central e do Sul e do Caribe','Rumo ao título das Américas!')),
'EU':('Copa da Europa','Abertura da copa',('Fase de grupos: 4 grupos com 4 países','Os 2 melhores de cada grupo vão ao mata-mata','Rumo ao título da Europa!')),
'IC':('Copa Internacional','Abertura da copa',('Fase de grupos: 8 grupos com 4 países','Os 2 melhores de cada grupo vão ao mata-mata','Rumo ao título mundial!')),
'KO':('Copa KONAMI','Abertura da copa',('Copa personalizada','O campeão ganha a sede do clube!')),
'LG':('Liga Internacional','Abertura da liga',('16 países, todos contra todos','','Rumo ao título mundial!')),
'MS':('Abertura da Liga Mestre','Divisão 2',('16 clubes, todos contra todos','30 rodadas, 30 jogos','')),
'OL':('Abertura da Liga Mestre','Divisão 1',('16 clubes, todos contra todos','30 rodadas, 30 jogos',''))}
def aberturas(arq,d,b,P):
    import grupos
    pag=(704,256)
    for a in P:
        g=grupos.grupo(d,a-b);mapa=[e for e in g if e[7]==9];q=len(g)
        n=ID[a];A=arq('BIN/LC_%s.BIN'%n);t1,t2,ls=AB[n]
        V=(0,3,5,15,9) if n in('LG','MS','OL') else (0,11,9,7,1)
        if n=='KO':A.limpa(pag,0,64,136,64);A.limpa(pag,136,104,120,24)
        else:A.limpa(pag,0,64,256,64)
        nov=[]
        for i,(t,y) in enumerate(((t1,-186),(t2,155))):
            m=caixa(lut(alfa(t,17,22,32,250,.6,SANS,1.3),V),255,32);A.poe(pag,0,32*i,m);nov.append((255,32,0,32*i,-123,y,248))
        if n=='KO':z=((0,72,136,16,-64,92),(0,108,255,20,-123,112))
        elif n in('MS','OL'):z=((0,64,255,21,-123,-124),(0,85,255,21,-123,-94))
        else:z=((0,64,255,21,-123,-128),(0,85,255,21,-123,-102),(0,106,255,21,-123,92))
        for t,(u,v,w,h,x,y) in zip(ls,z):
            if not t:continue
            if n=='KO':A.poe(pag,u,v,caixa(lut(alfa(t,10.5,13,h,w-2,.6,FINA,1.7),V),w,h))
            else:A.poe(pag,u,v,caixa(lut(alfa(t,10.5,14,h,w-2,.6,FINA,1.7),V),w,h))
            nov.append((w,h,u,v,x,y,248))
        k=[e for e in mapa];nov+=[(e[0],e[1],e[2],e[3],e[4],e[5],9) for e in k];assert len(nov)<=q,(n,len(nov),q)
        for i,e in enumerate(nov):struct.pack_into('<BBBBhhBB',d,a-b+10*i,*e[:6],255 if i==len(nov)-1 else 0,e[6])
ID=dict(zip((0x800df35c,0x800df3ac,0x800df41c,0x800df494,0x800df534,0x800df5b8,0x800df61c,0x800df664,0x800df718),('AF','AM','AS','EU','IC','LG','KO','MS','OL')))
