# Site do Colégio Cristão Girafinhas

https://girafinhas.github.io

## Estrutura
- `index.html` e demais páginas: geradas por `_fonte/gerar.py` (modelo único de cabeçalho e rodapé)
- `styles.css`: folha de estilos única, organizada em tokens, base, layout, componentes e páginas
- `site.js`: menu, abas, agendamento (presencial e on-line), depoimentos e mural
- `mural.js`: avisos do mural (editável)
- `backup/styles-antigo.css`: CSS da versão anterior, guardado como referência

## Como atualizar
- Avisos do mural: edite `mural.js`.
- Textos e páginas: edite `_fonte/gerar.py` e rode `python3 _fonte/gerar.py` na raiz.
