# SLPM_870.56: menu de pausa e treino. T: fonte de 1 byte (posições fixas ajustadas em REMENDOS); M: caixa de ajuda
T={
0x41a34:'Manual',0x41a3c:'Semi',0x41a44:'Manual 3',0x41a4c:'Manual 2',0x41a54:'Manual 1',0x41a5c:'Manual 0',
0x41a64:'Computador',0x41a6c:'Controle ',0x41a74:'Controle  1-C',0x41a80:'Controle  1-B',0x41a8c:'Controle  2',0x41a98:'Controle  1-A',
0x41aa4:'Embaixo',0x41aa8:'Em cima',
0x41aac:'Marca tática\t\xb0OFF',0x41abc:'Placar\t\xb0OFF',0x41ac8:'Tempo\t\xb0OFF',0x41ad4:'Nome\t\xb0OFF',0x41ae4:'Radar\t\xb0Embaixo',
0x41af0:'Salvar e carregar',0x41b08:'Ajustar formação',
0x41b44:'Velocidade',0x41b50:'Controles',
0x41b68:'Escanteio da direita',0x41b78:'Escanteio da esquerda',0x41b88:'Falta',0x41b90:'Tabela e chute',0x41ba0:'Treino livre',
0x41bac:'Mono  ',0x41bb4:'Estéreo',
0x41c34:'Narração\t\x90OFF',0x41c40:'Áudio\t\x90Estéreo',
0x41c50:'USO        Controle 1-A',
0x41c68:'Vertical longe',0x41c70:'Vertical média',0x41c78:'Vertical perto',0x41c80:'Zoom',0x41c88:'TV',0x41c8c:'Panorâmica',
0x41c94:'Normal longe',0x41ca0:'Normal média',0x41cac:'Normal perto',
0x41cb8:'Sair do treino',0x41cc4:'Tipo de treino',0x41cd0:'Continuar',0x41cdc:'Sair do jogo',0x41ce8:'Som',
0x41cf4:'Tela',0x41d00:'Câmera',0x41d08:'Formação',0x41d14:'Continuar',0x41d20:'Iniciar jogo',
0x41d2c:'PAUSE   Controle 1-A',
}
# troca só o começo (e o fim) da barra
BARRA={0x41b18:(0x41b44,'Lento \r','Veloz'),0x41bc0:(0x41be4,'Vol. música\t\x90\r',None),0x41be4:(0x41c0c,'Vol. efeitos\t\x90\r',None),0x41c0c:(0x41c34,'Vol. da voz\t\x90\r',None)}
M={
0x41d64:'Treino',0x41d6c:'Voltar ao menu',0x41d84:'Jogar outra partida',0x41d9c:'Tem certeza?\n\x0b         Sim\n\x0b         Não',0x41dd4:'Não',0x41ddc:'Sim',
0x41de4:'Os lesionados não podem continuar.',
0x41e0c:'{Q} alterna a troca de jogador entre semi e manual.',
0x41e48:'Muda o controle usado.',0x41e6c:'Liga ou desliga a marca da tática em uso.',0x41e9c:'Mostra ou esconde o placar.',
0x41ec0:'Mostra ou esconde o tempo de jogo.',0x41ee8:'Mostra ou esconde o nome do jogador.',0x41f14:'Muda a posição do radar ou esconde o radar.',
0x41f44:'Salva e carrega dados de formação.',0x41f70:'Ajuste a formação e as táticas.',0x41f94:'Ajuste a velocidade do jogo.',0x41fb8:'Ajusta a velocidade do jogo.',
0x41fd8:'Altera os controles e o modo de jogo.',0x42008:'Teste da bola',
0x4201c:'Treine jogadas de escanteio pela direita.',0x4204c:'Treine jogadas de escanteio pela esquerda.',0x4207c:'Treine jogadas de falta.',
0x420ac:'Treine chutes a gol.',0x420c8:'Use o campo todo e treine jogadas de ataque.',
0x420fc:'Ajusta o volume da música.',0x42120:'Ajusta o volume dos efeitos sonoros.',0x42144:'Ajusta o volume da narração.',0x42164:'Liga ou desliga a narração.',0x42188:'Alterna entre estéreo e mono.',
0x421ac:'Câmera vertical, vista de longe.',0x421cc:'Câmera vertical, a média distância.',0x421ec:'Câmera vertical, vista de perto.',0x4220c:'Câmera próxima ao jogador.',
0x42228:'Câmera com ângulo de transmissão de TV.',0x42254:'Câmera aberta, vista do alto.',0x42278:'Câmera normal, vista de longe.',0x42298:'Câmera normal, a média distância.',0x422b8:'Câmera normal, vista de perto.',
0x422d8:'Encerra o treino.',0x422f4:'Escolhe o tipo de treino.',0x42310:'Volta ao treino.',0x4232c:'Começa o treino.',
0x42348:'Abandona a partida e volta ao menu principal.',0x4237c:'Ajusta a narração, a música e os efeitos sonoros.',0x423ac:'Mostra ou esconde informações na tela.',0x423d4:'Muda o ponto de vista.',
0x423e8:'Faz substituições e ajusta as táticas.',0x42418:'Volta ao jogo.',0x4242c:'Começa a partida.',
}
# (endereço, bytes esperados, novos): deslocamentos dentro dos textos
REMENDOS=[(0x800300b8,15,17),(0x800300b0,18,20),(0x800300f0,0x10000-7,0x10000-9),(0x8003010c,0x10000-7,0x10000-9),(0x80030104,0xba,0x43),
(0x8002f714,8,7),(0x8002f744,6,10),(0x8002fd74,7,7),(0x8002fda8,10,6),(0x8002fdd8,5,7),(0x8002fe08,5,8),(0x8002fe38,9,14)]
ENTER=[(0x80087c64,7,9),(0x80087c84,9,11),(0x80087c94,9,11)]
