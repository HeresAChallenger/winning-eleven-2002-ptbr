# textos das telas de partida (SELFORM, RESULT, REPLAYS): regrava e acerta ponteiros e endereços montados em código
import struct
from lista import refs,le,BASE
from tools.pinta import *
D_ITAL=ITAL
def repoe2(n,d,itens,extra=(),livres=()):
    """itens {posição: bytes}; aceita referências por ponteiro ou por lui/addiu (a metade alta tem de continuar igual)"""
    b,f0=BASE[n];R=refs(n);L=[]
    for o in itens:
        assert b+o-f0 in R,(n,hex(o),'sem referência');e=d.index(b'\0',o);f=(e+4)&~3;L.append([o,f])
    for o,f in L:d[o:f]=bytes(f-o)
    L+=[list(x) for x in livres];L.sort();j=[]
    for x,y in L:
        if j and j[-1][1]>=x:j[-1][1]=max(y,j[-1][1])
        else:j.append([x,y])
    uni={};falta=0
    for o,t in itens.items():uni.setdefault(bytes(t),[]).append(o)
    for t,os_ in sorted(uni.items(),key=lambda x:(not any(r[0]=='c' for o in x[1] for r in R[b+o-f0]),-len(x[0]))):
        al=4 if any(r[0]=='c' for o in os_ for r in R[b+o-f0]) else 1
        q=len(t)+1;c=[v for v in j if v[1]-(v[0]+al-1&-al)>=q]
        if not c:falta+=q;print('SEM LUGAR',n,hex(os_[0]),t);continue
        v=min(c,key=lambda v:v[1]-v[0]);a=v[0]+al-1&-al;v[0]=a+q;d[a:a+len(t)]=t;na=b+a-f0
        for o in os_:
            va=b+o-f0
            for r in R[va]:
                if r[0]=='p':struct.pack_into('<I',d,r[1],na)
                else:
                    assert (na+0x8000)>>16==(va+0x8000)>>16;struct.pack_into('<H',d,r[2],na&0xffff)
    for a,t in extra:
        c=[v for v in j if v[1]-v[0]>len(t)]
        if not c:falta+=len(t)+1;print('SEM LUGAR',n,hex(a),t);continue
        v=min(c,key=lambda v:v[1]-v[0]);d[v[0]:v[0]+len(t)]=t;struct.pack_into('<I',d,a-b+f0,b+v[0]-f0);v[0]+=len(t)+1
    print(n,'sobra',sum(y-x for x,y in j),'falta',falta)
C={'Clássicos ARG':'Clá.ARG','Clássicos BRA':'Clá.BRA','Clássicos ALE':'Clá.ALE','Clássicos ITA':'Clá.ITA','Clássicos HOL':'Clá.HOL','Clássicos FRA':'Clá.FRA','Clássicos ING':'Clá.ING','Seleção Mundo':'Mundo','Seleção Europa':'Europa','Coreia do Sul':'Coreia','Arábia Saudita':'Arábia','África do Sul':'África Sul'}
def tudo(P,larga,sup):
    import partida as p,sel
    d=P('SELFORM.BIN');it={o:sup(t) for o,t in p.SELFORM.items()};a,m,z=p.MENU_FORM;it[0x4b4]=sup(a)+m+sup(z)
    def paises(n,a,b,it):
        i=a
        while i<b:
            e=o_[n].index(b'\0',i);t=o_[n][i:e]
            if t:
                q=p.nome(t.decode('cp932'))
                if q:it[i]=sup(q)
            i=(e+4)&~3
    o_={n:le(n) for n in('SELFORM.BIN','RESULT.BIN','REPLAYS.BIN')}
    paises('SELFORM.BIN',0x504,0x834,it);FX={0x18c:'TROCAS     -',0x1c8:'TROCAS      1',0x1d8:'TROCAS      0'}
    for o,t in FX.items():it.pop(o);d[o:o+len(t)]=t.encode()
    it.update({o:sup(C.get(t,t)) for o,t in [(o,next((k for k in C if sup(k)==v),None)) for o,v in it.items()] if t});repoe2('SELFORM.BIN',d,it)
    # BATEDOR (7 letras) só entra na célula do KICKER sem o ponto de folga entre letras: largura maior que a caixa faz o jogo não desenhar nada
    assert d[0x53fc:0x5400]==bytes.fromhex('1800b0af');d[0x53fc:0x5400]=bytes.fromhex('1800a0af')
    d=P('RESULT.BIN');it={o:sup(t) for o,t in p.RESULT.items()};paises('RESULT.BIN',0x158,0x504,it);it.update({o:sup(C.get(t,t)) for o,t in [(o,next((k for k in C if sup(k)==v),None)) for o,v in it.items()] if t});x=o_['RESULT.BIN'][0x4078:0x40b4];y=x.index(b'\xcc\xab')+0x4078;d[y:y+12]=sup('Formação').ljust(12);
    for o,(t,n) in p.RESULT_FIXO.items():
        t=sup(t);assert len(t)<n and not any(d[o+n-1:o+n]);d[o:o+n]=t.ljust(n,b'\0')
    repoe2('RESULT.BIN',d,it,livres=[(o+len(sup(t))+1,o+n) for o,(t,n) in p.RESULT_FIXO.items() if n>=16])
    d=P('REPLAYS.BIN');r=o_['REPLAYS.BIN'];s=le('SELECT.BIN');J={bytes(s[o:s.index(b'\0',o)]):t for o,t in sel.M.items()}
    it={o:sup(t) for o,t in p.REPLAYS.items()};i=0x3f4
    while i<0x1248:
        e=r.index(b'\0',i);t=p.R_M.get(i) or J.get(r[i:e])
        if t:it[i]=larga(t,56)
        i=(e+4)&~3
    paises('REPLAYS.BIN',0x1780,0x1c08,it);repoe2('REPLAYS.BIN',d,it)
