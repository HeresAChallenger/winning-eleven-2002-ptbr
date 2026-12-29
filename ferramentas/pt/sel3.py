# SELECT3.BIN: telas da liga, da copa e da Liga Mestre. '·' = espaço de posição do original
SN='\n\n·······Sim\n\n·······Não'
def bloco(*ls):
    """menu de duas colunas: a segunda começa na 25ª letra"""
    return '\n\n'.join((e.ljust(24)+d) if d else e for e,d in ls)
CL,RE,CO,RC,EV,TI,AR,AS,CA,MM,PR,TC,RF,NU='Classificação','Resultados','Confrontos','Recordes','Evolução','Times','Artilharia','Assistências','Calendário','Mata-mata','Próxima rodada','Tabela e jogos','Reforços','Números das camisas'
M={
0x538:'Sai:\nEntra:\nConfirma?'+SN,0x574:'Encerrar a Liga Mestre?\n'+SN,
0x5c0:'\n\n·····Escolha o time\n········adversário.',0x5ec:'\n\n······Escolha o time.',
0x618:'\n···Ir para as Olimpíadas\n\n·······Salvar\n\n·······Sair',
0x650:'\n\n\nFim da eliminatória da Ásia.',0x670:'\n\n···Vai começar\n···a eliminatória da Ásia.',
0x698:'Encerrar as Olimpíadas?\n'+SN,0x6e8:'Encerrar a\nCopa Internacional?'+SN,
0x740:'\n···Ver o resultado final\n\n···Carregar dados\n\n···Sair',0x77c:'\n···Ir para o mata-mata\n\n···Salvar\n\n···Sair',
0x7b4:'\n\n\nFim da fase de grupos.',0x7d4:'\n\n···Vai começar\n···a fase de grupos.',
0x7fc:'Encerrar a copa?\n'+SN,0x848:'\n\nFim do mata-mata.',0x868:'\n\n\nVai começar o mata-mata.',
0x888:'Encerrar a liga?\n'+SN,
0x8d4:'\n\nFim das 44 rodadas da J2.',0x8f4:'\n\nFim das 22 rodadas da J2.',0x914:'\n\nFim das 15 rodadas\ndo 2º turno da J1.',0x944:'\n\nFim das 15 rodadas\ndo 1º turno da J1.',
0x974:'\n\n\nVai começar a J2.',0x98c:'\n\nVai começar\no 2º turno da J1.',0x9b8:'\n\nVai começar\no 1º turno da J1.',
0x9e4:'\n\n···Carregar dados\n\n···Sair',0xa0c:'Ir ao próximo jogo?\n'+SN,0xa50:'\n\n···Ir ao próximo jogo\n\n···Sair',0xa74:'\n···Ir ao próximo jogo\n\n···Salvar\n\n···Sair',
0xaa8:'Assistências:\nos 32 jogadores com mais\nassistências do grupo C.',0xb04:'Artilharia:\nos 32 jogadores com mais\ngols do grupo C.',
0xb58:'Times:\ndesempenho dos times\ndo grupo C, com dados dos\njogadores, cartões\ne lesões.',
0xbc8:'Reforços:\nuse os seus pontos para\ncontratar jogadores.\nSão permitidas até duas\ntransferências por rodada.',
0xc3c:'Números das camisas:\nmude os números à vontade.\nEscolha o jogador e depois\no número.',
0xc9c:'Decisão do campeonato:\nconfrontos e resultados,\ncom os gols de cada tempo.',0xcf8:'Final e 3º lugar:\nconfrontos e resultados,\ncom os gols de cada tempo.',
0xd54:'Classificação da J2:\nposição, pontos e saldo\nde gols de cada time.',0xd98:'Classificação da J1:\nposição, pontos e saldo\nde gols de cada time.',
0xddc:'Tabela e confrontos:\nposição, pontos, saldo\nde gols e o resultado\nde cada confronto.',0xe40:'Times:\nas estatísticas do time,\ncom dados dos jogadores\ne cartões.',
0xe8c:'Calendário:\ntodas as datas dos jogos,\ncom os resultados dos que\njá terminaram.',0xeec:'Eliminatória:\nclassificação e confrontos.\nVitória vale 3 pontos,\nempate 1 e derrota 0.',
0xf50:'Assistências:\nos 32 jogadores que mais\nderam passes para gol.\n\nSeja o maior garçom!',0xfac:'Artilharia:\nos 32 maiores goleadores\naté agora.\n\nSeja o artilheiro!',
0xff4:'Próxima rodada:\nos próximos jogos.',0x101c:'Recordes:\nas maiores sequências\ne o caminho do time.',0x1064:'Confrontos:\ntodos os resultados.\n{o} vitória   {d} empate\n{x} derrota',
0x10b4:'Resultados:\njogos da última rodada,\ncom os gols de cada tempo.',0x10f0:'Mata-mata:\nas chaves e quem já\npassou de fase.',0x1130:'Evolução:\ngráfico das posições.\n{O} escolhe até seis times\npara comparar.',
0x1198:'Classificação:\ndefinida por pontos e saldo\nde gols. Vitória vale 3,\nempate 1 e derrota 0.',
0x1208:'D2: próxima rodada',0x121c:'D2: calendário',0x1230:'D2: evolução',0x1240:'D2: recordes',0x1250:'D2: confrontos',0x125c:'D2: resultados',
0x126c:'D1: próxima rodada',0x1280:'D1: calendário',0x1294:'D1: evolução',0x12a4:'D1: recordes',0x12b4:'D1: confrontos',0x12c0:'D1: resultados',
0x12d0:'Voltar',0x12d8:'D2: classificação',0x12e4:'D1: classificação',0x12f0:'Números das camisas',0x1304:RF,0x1310:TC,0x1320:MM,0x1330:'Próximo jogo',0x1340:PR,0x1350:CA,
0x1360:'J2: classificação',0x136c:'J1: classificação',0x1378:AS,0x138c:AR,0x13a0:TI,0x13ac:EV,0x13b8:RC,0x13c4:CO,0x13cc:RE,0x13d8:CL,
0x1458:bloco((CL,RF),(RE,AR),(CO,AS),(RC,'D2: classificação'),(EV,CA),(TI,PR),('','Avançar')),
0x1568:bloco((RF,NU),('','Voltar')),
0x15b0:bloco(('D2: classificação','D2: evolução'),('D2: resultados','D2: calendário'),('D2: confrontos','D2: próxima rodada'),('D2: recordes','Voltar')),
0x164c:bloco(('D1: classificação','D1: evolução'),('D1: resultados','D1: calendário'),('D1: confrontos','D1: próxima rodada'),('D1: recordes','Voltar')),
0x16e8:bloco((CL,RF),(RE,AR),(CO,AS),(RC,'D1: classificação'),(EV,CA),(TI,PR),('','Avançar')),
0x17f8:bloco((MM,AS),(AR,CA),('','Avançar')),
0x1870:bloco((CL,AR),(CO,AS),(TI,CA),('','Avançar')),
0x1910:bloco((TC,AS),(TI,CA),(AR,'Avançar')),
0x1988:bloco((CL,TI),(RE,AR),(CO,AS),(RC,CA),(EV,PR),('','Avançar'))
}
# nomes na fonte das tabelas (12 letras no máximo)
CURTO={'Coreia do Sul':'Coreia','África do Sul':'África Sul','Arábia Saudita':'Arábia','Estados Unidos':'EUA','País de Gales':'Gales','Seleção do Mundo':'Mundo','Seleção da Europa':'Europa',
'Clássicos da Argentina':'Argentina 86','País Basco':'País Basco'}
CL2={'ﾅｲ':'Nenhum','バｰﾚｰﾝ':'Bahrein','ｶﾀｰﾙ':'Catar','ｸｳｪｰﾄ':'Kuwait','ｶザﾌｽﾀﾝ':'Cazaquistão','ﾀ\tｲ':'Tailândia','ﾎﾝジｭﾗｽ':'Honduras'}
TIT={0x800deeb8:CL,0x800deecc:RE,0x800deee0:CO,0x800deef4:RC,0x800def00:EV,0x800def14:TI,0x800def28:AR,0x800def3c:AS,0x800def50:CA,0x800def64:MM,0x800def78:PR,0x800def98:TC,0x800defcc:'Classificação geral',0x800defd8:'Acesso e queda',0x800defe4:RF,0x800deff8:'Camisas',0x800df004:'Pontos'}
TITD={}
for b in(0x800df07c,0x800df198):
    for o,t in zip((0,0x28,0x50,0x78,0x98,0xc0,0xe8),(CL,RE,CO,RC,EV,CA,PR)):TITD[b+o]=t
