# Notas técnicas

Base: World Soccer Winning Eleven 2002, SLPM-87056.

## Montagem

Requisitos: Linux, Python 3 com `numpy`, `Pillow` e `unicorn`, e as fontes Liberation em `/usr/share/fonts/truetype/liberation/`.

As ferramentas usam caminhos fixos em `/root/work`:

```sh
mkdir -p /root/work/en
cp -r ferramentas/. /root/work/
# coloque a imagem original, com todas as faixas, em /root/work/en/en.bin e en.cue
cd /root/work
python3 tools/iso.py      # extrai os arquivos do disco para fs/
python3 monta2.py         # gera pt.bin e pt.cue
python3 receita.py        # compara as duas imagens e gera receita.b64
```

O `receita.b64` vai na constante `RECEITA` do aplicador em `aplicador/`.

O `pt.bin` da montagem não tem os códigos de correção dos setores alterados. O aplicador os calcula, por isso o SHA-1 da imagem que ele entrega é outro.

## Como o jogo guarda os textos

- **Programas:** o executável carrega em `0x80010000`, SELECT.BIN em `0x8007eb38` e SELECT2, SELECT3 e SELECT8 em `0x800cb000`. As demais bases estão em `tools/lista.py`. Os textos são cadeias apontadas por tabelas ou por pares `lui`/`addiu`. A montagem muda o lugar deles e corrige as referências.
- **Escrita geral:** rotina `0x80031ba4`, com uma estrutura de 20 bytes (x, y, paleta, largura, texto, fonte, alinhamento). Um texto mais largo que a caixa simplesmente não é desenhado.
- **Letreiros dos menus:** a folha de letras vem de DATSEL.BIN e DATSEL3.BIN. O katakana deu lugar a letras latinas com acentos, em Latin-1.
- **Ajudas:** o jogo usa letras de 2 bytes. Aqui, cada par de bytes desenha duas letras de 6 pontos.
- **Nomes dos jogadores:** 10 bytes por nome. Um nome longo de fábrica vira um código que aponta para o texto, e `nomes/ordem_longos.json` mantém a posição dele entre versões. Um nome digitado com 11 ou 12 letras é guardado em 5 bits por letra (`nome12.py`).
- **Folhas de imagem:** os arquivos `BIN/*.BIN` têm entradas de 16 bytes e dados comprimidos. O leitor está em `tools/lz.py`.
- **Tabelas da liga:** o jogo desenha no máximo 128 pedaços de texto por tela. Alguns grupos de letras viraram um desenho só para caber.

## O que o aplicador traz

A receita guarda os textos e desenhos novos, além de instruções para copiar trechos da imagem que você escolher. Ela confere o SHA-1 de cada arquivo do jogo antes e depois da troca. Sem a imagem original, não há como montar o jogo a partir dela.

## Tudo liberado por padrão

Os itens liberáveis são bits de `0x80072b34` (bits 0 a 10), salvos no Option File; `0x80072b2c` guarda quais já foram anunciados. `INIT.BIN` (carregado em `0x80110000`) monta os valores padrão, e a tradução passa a gravar `0x7ff` nos dois.

## PSIO

O PSIO ignora o `.cue` e lê um `.cu2` para as faixas de áudio. O aplicador gera esse arquivo no formato 2 do Systems Console, com tudo deslocado em 2 segundos.
