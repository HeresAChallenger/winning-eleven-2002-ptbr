# linhas de opções (partida, copa e liga) de SELECT2.BIN: palavras inteiras gravadas na folha 960,256
SETA=(-88,-10)
A,N,R='Fácil','Normal','Difícil'
NIV={4:A,5:N,6:R};NIV2={6:A,7:N,8:R};SN={0:'Não',1:'Sim'}
# endereço: (rótulos {índice:(palavra,x)}, valores {índice:palavra ou (palavra,dx)}, x da seta esquerda ou None)
LIN={
0x800f7128:({2:('Período',-165)},{6:'Dia',7:'Noite',8:'Aleatório'},None),
0x800f71a0:({2:('Clima',-165)},{13:('Verão',-1),14:'/',15:('Sol',1),16:('Verão',-1),17:'/',18:('Chuva',1),19:('Inverno',-1),20:'/',21:('Sol',1),22:('Inverno',-1),23:'/',24:('Chuva',1),25:'Aleatório'},-125),
0x800f72c4:({2:('Tempo',-165),4:('min',-41)},{},None),
0x800f7314:({2:('Nível',-165)},NIV,None),
0x800f735c:({2:('Prorrogação',-165)},{6:'Não',7:'Sim'},None),
0x800f73ac:({3:('Gol de ouro',-165)},{5:'Não',6:'Sim'},None),
0x800f73f4:({3:('Pênaltis',-165)},{5:'Não',6:'Sim'},None),
0x800f743c:({2:('Estádio',-165)},{},None),
0x800f7484:({2:('Uniforme',-165),8:('Tipo',-69)},{},None),
0x800f7c50:({2:('Temporada',-106)},{11:'Meia',14:'Completa'},None),
0x800f7cf0:({2:('Tempo',-106),4:('min',58)},{},None),
0x800f7d40:({2:('Nível',-106)},NIV2,None),
0x800f7f80:({},{3:'Mata-mata',12:'Todos contra todos',13:'Fase de grupos'},None),
0x800f8048:({2:('Times',-112)},{},None),
0x800f80b8:({2:('Ida e volta',-112),5:('Grupos',-112)},{},None),
0x800f81a8:({2:('Tempo',-112),4:('min',76)},{},None),
0x800f81f8:({2:('Nível',-112)},NIV,None),
0x800f8240:({2:('Jogadores',-112)},{},None),
0x800f82d8:({2:('Grupos',-112)},{7:'Sim',8:'Não'},None),
0x800f85ac:({},{3:'Mata-mata',12:'Todos contra todos',13:'Fase de grupos'},None),
0x800f8674:({2:('Times',-112)},{},None),
0x800f86e4:({2:('Ida e volta',-112)},{6:'Sim',7:'Não'},None),
0x800f8734:({2:('Tempo',-112),4:('min',76)},{},None),
0x800f8784:({2:('Nível',-112)},NIV,None),
0x800f87cc:({2:('Jogadores',-112)},{},None),
}
# nomes escritos letra por letra (o grupo inteiro muda de lugar): 'c' centralizado, 'd' alinhado à direita
NOMES={
0x800f751c:'Stadio Discovolante',0x800f75a8:'Estádio de Berlim',0x800f7620:'Apex Twin',0x800f7684:'Coliseu da Lombardia',0x800f7708:'Estádio de Munique',
0x800f778c:'Postbus Arena',0x800f77e8:'Parc du Général',0x800f7858:'Plaza di Santiago',0x800f78d0:'Football Palace',0x800f7934:'Trad Brick',0x800f7990:'Dietromonti',
0x800f79ec:'Portfolio',0x800f7a34:'Hayes Hills',0x800f7a70:'Clubhouse',0x800f7aac:'Circular Quay Square',0x800f7b38:'Palais Royal',0x800f7b88:'Aleatório',
0x800f7db0:'Copa Internacional',0x800f7e28:'Copa da Europa',0x800f7e78:'Copa da África',0x800f7ec0:'Copa América',0x800f7f08:'Copa da Ásia',0x800f7f44:'Copa Konami',
}
