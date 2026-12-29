# nomes por texto japonês (sem espaços)
REG={'パタゴニア':'Patagônia','マルマラ':'Mármara','ビザンチノーブル':'Bizâncio','ペロポネソス':'Peloponeso','ルール':'Ruhr','アンハルト':'Anhalt','ヴェストファーレン':'Vestfália','アブルッツィ':'Abruzos','トスカーナ':'Toscana','エミリア':'Emília','ウンブリア':'Úmbria','ロンバルディア':'Lombardia','ピエモンテ':'Piemonte','マルケ':'Marcas','フランドル':'Flandres','ノージーカナール':'Noordzee','リーンカナール':'Rijnkanaal','メドック':'Médoc','ノルマンディ':'Normandia','ラングドック':'Languedoc','プロヴァンス':'Provença','カンタブリア':'Cantábria','アンダルシア':'Andaluzia','ナヴァラ':'Navarra','カタルーニャ':'Catalunha','ヴァスコンガダス':'País Basco','ハイランド':'Highlands','ヨークシャー':'Yorkshire','ユーロポート':'Europort','リグリア':'Ligúria','ロンドン':'Londres','アラゴン':'Aragão'}
import clubes
REG_PT=dict(REG);REG={k:clubes.MED[v] for k,v in REG.items()}
PAIS={'アルゼンチンクラシックス':'Clássicos da Argentina','ブラジルクラシックス':'Clássicos do Brasil','ドイツクラシックス':'Clássicos da Alemanha','イタリアクラシックス':'Clássicos da Itália','オランダクラシックス':'Clássicos da Holanda','フランスクラシックス':'Clássicos da França','イングランドクラシックス':'Clássicos da Inglaterra','ワールドオールスターズ':'Seleção do Mundo','ユーロオールスターズ':'Seleção da Europa',
'オーストラリア':'Austrália','サウジアラビア':'Arábia Saudita','イラン':'Irã','中国':'China','韓国':'Coreia do Sul','日本':'Japão','エクアドル':'Equador','アルゼンチン':'Argentina','ウルグアイ':'Uruguai','パラグアイ':'Paraguai','チリ':'Chile','ペルー':'Peru','ブラジル':'Brasil','コロンビア':'Colômbia','コスタリカ':'Costa Rica','メキシコ':'México','アメリカ':'Estados Unidos','セネガル':'Senegal','南アフリカ':'África do Sul','カメルーン':'Camarões','ナイジェリア':'Nigéria','エジプト':'Egito','チュニジア':'Tunísia','モロッコ':'Marrocos','ロシア':'Rússia','ウクライナ':'Ucrânia','トルコ':'Turquia','ギリシャ':'Grécia','ブルガリア':'Bulgária','ルーマニア':'Romênia','ユーゴスラビア':'Iugoslávia','クロアチア':'Croácia','スロベニア':'Eslovênia','ハンガリー':'Hungria','オーストリア':'Áustria','スロバキア':'Eslováquia','ポーランド':'Polônia','フィンランド':'Finlândia','スウェーデン':'Suécia','ノルウェー':'Noruega','デンマーク':'Dinamarca','ドイツ':'Alemanha','チェコ':'Tchéquia','イタリア':'Itália','スイス':'Suíça','オランダ':'Holanda','ベルギー':'Bélgica','フランス':'França','スペイン':'Espanha','ポルトガル':'Portugal','イングランド':'Inglaterra','ウェールズ':'País de Gales','スコットランド':'Escócia','アイルランド':'Irlanda'}
TUDO={**REG,**PAIS,'マスターリーグデータ':'Dados da Liga Mestre'}
MAI=dict(zip('AUSTRALIA,SOUDI ARABIA,IRAN,CHINA,KOREA,JAPAN,ECUADOR,ARGENTINA,URUGUAY,PARAGUAY,CHILE,PERU,BRAZIL,COLOMBIA,COSTA RICA,MEXICO,U_STATES,SENEGAL,SOUTH AFRICA,CAMEROON,NIGERIA,EGYPT,TUNISIA,MOROCCO,RUSSIA,UKRAINE,TURKEY,GREECE,BULGARIA,ROMANIA,YUGOSLAVIA,CROATIA,SLOVENIA,HUNGARY,AUSTRIA,SLOVAKIA,POLAND,FINLAND,SWEDEN,NORWAY,DENMARK,GERMANY,CZECHO,ITALY,SWITZERLAND,NETHERLANDS,BELGIUM,FRANCE,SPAIN,PORTUGAL,ENGLAND,WALES,SCOTLAND,IRELAND'.split(','),
 'Austrália,Arábia Saudita,Irã,China,Coreia do Sul,Japão,Equador,Argentina,Uruguai,Paraguai,Chile,Peru,Brasil,Colômbia,Costa Rica,México,EUA,Senegal,África do Sul,Camarões,Nigéria,Egito,Tunísia,Marrocos,Rússia,Ucrânia,Turquia,Grécia,Bulgária,Romênia,Iugoslávia,Croácia,Eslovênia,Hungria,Áustria,Eslováquia,Polônia,Finlândia,Suécia,Noruega,Dinamarca,Alemanha,Tchéquia,Itália,Suíça,Holanda,Bélgica,França,Espanha,Portugal,Inglaterra,País de Gales,Escócia,Irlanda'.upper().split(',')))
