# telas que rodam durante a partida: formação (SELFORM), resultado (RESULT) e dados de replay/formação (REPLAYS)
import unicodedata,paises
MAIS={'パタゴニア':'Patagônia','ペロポネソス':'Peloponeso'}
NAC={'バーレーン':'Bahrein','カタール':'Catar','クウェート':'Kuwait','カザフスタン':'Cazaquistão','タイ':'Tailândia','U-23代表':'Sub-23','ナショナル':'Seleção','U23代表チーム':'Sub-23','ナショナルチーム':'Seleção','U-23日本控え':'Japão Sub-23 res.','日本控え':'Japão reserva','エディット選手':'Editado','国籍不明':'Desconhecida','国籍フリー':'Livre','マスターリーグデフォルトチーム':'Liga Mestre','ニュージーランド':'Nova Zelândia','レバノン':'Líbano','ホンジュラス':'Honduras','トリニダード・トバゴ':'Trinidad e Tobago','カナダ':'Canadá','シエラレオネ':'Serra Leoa','ザンビア':'Zâmbia','リベリア':'Libéria','ブルンジ':'Burundi','トーゴ':'Togo','DRコンゴ':'RD Congo','コートジボアール':'Costa do Marfim','ギニア':'Guiné','ガーナ':'Gana','アルジェリア':'Argélia','UAE':'Emirados','ジャマイカ':'Jamaica','北アイルランド':'Irlanda do Norte','ラトビア':'Letônia','マケドニア':'Macedônia','ボスニア・ヘルツェゴビナ':'Bósnia','ベラルーシ':'Belarus','グルジア':'Geórgia','ウズベキスタン':'Uzbequistão','アイスランド':'Islândia'}
SIG={'ARG':'ARG','BRA':'BRA','DEU':'ALE','ITA':'ITA','NLD':'HOL','FRA':'FRA','ENG':'ING'}
CL={'アルゼンチンクラシックス':'Clássicos ARG','ブラジルクラシックス':'Clássicos BRA','ドイツクラシックス':'Clássicos ALE','イタリアクラシックス':'Clássicos ITA','オランダクラシックス':'Clássicos HOL','フランスクラシックス':'Clássicos FRA','イングランドクラシックス':'Clássicos ING','ワールドオールスターズ':'Seleção Mundo','ユーロオールスターズ':'Seleção Europa'}
CURTO={'País de Gales':'Gales','Coreia do Sul':'Coreia do Sul','Estados Unidos':'EUA'}
def nome(j):
    k=unicodedata.normalize('NFKC',j)
    if k.endswith('クラシックス') and k[:3] in SIG:return 'Clás. '+SIG[k[:3]]
    if k in CL:return CL[k]
    r=NAC.get(k) or paises.TUDO.get(k);return CURTO.get(r,r)