def imagens(arq):
    from tools.pinta import alfa,contorno,caixa,SANS
    import numpy as np
    A=arq('BIN/DAT2D.BIN');P=(576,0);Q=(512,0)
    A.poe(P,116,11,caixa(contorno(alfa('Gol contra',9,10,11,54,.7),8,15),58,13))
    for v,s in((130,'Refazer'),(142,'Concluir')):
        z=A.le(P,154,v,92,9)
        a,b=0,9;z[a:b,4:86]=9
        o=alfa(s,8,8,b-a,70,.95);m=np.where(o>.45,0xd,0);so=np.zeros_like(m);so[1:,1:]=np.where(o[:-1,:-1]>.45,7,0);m=np.where(m,m,so)
        x=4+(84-m.shape[1])//2;t=z[a:b,x:x+m.shape[1]];t[m>0]=m[m>0];A.poe(P,154,v,z);print('botão',s,a,b)
    for v,r,n in((232,'Narr.','Jon Kabira'),(244,'Com.','T. Nakanishi')):
        A.limpa(Q,128,v,33,12);A.limpa(Q,162,v,94,12)
        A.poe(Q,128,v,caixa(contorno(alfa(r,8,9,10,29,.8),8,5),32,12,'e'));A.poe(Q,162,v,caixa(contorno(alfa(n,8,9,10,90,.85),8,5),94,12,'e'))

def _v(o,lim=.5):
    m=np.pad(o>lim,((0,0),(1,1)));return m
def relevo(o,fill=0xa,fora=0xf,borda=5):
    """letra com contorno escuro à esquerda e sombra clara à direita/embaixo"""
    m=np.pad(o>.45,1);r=np.zeros(m.shape,np.uint8);S=lambda dy,dx:np.roll(np.roll(m,dy,0),dx,1)
    r[S(0,-1)|S(-1,0)]=borda;r[S(0,1)|S(1,0)|S(1,1)]=fora;r[m]=fill;return r[1:-1]