import paises,clubes
EXTRA={'ﾅｲ':'Nenhum','バｰﾚｰﾝ':'Bahrein','ｶﾀｰﾙ':'Catar','ｸｳｪｰﾄ':'Kuwait','ｶザﾌｽﾀﾝ':'Cazaquist.','ﾀ\tｲ':'Tailândia','ﾎﾝジｭﾗｽ':'Honduras'}
_R='Patagônia Mármara Bizâncio Peloponeso Ruhr Anhalt Vestfália Abruzos Toscana Emília Úmbria Lombardia Piemonte Marcas Flandres Noordzee Rijnkanaal Médoc Normandia Languedoc Provença Cantábria Andaluzia Navarra Catalunha País~Basco Highlands Yorkshire Europort Ligúria Londres Aragão'.split()
_P='Clás.~ARG Clás.~BRA Clás.~ALE Clás.~ITA Clás.~HOL Clás.~FRA Clás.~ING Mundo Europa Austrália Arábia Irã China Coreia Japão Equador Argentina Uruguai Paraguai Chile Peru Brasil Colômbia Costa~Rica México EUA Senegal África~Sul Camarões Nigéria Egito Tunísia Marrocos Rússia Ucrânia Turquia Grécia Bulgária Romênia Iugoslávia Croácia Eslovênia Hungria Áustria Eslováquia Polônia Finlândia Suécia Noruega Dinamarca Alemanha Tchéquia Itália Suíça Holanda Bélgica França Espanha Portugal Inglaterra Gales Escócia Irlanda'.split()
def nomes(d):
    """posição: nome, na ordem em que estão no programa"""
    L=[];i=0x1a78
    while i<0x1dbc:
        L.append(i);i=(d.index(b'\0',i)+4)&~3
    N=list(EXTRA.values())+[clubes.MED[x.replace('~',' ')] for x in _R]+[x.replace('~',' ') for x in _P];assert len(N)==len(L),(len(N),len(L))
    r=dict(zip(L,N));r.update({0x1b0:'Clás. ING',0x1bc:'Clás. FRA',0x1c4:'Clás. HOL',0x1cc:'Clás. ITA',0x1d4:'Clás. ALE',0x1dc:'Clás. BRA',0x1e4:'Clás. ARG'});assert max(map(len,r.values()))<=12;return r
INGLES={0x1dbc:'Fase final da Ásia Sub-23',0x1dd4:'Copa Internacional Sub-23',0x1dec:'Liga Mestre: Divisão 2',0x1e04:'Liga Mestre: Divisão 1',0x1e1c:'Copa Konami',0x1e28:'Liga Internacional',0x1e40:'Copa Internacional',0x1e54:'Copa Europeia',0x1e64:'Copa Asiática',0x1e70:'Copa Americana',0x1e80:'Copa Africana',0x1e8c:'Abertura:'}
