# clubes da Liga Mestre: nome do jogo (já em português) -> nome real. (completo, médio, sigla)
C={}
for l in '''Patagônia|Boca Juniors|Boca Juniors|BOC
Mármara|Dinamo Kiev|Dinamo Kiev|DKV
Bizâncio|Galatasaray|Galatasaray|GAL
Peloponeso|Olympiacos|Olympiacos|OLY
Ruhr|Bayer Leverkusen|Leverkusen|LEV
Anhalt|Bayern München|Bayern|BAY
Vestfália|Borussia Dortmund|Dortmund|DOR
Abruzos|Roma|Roma|RMA
Toscana|Fiorentina|Fiorentina|FIO
Emília|Parma|Parma|PAR
Úmbria|Lazio|Lazio|LAZ
Lombardia|Milan|Milan|MIL
Piemonte|Juventus|Juventus|JUV
Marcas|Internazionale Milano|Inter|INT
Flandres|PSV Eindhoven|PSV|PSV
Noordzee|Feyenoord|Feyenoord|FEY
Rijnkanaal|Ajax|Ajax|AJX
Médoc|Bordeaux|Bordeaux|BOR
Normandia|Paris Saint-Germain|PSG|PSG
Languedoc|Olympique Marseille|Marseille|OLM
Provença|Monaco|Monaco|MON
Cantábria|Deportivo La Coruña|Deportivo|DEP
Andaluzia|Valencia|Valencia|VAL
Navarra|Real Madrid|Real Madrid|RMD
Catalunha|Barcelona|Barcelona|BAR
País Basco|Aston Villa|Aston Villa|AVL
Highlands|Newcastle United|Newcastle|NEW
Yorkshire|Leeds United|Leeds|LEE
Europort|Liverpool|Liverpool|LIV
Ligúria|Chelsea|Chelsea|CFC
Londres|Arsenal|Arsenal|ARS
Aragão|Manchester United|Man. United|MUN'''.split('\n'):
    k,*v=l.split('|');C[k]=tuple(v)
FULL={k:v[0] for k,v in C.items()};MED={k:v[1] for k,v in C.items()}
# maiúsculas: só letras sem til e trema, até 19 letras
CAIXA={k:{'Bayern München':'BAYERN','Internazionale Milano':'INTERNAZIONALE','Deportivo La Coruña':'DEPORTIVO','Paris Saint-Germain':'PARIS SAINT GERMAIN'}.get(v,v.upper()) for k,v in FULL.items()}
SIG=dict(zip('PTA MRA BZA PNS RUR AHT WES ABR TSC EML UMB LBD PMT MRC FLD NZK RNK MDC NMA LNG PRO CNT AND NAV CTL VAS HGL YOK ERO LIG LDN AGN'.split(),[v[2] for v in C.values()]))
# tela final (ENDING.BIN): espaço contado
FINAL={CAIXA[k]:{'Man. United':'MANCHESTER UTD'}.get(v,v.upper()) for k,v in MED.items()}
def siglas(d):
    """troca a lista de siglas (32 seguidas, 4 bytes cada) no lugar"""
    v=b''.join(k.encode()+b'\0' for k in SIG);n=b''.join(k.encode()+b'\0' for k in SIG.values());assert d.count(v)==1;i=d.index(v);d[i:i+len(v)]=n