SELFORM={
0xb0:'Sim\nNão',0xc0:'Copiar formação?',0xdc:'EM USO\nDADOS SALVOS',0x118:'POSIÇÕES',0x128:'POSTURA',0x134:'MARCAÇÃO',0x144:'TROCAR POR',0x158:'AUTOMÁTICO',0x164:'GOLEIRO\n\nTROCA JOGADOR',
0x184:'Cancelar',0x18c:'TROCAS -',0x1c8:'TROCAS  1',0x1d8:'TROCAS  0',0x1a4:'Normal\nAgressivo',0x1b0:'Cobertura\nPor zona\nIndividual',0x1f0:'Salva 4',0x1f8:'Salva 3',0x200:'Padrão',0x208:'Usuário',0x414:'Vazio',0x290:'BATEDOR',
0x2cc:'Carga automática',0x2dc:'SELECT troca\no lado do\ncontrole',0x2fc:'Manual L2+R1,R2\nDefesa auto\nNormal\nAtaque auto',0x324:'Manual\nSemi',
0x330:'FORMAÇÃO 22',0x33c:'FORMAÇÃO 21',0x348:'FORMAÇÃO 12',0x354:'FORMAÇÃO 11',
0x360:'Sem tática\nNormal\nAtaque centro\nAtaque direita\nAtaque esq.\nLado oposto\nTroca de lado\nCB avança\nPressão zona\nContra-ataque\nLinha imped.',
0x3d4:'Táticas\nEquilíbrio',0x3e8:'Trocar\nMarcação\nPostura\nPosições',0x420:'CPU',0x42c:'Menu de fora',0x438:'Menu da casa',0x45c:'Aguarde...',0x46c:'Copiar form.',
0x488:'Táticas',0x490:'Formação',0x49c:'Cobradores',0x4a8:'Substituir'}
MENU_FORM=('Concluir\nSubstituir\n',b'\r\x80\x80\x80','Cobradores\nCapitão\nFormação\nTáticas\nCopiar form.')
RESULT={0x130:'PRORROGA[]O',0x13c:'INTERVALO',0x148:'P\\NALTIS',0x150:'RESULTADO',
0x4028:'Chutes\nImpedimentos\nFaltas\nAmarelos\nVermelhos\nTiros livres\nEscanteios\nPenalidades',0x4064:'Tempo',0x4068:'Assist.',0x4070:'Gols'}
# copiados com tamanho fixo pelo programa: ficam no lugar (tamanho máximo)
RESULT_FIXO={0x504:('1T\n2T\n1P\n2P\npên.',24),0x51c:('1T\n2T\npên.',16),0x52c:('1T\n2T',8),0x534:('1T\n2T\n1P\n2P',20),0x570:('   (noturno)',16),0x580:('1T',4),0x588:(' (fim)',8),0x594:('1P',4),0x59c:(' (fim)',8),0x4010:('1T\n2T\n1P\n2P\npên.',24)}
REPLAYS={0x124c:'Divisão 2',0x1258:'Divisão 1',0x1264:'Limpar? Tem certeza?\nSim \nNão ',0x128c:'Copiar? Tem certeza?\nSim \nNão ',0x12b8:'Fora',0x12c0:'Casa',0x12c8:'Limpar',0x12cc:'Copiar',0x12d4:'Trocar',0x12dc:'Carregar',0x12e4:'Salvar',0x12ec:'Sair',
0x12f4:'USO Controle 1-C',0x1304:'USO Controle 1-B',0x1314:'USO Controle 1-A',0x1324:'USO Controle 2',0x1334:'USO Controle 1',0x1344:'Abertura',0x134c:'Decisão do título',0x135c:'Salvar formação',0x136c:'Carregar formação',
0x137c:'Copa Suntory\nDia ',0x1390:'2º turno',0x139c:'1º turno',0x13a8:'Elim. da Ásia',0x13b8:' ',0x13c0:'Gol contra',0x13d0:'3º lugar',0x13dc:'Quartas',0x13e8:'Semifinal',0x13f0:'Final',0x13fc:'ª fase',
0x1414:'Autor: \nAssist: ',0x1424:'Amistoso OK',0x1430:'Sim ',0x1438:'Não ',0x1440:'Casa e fora ',0x144c:'Jogadores ',0x145c:'Meia temporada',0x1468:'Completa',0x1470:'Mata-mata',0x147c:'Grupos',0x1488:'Todos x todos',0x1494:'Mata-mata',0x149c:'Amistoso',
0x14a8:'Opções',0x14b4:'Formação',0x14c0:'Replay',0x14c8:'Liga Mestre',0x14d4:'Liga Internac.',0x14e4:'Olimpíadas',0x14f0:'Copa da Ásia',0x14fc:'Copa América',0x1508:'Copa da África',0x1514:'Copa da Europa',0x1520:'Copa Konami',0x1528:'Copa Internac.',
0x1538:'Carregar replay',0x1544:'Salvar replay',0x1550:'Difícil',0x155c:'Normal',0x1564:'Fácil',0x15a0:'Situação',0x15a8:'Jogadores',0x15b4:'Nível',0x15bc:'Tempo',0x15c4:'Memory card'}
REPLAYS.update({o:'%2d min'%n for o,n in zip((0x1570,0x1578,0x1580,0x1588,0x1590,0x1598),(30,25,20,15,10,5))})
R_M={0x3f4:'Apaga a formação do time de fora.',0x428:'Apaga a formação do time da casa.',0x458:'Escolha qual formação apagar: casa ou fora.',0x494:'Copia a formação do time de fora para o da casa.',0x4d0:'Copia a formação do time da casa para o de fora.',
0x50c:'Escolha a origem da cópia: casa ou fora.',0x54c:'Escolha qual carregar: casa ou fora.',0x588:'Escolha qual salvar: casa ou fora.',0x5c4:'Apaga toda a formação da casa ou de fora.',0x608:'Copia a formação de um time para o outro.',0x658:'Troca as formações da casa e de fora entre si.',
0x694:'Carrega do memory card.',0x6b8:'Salva no memory card.',0x6d8:'Sai desta tela.'}
import sel
_QB,_RC,_VM,_AG=sel.QB,sel.RC,sel.VM,sel.AG
R_M.update({0x6f8:'Salva os dados de formação.\nSTART salva, {X} cancela.',0x750:'Carrega os dados de formação.\nSTART carrega, {X} cancela.',0x7a8:'Para salvar é preciso 1 bloco livre. Apague algo.',0x7e8:'Não há espaço para salvar (1 bloco).'+_VM,
0x838:' carregado.',0x84c:' salvo.',0x890:'Dados de formação',0x8a8:'Dados das Olimpíadas',0x8c4:'Dados da Liga Mestre',0x8dc:'Dados da liga',0x8ec:'Dados da copa',0x8fc:'Dados de replay',0x978:'Dados salvos.',
0x98c:'Dados salvos. Para assistir, vá em Opções\ne escolha Ver replay.',0x9e8:'Não foi possível apagar.\n{O} tenta de novo, {X} cancela.',0xa24:'Não foi possível apagar. Verifique se o memory card\nestá bem encaixado e tente de novo.',0xa74:'Apagando o arquivo que falhou.'+_AG,0xac0:'Não foi possível apagar.\nSe o arquivo continuar lá, apague depois.',
0xba0:'Ocorreu um erro ao carregar.\n{O} tenta de novo, {X} cancela.',0xbe8:'Ocorreu um erro.\nVerifique se o memory card está bem encaixado.',0xcc8:'Não há memory card.'+_VM,0xd08:'Não há dados salvos.'+_VM,0xdc4:'Os dados antigos serão substituídos.\nSTART salva, {X} cancela.',
0xe40:'O replay será salvo.\nSTART salva, {X} cancela.',0xec4:'Os dados serão carregados.\nSTART carrega, {X} cancela.',0xf08:'Dados carregados. Para usar,\nvá em Formação e escolha Copiar formação.',0xf6c:'Para salvar é preciso 1 bloco livre.\nApague algum dado para abrir espaço.',0xfb8:'Para salvar são precisos 2 blocos livres.\nApague algum dado para abrir espaço.',
0x1004:'Não é possível gravar sobre dados de outro jogo.',0x102c:'Escolha o replay. {O} confirma.',0x105c:'Para salvar são precisos 2 blocos livres. Apague algo.',0x109c:'Escolha os dados para carregar. {O} confirma.',0x10cc:'Escolha onde salvar. {O} confirma, {Q} apaga.',0x1104:'Não há espaço para salvar (2 blocos).'+_VM,
0x1154:'Não há dados para carregar.'+_VM,0x1198:'Verificando o memory card.'+_AG,0x11dc:'Não há memory card.\n{X} cancela.',0x1210:'Escolha o slot.\n{O} confirma, {X} cancela.'})