def grandes(P,arq):
    """letras grandes do intervalo e do resultado: folha 640,0 v64-96 e tabelas do RESULT"""
    d=P('RESULT.BIN');b=0x80149800;A=arq('BIN/DAT2D.BIN');PG=(640,0);A.limpa(PG,0,64,234,16);A.limpa(PG,0,80,184,16)
    itens=[(c,c) for c in 'INTERVALOSUDPG']+[('[','Ç'),(']','Ã'),('\\','Ê')];itens=list(dict.fromkeys(itens));u,v,lim=0,64,234
    G=[]
    for k,c in itens:
        o=alfa(c,13 if c in 'ÇÃÊ' else 13,14,16,40,1.12,D_ITAL,1.2) if c not in 'ÃÊÇ' else alfa(c,10.2 if c!='Ç' else 11.5,14 if c!='Ç' else 12.6,16,40,1.4,D_ITAL,1.2)
        m=np.pad(o>.5,((0,0),(1,2)));h,w=m.shape;S=lambda dy,dx:np.roll(np.roll(m,dy,0),dx,1)
        r=np.zeros(m.shape,np.uint8);r[S(0,-1)|S(-1,0)]=2;r[S(0,2)|S(1,1)]=1;r[S(0,1)|S(1,0)]=0xe
        for y in range(h):
            for x in range(w):
                if m[y,x]:q=int((w-x)*.7+y*1.1);r[y,x]=(0xc,0xa,9,8,7,6,4)[q-3] if 3<=q<10 else 0xe if q<3 else 3
        G.append((k,r))
    for k,r in sorted(G,key=lambda x:-x[1].shape[1]):
        w=r.shape[1]
        if u+w>lim:assert v==64,'letras grandes sem espaço';u,v,lim=0,80,184
        A.poe(PG,u,v,r);i=ord(k)-65;d[0x8014d77c-b+2*i]=u;d[0x8014d77d-b+2*i]=w;struct.pack_into('<I',d,0x8014dae0-b+4*i,v);u+=w
    print('letras grandes até',u,v)
def rotulos(arq):
    A=arq('BIN/DAT2D.BIN');G=(512,0)
    for v,s in((210,'1T'),(222,'2T'),(234,'1P'),(246,'2P')):A.poe(G,96,v,caixa(relevo(alfa(s,8,9,10,24,1.25,D_ITAL,1.2)),32,10,'d'))
    A.poe(G,168,196,caixa(relevo(alfa('ACRÉSCIMOS',8.6,11.6,12,84,1.2,D_ITAL,1.2)),88,12,'d'))
    Q=(704,0);f=lambda s,h,b,H,w,z=1.4:alfa(s,h,b,H,w,z,SANS,1.15)>.5
    # atributos por cima do campinho: preserva as linhas do campo
    N=('ATAQUE','DEFESA','FÍSICO','FÔLEGO','RAPIDEZ','ARRANQUE','REAÇÃO','IMPULSÃO','CABECEIO','TÉCNICA','PASSE','POTÊNCIA','PRECISÃO','DRIBLE','EFEITO')
    Z=A.le(Q,142,128,90,121);campo=np.select([np.isin(Z,(2,9,0xb)),np.isin(Z,(1,6,7,8,0xa,0xc,0xd,0xe))],[2,1],0).astype(np.uint8)
    T=np.zeros(Z.shape,bool)
    for k,s in enumerate(N):
        m=f(s,5,7,9,82);T[8*k:8*k+9,2:2+m.shape[1]]|=m
    A.poe(Q,142,128,np.where(T,np.select([campo==2,campo==1],[9,6],3),campo).astype(np.uint8))
    for k,s in enumerate(('DESTRO','CANHOTO','AMBOS')):A.poe(Q,46,200+8*k,caixa(f(s,5,7,8,40).astype(np.uint8)*3,42,8,'e'))
    for k,(s,c) in enumerate((('CURTO','C'),('LONGO','L'),('DIREITA','D'),('ESQUERDA','E'))):
        v=226+8*k;bg=7+k;m=caixa(f(s,4,4,4,44,1.7).astype(np.uint8),46,4);A.poe(Q,50,v,np.where(m,6,bg).astype(np.uint8));m=caixa(f(c,4,4,4,9,1.9).astype(np.uint8),10,4);A.poe(Q,114,v,np.where(m,6,0xb).astype(np.uint8))
    m=caixa(f('SALVAR',5,5,5,36,1.45).astype(np.uint8),38,5);A.poe(Q,58,138,np.where(m,0xf,8).astype(np.uint8))
    A.poe(Q,122,115,caixa(lut(alfa('CAPITÃO',6,8,8,52,1.4,SANS,1.2),(0,0,8,0xc)),56,8))
    for v,s in((25,'DEF'),(33,'ATQ')):A.poe(Q,144,v,caixa(relevo(alfa(s,6,6,7,28,1.5,D_ITAL,1.2),0xa,0xf,0),32,7,'e'))