MAI.update({'CLASSIC ARGENTINA':'CLÁSSICOS ARG','CLASSIC BRAZIL':'CLÁSSICOS BRA','CLASSIC GERMANY':'CLÁSSICOS ALE','CLASSIC ITALY':'CLÁSSICOS ITA','CLASSIC NETHERLANDS':'CLÁSSICOS HOL','CLASSIC FRANCE':'CLÁSSICOS FRA','CLASSIC ENGLAND':'CLÁSSICOS ING','WORLD ALLSTARS':'SELEÇÃO DO MUNDO','EURO ALLSTARS':'SELEÇÃO DA EUROPA'})
def paises(d,a,b):
    """{posição: nome} para os textos SJIS de a até b"""
    r={};i=a
    while i<b:
        e=d.index(b'\0',i);t=bytes(d[i:e]).decode('cp932').replace('　','').replace(' ','')
        if t in TUDO:r[i]=TUDO[t]
        i=(e+4)&~3
    return r
def maiusculas(d,a,b):
    r={};i=a
    while i<b:
        e=d.index(b'\0',i);t=bytes(d[i:e]).decode('latin1')
        if t in MAI:r[i]=MAI[t]
        i=(e+4)&~3
    return r

MAI.update({'PATAGONIA':'PATAGÔNIA','MARMARA':'MÁRMARA','BYZANTINOBUL':'BIZÂNCIO','PELOPONNISOS':'PELOPONESO','WESTFALEN':'VESTFÁLIA','ABRUZZI':'ABRUZOS','EMILIA':'EMÍLIA','UMBRIA':'ÚMBRIA','MARCHE':'MARCAS','FLANDRE':'FLANDRES','NOORDZEEKANAAL':'NOORDZEE','MEDOC':'MÉDOC','NORMANDIE':'NORMANDIA','PROVENCE':'PROVENÇA','CANTABRIA':'CANTÁBRIA','ANDALUCIA':'ANDALUZIA','CATALUNA':'CATALUNHA','VASCONGADAS':'PAÍS BASCO','LIGURIA':'LIGÚRIA','LONDON':'LONDRES','ARAGON':'ARAGÃO'})
MAI.update({k:clubes.CAIXA[next(c for c in clubes.C if c.upper()==MAI.get(k,k))] for k in 'PATAGONIA MARMARA BYZANTINOBUL PELOPONNISOS RUHR ANHALT WESTFALEN ABRUZZI TOSCANA EMILIA UMBRIA LOMBARDIA PIEMONTE MARCHE FLANDRE NOORDZEEKANAAL RIJNKANAAL MEDOC NORMANDIE LANGUEDOC PROVENCE CANTABRIA ANDALUCIA NAVARRA CATALUNA VASCONGADAS HIGHLANDS YORKSHIRE EUROPORT LIGURIA LONDON ARAGON'.split()})
REG_INV={v:k for k,v in clubes.MED.items()}
