# Como contribuir

## Relatar um erro

Use um dos [formulários](../../issues/new/choose). Um erro por relato facilita a correção.

**Não envie o jogo nem links para ele**, em relatos ou em pull requests. Capturas de tela podem.

## Corrigir um texto ou um nome

Os textos em português ficam em `ferramentas/`:

- `pt/exe.py`, `pt/sel.py`, `pt/sel2.py`, `pt/sel2b.py`, `pt/sel3.py` e `pt/linhas.py`: menus, ajudas e avisos.
- `pt/partida.py`: formação, intervalo, resultado e replay.
- `pt/edi.py`: modo de edição.
- `pt/paises.py` e `pt/clubes.py`: seleções e clubes.
- `nomes/nomes_final.json`: jogadores. A ordem é a do jogo, então troque só o texto e nunca mude a posição. Não apague nem reordene nada em `nomes/ordem_longos.json`: os saves dependem dele.

O número antes de cada texto é a posição dele no programa do jogo. O espaço é limitado, e a montagem avisa com `SEM LUGAR` quando um texto não cabe.

Se não quiser mexer nos arquivos, um relato com a sugestão já basta.

## Gerar a imagem traduzida

Veja [docs/notas-tecnicas.md](docs/notas-tecnicas.md).