_K0='アイルランド スコットランド ウェールズ イングランド オランダ スイス イタリア チェコ|ポルトガル スペイン フランス ベルギー ドイツ デンマーク ノルウェー スウェーデン|フィンランド ポーランド スロバキア オーストリア ルーマニア ブルガリア ギリシャ トルコ|ハンガリー スロベニア クロアチア ユーゴスラビア ウクライナ ロシア モロッコ チュニジア|エジプト ナイジェリア カメルーン 南アフリカ コロンビア ブラジル ペルー チリ|セネガル アメリカ メキシコ コスタリカ パラグアイ ウルグアイ アルゼンチン エクアドル|日本 韓国 中国 イラン イングランドクラシックス フランスクラシックス オランダクラシックス イタリアクラシックス|サウジアラビア オーストラリア ユーロオールスターズ ワールドオールスターズ ドイツクラシックス ブラジルクラシックス アルゼンチンクラシックス アラゴン'
_K1='ロンドン リグリア ユーロポート ヨークシャー アンダルシア カンタブリア プロヴァンス ラングドック|ハイランド ヴァスコンガダス カタルーニャ ナヴァラ ノルマンディ メドック リーンカナール ノージーカナール|フランドル マルケ ピエモンテ ロンバルディア ヴェストファーレン アンハルト ルール ペロポネソス|ウンブリア エミリア トスカーナ アブルッツィ ビザンチノープル マルマラ パタゴニア'
_FIXN={'日本':'Japão','韓国':'Coreia do Sul','中国':'China','南アフリカ':'África do Sul','ビザンチノープル':'Bizâncio','アメリカ':'Estados Unidos'}
def nomes_estadio(arq,dentro=2):
    """T_NAME: nomes dos times e dos estádios na abertura da partida; cada faixa de 256 pontos fica em duas metades empilhadas"""
    import partida,linhas,clubes,paises
    A=arq('BIN/T_NAME.BIN');n=0
    for base,K in((0,_K0),(256,_K1)):
        for c,l in enumerate(K.split('|')):
            for i,k in enumerate(l.split()):
                s=clubes.FULL.get(paises.REG_PT.get('ビザンチノーブル' if k=='ビザンチノープル' else k)) or _FIXN.get(k) or partida.nome(k);assert s,k
                o=np.pad(alfa(s,9.4,12,16,236,1.45,D_ITAL,1.25),((0,0),(4,4)));m=o>.5
                r=np.zeros((16,256),np.uint8);w=m.shape[1];S=np.zeros(m.shape,bool);S[1:,2:]|=m[:-1,:-2];S[1:,1:]|=m[:-1,:-1]
                r[:,:w][S]=0xd;r[:,:w][o>.3]=7;r[:,:w][m]=0xf
                P=(base+64*(c//2),0);u=c%2*128
                A.poe(P,u,32*i,r[:,:128]);A.poe(P,u,32*i+16,r[:,128:]);n+=1
    E=('Stadio Discovolante','Estádio de Berlim','Apex Twin','Coliseu da Lombardia','Estádio de Munique','Dietromonti','Portfolio','Hayes Hills','Clubhouse','Circular Quay Square'),('Postbus Arena','Parc du Général','Plaza di Santiago','Football Palace','Trad Brick','Palais Royal')
    for c,l in enumerate(E):
        for i,s in enumerate(l):
            o=np.pad(alfa(s,8,9.6,12,240,1.4,D_ITAL,1.2),((0,0),(1,3)));m=o>.5;r=np.zeros((12,256),np.uint8);w=m.shape[1];x=128-w//2
            S=np.zeros(m.shape,bool);S[1:,2:]|=m[:-1,:-2];S[1:,1:]|=m[:-1,:-1];z=r[:,x:x+w];z[S]=0xf;z[o>.3]=0xb;z[m]=8
            v=24*i if i<5 else 128+24*(i-5)
            A.poe((384,0),c*128,v,r[:,:128]);A.poe((384,0),c*128,v+12,r[:,128:])
