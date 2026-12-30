# World Soccer Winning Eleven 2002 (PS1): tradução não oficial para português do Brasil

Tradução de fãs de **World Soccer Winning Eleven 2002** (Konami, PlayStation, 2002), feita a partir da versão japonesa. Os menus estão em português, com acentos e cedilha, e os jogadores e clubes aparecem com os nomes reais.

> **Versão 1.0.** O jogo já começa com tudo liberado. A beta 5 rodou no MiSTer e no PS1; a 1.0 só foi testada em emulador. Se você jogar, [relate o que encontrar](../../issues/new/choose).

## Tudo liberado desde o início

O Option File criado pelo jogo já traz as seleções clássicas, os 32 clubes da Liga Mestre no amistoso e o estádio Clubhouse. Um Option File que você já tinha continua como estava: para ver tudo liberado, use um memory card (ou canal) sem Option File do jogo.

## O que foi traduzido

- Menu principal, submenus, ajudas, avisos e mensagens de memory card
- Pausa, formação, intervalo, resultado e estatísticas
- Liga Mestre, copas e modo de edição
- Nomes de seleções, clubes e estádios
- Nomes dos jogadores, em alfabeto latino, com acentos e sem o limite de 10 letras
- Nomes digitados no modo de edição, agora com até 12 letras
- Os 32 clubes da Liga Mestre, com os nomes reais

**Continuam como no original:**

- A narração, em japonês
- Letreiros que o jogo japonês já traz em inglês, como GOAL KICK, CORNER KICK e Replay
- Títulos dos arquivos salvos, vistos na tela de memory card do console

## O que você precisa

Uma imagem do jogo **japonês original** (SLPM-87056), feita a partir do seu próprio disco, em `.chd` ou `.bin`. **Este repositório não contém o jogo**, e pedidos dele serão fechados.

| | Tamanho | SHA-1 |
|---|---|---|
| Faixa 1 do jogo original | 306.834.864 bytes | `2fe78a4ad41158742df6ee0644788963b0e49750` |
| Imagem completa em português (1.0) | 474.784.128 bytes | `78c0a9549ef5bff49627a792c4ec986dd65576a8` |

Uma imagem já modificada por outra tradução não serve.

## Como aplicar

1. Baixe o pacote na página de [releases](../../releases), descompacte e abra `winning-eleven-2002-ptbr-aplicador.html` no navegador, em um computador.
2. Escolha o `.chd` ou o `.bin` do jogo. Tudo acontece no seu computador e nada é enviado.
3. Baixe o `.bin`, o `.cue` e o `.cu2` novos para a mesma pasta. No emulador ou no MiSTer, abra o `.cue`.

**PSIO:** copie o `.bin` e o `.cu2`, com o mesmo nome, para a pasta do jogo. O PSIO não lê o `.cue`, e sem o `.cu2` a música do menu não toca.

Se o seu jogo tem um `.bin` por faixa, escolha o da faixa 1 e troque só esse arquivo em uma cópia da pasta.

## Saves e Option File

- **Campeonatos** (Copa e Liga Mestre) salvos na versão japonesa abrem normalmente. O modo Liga ainda não foi testado.
- **Option File:** abre, mas traz de volta os nomes de seleções gravados nele. Guarde uma cópia do seu.
- **Save states** do emulador feitos em outra versão não servem. Eles trazem os textos antigos de volta.
- **Saves da beta 5** continuam valendo. Nomes digitados com 11 ou 12 letras só aparecem direito a partir da beta 6.
- **Edição de nomes:** cabem até 12 letras. Com 11 ou 12, valem letras sem acento, espaço, ponto, hífen e apóstrofo, e só a primeira letra de cada palavra fica maiúscula. Com números, outros símbolos ou japonês, o limite continua em 10. Abrir um nome e dar OK sem mudar nada mantém o nome completo.
- **RetroAchievements:** a imagem traduzida tem um código diferente do original, por isso as conquistas não são reconhecidas.

## O que já foi testado

| Parte | Situação |
|---|---|
| MiSTer FPGA e PS1 | A beta 5 roda; a 1.0 ainda não foi testada neles |
| Música do menu no PSIO com o `.cu2` | Ainda não testada |
| Partida completa, formação, substituição, intervalo e resultado | Vistos em emulador |
| Os 15 estádios, memory card e modo de edição | Vistos em emulador |
| Liga Mestre: partida, reforços, tabelas, artilharia e assistências | Vista em emulador |
| Prorrogação | Ainda não vista |
| Tela final com o nome do campeão | Ainda não vista |
| Fim de temporada da Liga Mestre | Ainda não visto |
| Carregar um save do modo Liga | Ainda não testado |

As linhas marcadas como ainda não vistas ou não testadas são onde o seu teste mais ajuda.

**Defeito conhecido:** em listas com 16 seleções de nome comprido, o último nome pode perder as letras finais. O jogo tem um limite de letras por tela. Em Reforços, nomes muito compridos encostam no número do custo.

## Encontrou um erro?

[Abra um relato](../../issues/new/choose) se vir erro de português, texto cortado, nome errado de jogador ou travamento. Mande uma foto da tela e diga em que parte do jogo estava.

A planilha [nomes-dos-jogadores.xlsx](docs/nomes-dos-jogadores.xlsx) lista todos os nomes usados. A aba "Confirmados" reúne os que já foram corrigidos ou aprovados. Para propor a correção você mesmo, leia o [CONTRIBUTING.md](CONTRIBUTING.md).

## Créditos e aviso legal

**Projeto e curadoria:** Rafael "Riris" Barbosa ([@HeresAChallenger](https://github.com/HeresAChallenger)).

**Coautoria:** Claude (Anthropic), que fez a maior parte do trabalho técnico e da tradução.

**Fontes das letras:** as ajudas usam a 6x13 "misc-fixed" do X11, de domínio público. Outros letreiros foram desenhados a partir da Liberation Sans e da Liberation Serif.

World Soccer Winning Eleven 2002 pertence à Konami. Os nomes de clubes e jogadores pertencem aos seus titulares. Este é um projeto de fãs, gratuito, sem fins comerciais e sem vínculo com eles nem apoio deles. Não distribua o jogo nem a imagem já traduzida: compartilhe só o aplicador.

As ferramentas têm [licença MIT](LICENSE). A licença não cobre o jogo, nem a tradução dos textos dele.
