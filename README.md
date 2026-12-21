# Site do Colégio Cristão Girafinhas

https://girafinhas.github.io — site estático publicado pelo GitHub Pages.

## Estrutura

| Arquivo / pasta | Função |
|---|---|
| `_fonte/gerar.py` | **Fonte de todas as páginas.** Textos, menus, rodapé, SEO e sitemap ficam aqui. |
| `*.html`, `sitemap.xml`, `robots.txt` | Gerados automaticamente. Não edite à mão: rode o gerador. |
| `styles.css` | Sistema visual único (cores, tipografia, espaçamentos, componentes, movimento). |
| `site.js` | Menu, agendamento com WhatsApp e videochamada, depoimentos, mural, filtros, animações. |
| `mural.js` | Avisos e eventos do mural (editável pela escola). |
| `img/` | Logo, girafas, manchas da marca, imagens ilustrativas, imagem de compartilhamento (`og.jpg`). |
| `img/fotos/` | Fotos reais da escola (veja abaixo). |
| `backup/` | Versões antigas, apenas para referência. |

## Como atualizar

**Gerar as páginas** (na raiz do repositório):

```
python3 _fonte/gerar.py
```

**Publicar avisos no mural:** edite `mural.js`. Eventos com data futura aparecem em
“Próximos eventos”; quando a data passa, vão sozinhos para “Já aconteceu”.

## Fotos reais da escola

Hoje o site usa 3 imagens ilustrativas. O selo “Imagem ilustrativa” está escondido (opção `MOSTRAR_ROTULO = False` no topo de `_fonte/gerar.py`); troque para `True` e rode o gerador se quiser exibi-lo de novo.
Para trocar por fotos reais, salve a foto em `img/fotos/` com o nome da vaga (JPG ou PNG,
de preferência com 1600 px ou mais) e rode o gerador. Ele converte para WebP, cria a versão
para celular e remove o selo automaticamente.

| Vaga | Onde aparece | Formato ideal |
|---|---|---|
| `hero-1.jpg`, `hero-2.jpg`, `hero-3.jpg` | Fotos que se revezam no topo do Início | vertical (4:5) |
| `hero-detalhe.jpg` | Foto redonda no topo do Início | quadrada |
| `proposta.jpg` | Proposta pedagógica (Início) | vertical |
| `sala.jpg`, `bercario.jpg`, `patio.jpg` | Mosaico “Estrutura” (Início) | vertical / quadrada |
| `convite.jpg` | Faixa “Venha conhecer” (Início) | horizontal larga |
| `escola.jpg` | Topo de “A escola” | vertical |
| `turmas.jpg` | Topo de “Turmas” | vertical |
| `festas.jpg` | Topo de “Espaço para festas” | vertical |
| `visita.jpg` | Página “Agendar visita” | horizontal |

Use apenas fotos autorizadas pelas famílias (crianças) e pela equipe.

## Google (Search Console)

1. Acesse https://search.google.com/search-console e adicione a propriedade `https://girafinhas.github.io/`.
2. Escolha a verificação por **tag HTML**, copie só o código do `content="..."` e cole em `GSC = ''` no topo de `_fonte/gerar.py`.
3. Rode o gerador, publique e clique em “Verificar”.
4. Em “Sitemaps”, envie `sitemap.xml`.
5. Crie ou atualize o **Perfil da Empresa no Google** com o mesmo endereço, telefone e o link do site.

## Publicação

O GitHub Pages publica automaticamente a branch `main`. Depois de rodar o gerador:

```
git add -A
git commit -m "Atualiza o site"
git push origin main
```

Em 1 a 2 minutos o site está atualizado.
