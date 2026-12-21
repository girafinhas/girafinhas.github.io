#!/usr/bin/env python3
"""Gera todas as páginas do site do Colégio Cristão Girafinhas a partir de um modelo único.

Uso (na raiz do repositório):  python3 _fonte/gerar.py

Fotos reais: salve em img/fotos/ com o nome da vaga (ex.: img/fotos/hero-1.jpg).
Ao rodar o gerador, a foto é convertida para .webp (grande e pequena) e passa a ser usada
no lugar da imagem ilustrativa, sem o selo "Imagem ilustrativa". Veja a lista de vagas em FOTOS.
"""
import os, json, glob, urllib.parse, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = '50'                                   # versão dos arquivos estáticos (limpa o cache)
SITE = 'https://girafinhas.github.io/'
HOJE = datetime.date.today().isoformat()
GSC = ''                                   # código de verificação do Google Search Console (opcional)

# ------------------------------------------------------------------ Contato e links oficiais
NOME = 'Colégio Cristão Girafinhas'
WA = '553141123690'
FONE = '(31) 4112-3690'
EMAIL = 'girafinhas.coordenacao@gmail.com'
ENDERECO = 'Av. Riacho das Pedras, 568'
BAIRRO = 'Jardim Riacho das Pedras'
CIDADE = 'Contagem'
UF = 'MG'
CEP = '32241-320'
INSTA = 'https://www.instagram.com/colegiocristao.girafinhas/'
APP = 'https://app.diarioescola.com.br/fundamental/pais/'
MAPS = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote('%s - %s, %s - %s, %s' % (ENDERECO, BAIRRO, CIDADE, UF, CEP))
MAP_EMBED = 'https://www.google.com/maps?q=' + urllib.parse.quote('%s, %s, %s - %s' % (ENDERECO, BAIRRO, CIDADE, UF)) + '&output=embed'

def wa(text): return 'https://wa.me/%s?text=%s' % (WA, urllib.parse.quote(text))
SABER = wa("Olá, equipe Girafinhas! 🦒\nQuero *saber mais* sobre a escola para o meu filho(a).\n\nGostaria de informações sobre turmas, horários e valores. Obrigado(a)!")
FESTAS = wa("Olá, equipe Girafinhas! 🦒\nGostaria de informações sobre o *Espaço Girafinhas para festas e aniversários*.")
CODIGO = wa("Olá, equipe Girafinhas! 🦒\nSou responsável por aluno(a) e preciso do *código de acesso* do app Diário Escola Pais.\n\nNome do aluno(a): ")
OUTRO_HORARIO = wa("Olá, equipe Girafinhas! 🦒\nGostaria de combinar um horário de visita diferente dos disponíveis no site.")
DUVIDA = wa("Olá, equipe Girafinhas! 🦒\nTenho uma dúvida sobre a escola:\n\n")
VITRINE = 'https://wa.me/5581992702353?text=' + urllib.parse.quote("Olá! Vi o site do Colégio Girafinhas e quero um site também.")

# ------------------------------------------------------------------ Ícones
I_WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.2c0-.1-.2-.2-.5-.3z"/></svg>'
I_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M10.5 18.5h3"/></svg>'
I_INSTA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'
I_PREV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>'
I_NEXT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'
I_BOOK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M9 7h6M9 11h4"/></svg>'
CHEV = '<svg class="chev" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
GIR = '<img class="gir" src="img/girafa.svg" alt="" width="20" height="34">'
SPOTS = '<span class="spots" aria-hidden="true"></span>'

# ------------------------------------------------------------------ Fotos (vagas)
# vaga: (imagem ilustrativa usada enquanto não houver foto real, texto alternativo)
FOTOS = {
    'hero-1':   ('sorrindo', 'Crianças sorrindo juntas na sala de aula'),
    'hero-2':   ('roda', 'Crianças brincando de roda'),
    'hero-3':   ('bercario', 'Educadora brincando com bebês no berçário'),
    'hero-detalhe': ('bercario', 'Educadora brincando com bebês'),
    'proposta': ('roda', 'Crianças brincando de roda no pátio'),
    'sala':     ('sorrindo', 'Crianças na sala de aula'),
    'patio':    ('roda', 'Crianças brincando no espaço de brincar'),
    'bercario': ('bercario', 'Educadora com bebês no berçário'),
    'convite':  ('roda', 'Crianças brincando juntas'),
    'escola':   ('roda', 'Crianças brincando no espaço da escola'),
    'turmas':   ('bercario', 'Educadora acompanhando bebês'),
    'festas':   ('roda', 'Crianças brincando e celebrando juntas'),
    'visita':   ('sorrindo', 'Crianças sorrindo na escola'),
}

def _prepare_real_photos():
    """Converte fotos reais (jpg/png) de img/fotos para webp grande e pequeno."""
    try:
        from PIL import Image, ImageOps
    except ImportError:
        return
    for src in glob.glob(os.path.join(ROOT, 'img', 'fotos', '*')):
        base, ext = os.path.splitext(src)
        if ext.lower() not in ('.jpg', '.jpeg', '.png') or base.endswith('-sm'):
            continue
        big, small = base + '.webp', base + '-sm.webp'
        if os.path.exists(big) and os.path.getmtime(big) >= os.path.getmtime(src):
            continue
        im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
        for path, w in ((big, 1600), (small, 800)):
            c = im.copy(); c.thumbnail((w, w * 2))
            c.save(path, 'WEBP', quality=80, method=6)

def _size(rel):
    try:
        from PIL import Image
        return Image.open(os.path.join(ROOT, rel)).size
    except Exception:
        return (1400, 933)

def photo(slot, ratio='photo--43', cls='', lazy=True, sizes='(max-width:1020px) 100vw, 50vw', priority=False, reveal=True):
    fallback, alt = FOTOS[slot]
    real = os.path.join(ROOT, 'img', 'fotos', slot + '.webp')
    if os.path.exists(real):
        name, cap = 'fotos/' + slot, ''
    else:
        name, cap = fallback, '<figcaption>Imagem ilustrativa</figcaption>'
    w, h = _size('img/%s.webp' % name)
    sm = 'img/%s-sm.webp' % name
    srcset = (' srcset="%s 800w, img/%s.webp %dw" sizes="%s"' % (sm, name, w, sizes)) if os.path.exists(os.path.join(ROOT, sm)) else ''
    load = ' fetchpriority="high"' if priority else (' loading="lazy"' if lazy else '')
    rv = ' data-reveal="img"' if reveal else ''
    return ('<figure class="photo %s %s"%s><img src="img/%s.webp"%s width="%d" height="%d" alt="%s" decoding="async"%s>%s</figure>'
            % (ratio, cls, rv, name, srcset, w, h, alt, load, cap)).replace('  ', ' ').replace(' "', '"')

def slide(slot, active=False, priority=False):
    fallback, alt = FOTOS[slot]
    real = os.path.exists(os.path.join(ROOT, 'img', 'fotos', slot + '.webp'))
    name = 'fotos/' + slot if real else fallback
    w, h = _size('img/%s.webp' % name)
    load = ' fetchpriority="high"' if priority else ' loading="lazy"'
    return ('<figure class="slide%s"><img src="img/%s.webp" srcset="img/%s-sm.webp 800w, img/%s.webp %dw" sizes="(max-width:1020px) 92vw, 46vw" width="%d" height="%d" alt="%s" decoding="async"%s></figure>'
            % (' is-active' if active else '', name, name, name, w, w, h, alt, load)), real

# ------------------------------------------------------------------ Estrutura comum
NAV = [('escola.html', 'A escola'), ('turmas.html', 'Turmas'), ('depoimentos.html', 'Depoimentos'),
       ('mural.html', 'Mural'), ('duvidas.html', 'Dúvidas')]

def header(cur):
    links = ''.join('<li><a href="%s"%s>%s</a></li>' % (u, ' aria-current="page"' if u == cur else '', t) for u, t in NAV)
    fam = ' aria-current="page"' if cur == 'pais.html' else ''
    return f'''<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="site-header" id="topo">
  <div class="container">
    <a class="brand" href="index.html" aria-label="{NOME}, página inicial"><img src="img/logo.svg" alt="{NOME}" width="114" height="54"></a>
    <nav class="nav" id="nav" aria-label="Principal">
      <ul class="nav-links">{links}</ul>
      <a class="nav-family" href="pais.html" aria-label="Área da família"{fam}>{I_PHONE}<span>Área da família</span></a>
      <a class="btn btn--primary" href="visita.html">Agendar visita</a>
      <div class="nav-extra">
        <a href="{SABER}" target="_blank" rel="noopener">WhatsApp {FONE}</a>
        <span>{ENDERECO} · {BAIRRO} · {CIDADE}/{UF}</span>
        <span>Segunda a sexta, das 6h40 às 18h40</span>
      </div>
    </nav>
    <button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="nav"><span>Menu</span><i aria-hidden="true"></i></button>
  </div>
</header>'''

FOOTER = f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-brand">
        <a class="footer-logo" href="index.html" aria-label="{NOME}, página inicial"><img src="img/logo.svg" alt="{NOME}" width="110" height="52" loading="lazy"></a>
        <p>Educação infantil cristã em {CIDADE} ({UF}), do berçário ao Infantil 5.</p>
        <div class="social"><a href="{INSTA}" target="_blank" rel="noopener" aria-label="Instagram do Girafinhas">{I_INSTA}</a><a href="{SABER}" target="_blank" rel="noopener" aria-label="WhatsApp do Girafinhas">{I_WA}</a></div>
      </div>
      <div><h2 class="foot-h">A escola</h2><ul><li><a href="escola.html">Nossa história</a></li><li><a href="turmas.html">Turmas e rotina</a></li><li><a href="festas.html">Espaço para festas</a></li><li><a href="mural.html">Mural</a></li></ul></div>
      <div><h2 class="foot-h">Famílias</h2><ul><li><a href="visita.html">Agendar visita</a></li><li><a href="pais.html">Área da família</a></li><li><a href="depoimentos.html">Depoimentos</a></li><li><a href="duvidas.html">Dúvidas frequentes</a></li></ul></div>
      <div><h2 class="foot-h">Contato</h2><ul>
        <li><a href="{MAPS}" target="_blank" rel="noopener">{ENDERECO}<br>{BAIRRO}, {CIDADE}/{UF}</a></li>
        <li>Segunda a sexta, 6h40 às 18h40</li>
        <li><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp {FONE}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      </ul></div>
    </div>
    <div class="footer-legal"><span>© 2026 {NOME}</span><a class="credit" href="{VITRINE}" target="_blank" rel="noopener">Site por <b>Vitrine Viva</b></a></div>
  </div>
</footer>'''

WA_FLOAT = f'<a class="wa-float" href="{SABER}" target="_blank" rel="noopener" aria-label="Falar com a escola pelo WhatsApp">{I_WA}<span>Fale com a escola</span></a>'
MOBILE_BAR = f'<div class="mobile-bar" id="mobileBar"><a class="btn btn--wa" href="{SABER}" target="_blank" rel="noopener">{I_WA}Quero saber mais</a><a class="btn btn--primary" href="visita.html">Agendar visita</a></div>'

ORG_ID = SITE + '#escola'
ORG = {
    '@type': ['Preschool', 'LocalBusiness'], '@id': ORG_ID, 'name': NOME,
    'alternateName': 'Girafinhas', 'url': SITE, 'logo': SITE + 'img/logo.svg', 'image': SITE + 'img/og.jpg',
    'description': 'Educação infantil cristã em Contagem (MG), do berçário ao Infantil 5, com período integral das 6h40 às 18h40.',
    'telephone': '+55-31-4112-3690', 'email': EMAIL,
    'address': {'@type': 'PostalAddress', 'streetAddress': ENDERECO, 'addressLocality': CIDADE,
                'addressRegion': UF, 'postalCode': CEP, 'addressCountry': 'BR'},
    'areaServed': {'@type': 'City', 'name': 'Contagem'}, 'hasMap': MAPS,
    'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification',
        'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'opens': '06:40', 'closes': '18:40'}],
    'sameAs': [INSTA],
}

PAGES = []

def ld_script(obj):
    return '<script type="application/ld+json">%s</script>\n' % json.dumps(obj, ensure_ascii=False, separators=(',', ':'))

def page(fname, title, desc, body, crumb=None, body_class='', ld_extra=None, preload='', scripts=''):
    url = SITE if fname == 'index.html' else SITE + fname
    graph = [ORG, {'@type': 'WebSite', '@id': SITE + '#site', 'url': SITE, 'name': NOME, 'inLanguage': 'pt-BR'}] if fname == 'index.html' else \
            [{'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': SITE},
                {'@type': 'ListItem', 'position': 2, 'name': crumb or title, 'item': url}]}]
    graph.append({'@type': 'WebPage', '@id': url + '#pagina', 'url': url, 'name': title, 'description': desc,
                  'inLanguage': 'pt-BR', 'isPartOf': {'@id': SITE + '#site'}, 'about': {'@id': ORG_ID}})
    if ld_extra: graph.append(ld_extra)
    ld = ld_script({'@context': 'https://schema.org', '@graph': graph})
    gsc = '<meta name="google-site-verification" content="%s">\n' % GSC if GSC else ''
    robots = '<meta name="robots" content="noindex">\n' if fname == '404.html' else ''
    canon = '' if fname == '404.html' else '<link rel="canonical" href="%s">\n' % url
    html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<script>document.documentElement.className+=' js'</script>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{canon}{robots}{gsc}<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="{NOME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{NOME}: educação infantil cristã em Contagem">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#fbf7f0">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="img/girafa.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="img/icone-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{preload}<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,300..500,50;1,9..144,300..500,50&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="styles.css?v={V}">
{ld}</head>
<body{(' class="%s"' % body_class) if body_class else ''}>
{header(fname)}
<main id="conteudo">
{body.strip()}
</main>
{FOOTER}
{WA_FLOAT}
{'' if 'no-bar' in body_class else MOBILE_BAR}
{scripts}<script src="site.js?v={V}" defer></script>
</body>
</html>
'''
    open(os.path.join(ROOT, fname), 'w', encoding='utf-8').write(html)
    if fname != '404.html':
        PAGES.append((url, '1.0' if fname == 'index.html' else ('0.9' if fname in ('visita.html', 'turmas.html', 'escola.html') else '0.7')))

def page_head(crumb, eyebrow, h1, lead, media=None):
    crumbs = f'<nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>'
    if media:
        return f'''<section class="page-head page-head--split">
  {SPOTS}
  <div class="container">
    <div class="ph-copy intro">{crumbs}<span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p class="lead">{lead}</p></div>
    <div class="ph-media">{media}</div>
  </div>
</section>'''
    return f'''<section class="page-head">
  {SPOTS}
  <div class="container intro">{crumbs}<span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p class="lead">{lead}</p></div>
</section>'''

def cta(title, text, primary=('visita.html', 'Agendar uma visita'), wa_label='Falar no WhatsApp', wa_link=None):
    return f'''<section class="section section--tight">
  <div class="container">
    <div class="cta" data-reveal>{SPOTS}<div><h2>{title}</h2><p>{text}</p></div>
      <div class="actions"><a class="btn btn--gold" href="{primary[0]}">{primary[1]}</a><a class="btn btn--ghost-light" href="{wa_link or SABER}" target="_blank" rel="noopener">{I_WA}{wa_label}</a></div>
    </div>
  </div>
</section>'''

def tab(i, label, body, selected=False):
    return f'''<button class="tab-btn" type="button" role="tab" id="tab-{i}" aria-controls="panel-{i}" aria-selected="{'true' if selected else 'false'}">{label}{CHEV}</button>
        <div class="tab-panel" id="panel-{i}" role="tabpanel" aria-labelledby="tab-{i}"{'' if selected else ' hidden'}>{body}</div>'''

_prepare_real_photos()

# ================================================================== INÍCIO
QUOTES = [
    ('Posso afirmar a integridade, a responsabilidade e o compromisso que elas têm com cada criança.', 'Tabada Microni'),
    ('Esse acolhimento não tem preço e não encontrei em nenhum outro lugar.', 'Áurea Isabel Corradi de Oliveira'),
    ('Escola linda, organizada, funcionários super atenciosos.', 'Natalia Moura'),
]
TURMAS = [
    ('bercario', 'Berçário', 'até 1 ano', 'Acolhimento, sono e estímulos sensoriais'),
    ('infantil-1', 'Infantil 1', '1 ano', 'Primeiros passos, primeiras palavras'),
    ('infantil-2', 'Infantil 2', '2 anos', 'Linguagem, convivência e desfralde'),
    ('infantil-3', 'Infantil 3', '3 anos', 'Coordenação motora e curiosidade'),
    ('infantil-4', 'Infantil 4', '4 anos', 'Letras, números e expressão pela arte'),
    ('infantil-5', 'Infantil 5', '5 anos', 'Pré-alfabetização e preparação para o Fundamental'),
]
ATIVIDADES = ['Educação cristã', 'Musicalização', 'Inglês', 'Psicomotricidade', 'Natureza', 'Artes', 'Contação de histórias', 'Brincar livre']
DATAS = [('Festa das Nações', 'Culturas do mundo'), ('7 de Setembro', 'Civismo e história'), ('Dia das Crianças', 'Celebração'), ('Apresentações', 'Das turmas, para as famílias')]

s1, real1 = slide('hero-1', True, True)
s2, real2 = slide('hero-2')
s3, real3 = slide('hero-3')
HERO_SLIDES = [s1, s2] + ([s3] if real3 else [])      # a 3ª entra quando houver foto real
hero_cap = '' if (real1 and real2) else '<span class="tag-ilustrativa">Imagens ilustrativas</span>'
hero_dots = ''.join('<button type="button" role="tab" aria-label="Foto %d" aria-selected="%s"></button>' % (i + 1, 'true' if i == 0 else 'false') for i in range(len(HERO_SLIDES)))
if os.path.exists(os.path.join(ROOT, 'img', 'fotos', 'convite.webp')):
    INVITE_CLS, INVITE_ART = 'invite invite--photo', photo('convite', 'photo--169', reveal=False, sizes='100vw')
else:
    INVITE_CLS, INVITE_ART = 'invite', '<img class="invite-art" src="img/girafas.svg" alt="" width="200" height="311" loading="lazy">'
growth = ''.join(f'<li><a href="turmas.html#{k}">{GIR}<div><span class="age">{a}</span><h3>{n}</h3><p>{d}</p></div></a></li>' for k, n, a, d in TURMAS)
marquee_items = ''.join('<li>%s</li>' % a for a in ATIVIDADES)
qcar = ''.join(f'<figure class="{"is-active" if i == 0 else ""}"><blockquote>{q}</blockquote><figcaption><b>{n}</b>Avaliação no Google</figcaption></figure>' for i, (q, n) in enumerate(QUOTES))

home = f'''
<section class="hero">
  <div class="container hero-grid">
    <div class="hero-copy intro">
      <span class="eyebrow">Educação infantil cristã · Contagem/MG</span>
      <h1>Cuidar, ensinar e preparar <em>para a vida.</em></h1>
      <p class="lead">Do berçário ao Infantil 5, um lugar onde cada criança é conhecida pelo nome, cresce com valores e aprende brincando.</p>
      <div class="actions hero-actions"><a class="btn btn--primary" href="visita.html">Agendar uma visita</a><a class="btn btn--ghost" href="escola.html">Conheça nossa escola</a></div>
      <ul class="hero-proof">
        <li><a class="rating" href="depoimentos.html"><span class="stars" aria-hidden="true">★★★★★</span><b>4,9</b><span>82 avaliações no Google</span></a></li>
        <li><span class="spot" aria-hidden="true"></span>Integral das 6h40 às 18h40</li>
      </ul>
    </div>
    <div class="hero-collage">
      {SPOTS}
      <div class="slides" data-slides>{"".join(HERO_SLIDES)}{hero_cap}
        <div class="slides-dots" role="tablist" aria-label="Fotos">{hero_dots}</div>
      </div>
      {photo('hero-detalhe', 'photo--11', 'photo--round hero-inset', reveal=False, sizes='240px')}
      <a class="ring" href="visita.html" aria-label="Matrículas 2027: agende sua visita"><svg viewBox="0 0 120 120" aria-hidden="true"><defs><path id="ringPath" d="M60,60 m-45,0 a45,45 0 1,1 90,0 a45,45 0 1,1 -90,0"/></defs><text><textPath href="#ringPath">MATRÍCULAS 2027 · AGENDE SUA VISITA · </textPath></text></svg><img src="img/girafa.svg" alt="" width="24" height="41"></a>
    </div>
  </div>
</section>

<section class="section section--paper gigi-sec" aria-labelledby="quem-somos">
  <div class="container gigi-grid">
    <div class="gigi-fig" data-reveal><img class="gigi" src="img/gigi.svg" alt="Gigi, a girafa mascote do Girafinhas" width="260" height="340" loading="lazy"></div>
    <div class="gigi-say" data-reveal>
      <span class="eyebrow" id="quem-somos">Boas-vindas</span>
      <div class="bubble">
        <p class="bubble-hi" aria-hidden="true">Oi, eu sou a Gigi!</p>
        <h2 class="bubble-title">Seja muito bem-vindo ao <em>Girafinhas</em></h2>
        <p>Aqui as crianças são cuidadas com carinho, aprendem brincando e crescem com valores cristãos. Estamos num espaço novo, e a nossa história começou na casa das diretoras Déia e Rebeka. Vem conhecer, a gente vai adorar receber você e sua família!</p>
        <div class="actions"><a class="btn btn--primary" href="visita.html">Agendar uma visita</a><a class="link-arrow" href="escola.html">Conheça nossa história</a></div>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="dif">
  <div class="container">
    <div class="section-head section-head--row" data-reveal>
      <div class="stack stack--sm"><span class="eyebrow">Por que o Girafinhas</span><h2 id="dif">O que as famílias encontram <em>aqui</em></h2></div>
      <a class="link-arrow" href="visita.html">Agendar uma visita</a>
    </div>
    <ol class="features">
      <li data-reveal><h3>Educação cristã no dia a dia</h3><p>Histórias bíblicas, oração e valores vividos na rotina, com respeito e afeto.</p></li>
      <li data-reveal><h3>Uma turma para cada fase</h3><p>Do berçário ao Infantil 5, com turmas separadas por faixa etária.</p></li>
      <li data-reveal><h3>Integral das 6h40 às 18h40</h3><p>Refeições, descanso e atividades. Também há opção de meio período.</p></li>
      <li data-reveal><h3>Equipe preparada</h3><p>Treinamento em primeiros socorros conforme a Lei Lucas.</p></li>
      <li data-reveal><h3>Família sempre por perto</h3><p>Agenda, comunicados e rotina do dia no app Diário Escola.</p></li>
      <li data-reveal><h3>Espaço novo</h3><p>Desde agosto de 2026, em casa nova no Jardim Riacho das Pedras.</p></li>
    </ol>
  </div>
</section>

<section class="section section--navy" id="proposta" aria-labelledby="prop">
  <div class="container proposta-grid">
    <div class="proposta-aside" data-reveal>
      <span class="eyebrow">Proposta pedagógica</span>
      <h2 id="prop">Fé, afeto e desenvolvimento, <em>juntos.</em></h2>
      <p class="muted">Uma proposta por fases, em que a criança aprende brincando e cresce com valores.</p>
      {photo('proposta', 'photo--45', 'photo--arch', sizes='(max-width:1020px) 100vw, 420px')}
    </div>
    <div class="tabs" data-tabs role="tablist" aria-label="Proposta pedagógica" data-reveal>
      {tab(1, 'Metodologia', '<div class="tab-body"><h3>Aprender brincando, com valores</h3><p>Brincadeira, projetos e rotina caminham juntos para despertar a curiosidade.</p><ul class="ticks"><li><span><strong>Educação cristã:</strong> histórias bíblicas e valores vividos na rotina</span></li><li><span><strong>Projetos e brincadeiras</strong> que despertam a curiosidade</span></li><li><span><strong>Musicalização, inglês e artes</strong> desde cedo</span></li><li><span><strong>Preparação para o Fundamental</strong> no Infantil 5</span></li></ul></div>', True)}
      {tab(2, 'Cuidado e segurança', '<div class="tab-body"><h3>Atenção de perto, todos os dias</h3><p>Cada criança é acompanhada pelo nome, com a família por perto.</p><ul class="ticks"><li><span><strong>Turmas pequenas</strong> e adaptação no tempo de cada criança</span></li><li><span><strong>Equipe treinada</strong> em primeiros socorros (Lei Lucas)</span></li><li><span><strong>App Diário Escola:</strong> agenda, comunicados e rotina do dia</span></li></ul></div>')}
      {tab(3, 'Espaço e comunidade', '<div class="tab-body"><h3>Um espaço novo, pensado para a primeira infância</h3><p>Desde agosto de 2026, a escola funciona em casa nova, no Jardim Riacho das Pedras.</p><ul class="ticks"><li><span><strong>Salas novas</strong> e espaço de brincar</span></li><li><span><strong>Espaço para festas</strong> nos fins de semana e recessos</span></li><li><span><strong>Mural da escola</strong> com comunicados e eventos</span></li></ul><p><a class="link-arrow" href="festas.html">Espaço para festas</a></p></div>')}
    </div>
  </div>
</section>

<section class="section section--sand" id="turmas" aria-labelledby="tur">
  <div class="container">
    <div class="section-head section-head--row" data-reveal>
      <div class="stack stack--sm"><span class="eyebrow">Turmas</span><h2 id="tur">Uma turma para cada <em>fase</em></h2></div>
      <a class="link-arrow" href="turmas.html">Turmas e rotina</a>
    </div>
    <ul class="growth" data-reveal="grow">{growth}</ul>
    <p class="growth-note" data-reveal><span><strong>Integral</strong> das 6h40 às 18h40 · <strong>Meio período</strong> pela manhã ou à tarde</span><a class="link" href="visita.html">Consultar vagas para 2027</a></p>
  </div>
</section>

<section class="section" aria-labelledby="est">
  <div class="container mosaic">
    <div class="m-text" data-reveal>
      <div class="stack"><span class="eyebrow">Estrutura</span><h2 id="est">Um espaço novo, <em>pensado para eles</em></h2>
      <p class="muted">Ambientes claros, organizados e seguros para cada fase da primeira infância.</p></div>
      <ul class="spaces">
        <li><span>Salas novas</span><span>organizadas por turma</span></li>
        <li><span>Espaço de brincar</span><span>movimento e brincadeira</span></li>
        <li><span>Espaço para festas</span><span>fins de semana e recessos</span></li>
      </ul>
    </div>
    <div class="m-a">{photo('sala', 'photo--45', sizes='(max-width:1020px) 100vw, 56vw')}</div>
    <div class="m-b">{photo('bercario', 'photo--11', sizes='(max-width:1020px) 50vw, 24vw')}</div>
    <div class="m-c">{photo('patio', 'photo--23', sizes='(max-width:1020px) 50vw, 16vw')}</div>
  </div>
</section>

<section class="section section--tight" aria-labelledby="exp">
  <div class="container"><div class="section-head" data-reveal><span class="eyebrow">Experiências</span><h2 id="exp">Aprender brincando, <em>todos os dias</em></h2></div></div>
  <div class="marquee" aria-label="Atividades"><div class="marquee-track"><ul>{marquee_items}</ul><ul aria-hidden="true">{marquee_items}</ul></div></div>
  <div class="container">
    <ul class="dates">{''.join(f'<li data-reveal><small>{s}</small><b>{d}</b></li>' for d, s in DATAS)}</ul>
  </div>
</section>

<section class="section section--paper" aria-labelledby="voz">
  <div class="container voices">
    <div class="score" data-reveal>
      <span class="eyebrow" id="voz">Famílias Girafinhas</span>
      <span class="big">4,9</span>
      <span class="stars" aria-label="Nota 4,9 de 5">★★★★★</span>
      <p>Nota no Google, com 82 avaliações de famílias.</p>
      <a class="link-arrow" href="depoimentos.html">Ler depoimentos</a>
    </div>
    <div data-reveal>
      <div class="qcar" data-quotes aria-live="polite">{qcar}</div>
      <div class="qnav"><button type="button" data-q="prev" aria-label="Depoimento anterior">{I_PREV}</button><button type="button" data-q="next" aria-label="Próximo depoimento">{I_NEXT}</button><span class="count" data-qcount>1 / {len(QUOTES)}</span></div>
    </div>
  </div>
</section>

<section class="{INVITE_CLS}" aria-labelledby="conv">
  {INVITE_ART}
  {SPOTS}
  <div class="container" data-reveal>
    <span class="eyebrow">Matrículas 2027</span>
    <h2 id="conv">Venha conhecer o Girafinhas <em>de perto.</em></h2>
    <p>Agende uma visita presencial ou uma conversa on-line com a direção. A confirmação é feita pelo WhatsApp.</p>
    <div class="actions"><a class="btn btn--gold" href="visita.html">Agendar uma visita</a><a class="btn btn--ghost-light" href="{SABER}" target="_blank" rel="noopener">{I_WA}Quero saber mais</a></div>
  </div>
</section>

<section class="section" id="contato" aria-labelledby="loc">
  <div class="container visit-grid">
    <div class="stack" data-reveal>
      <span class="eyebrow">Localização e contato</span>
      <h2 id="loc">Onde <em>estamos</em></h2>
      <ul class="info">
        <li><small>Endereço</small><a href="{MAPS}" target="_blank" rel="noopener">{ENDERECO}<br>{BAIRRO}, {CIDADE}/{UF}</a></li>
        <li><small>Horário</small><span>Segunda a sexta, das 6h40 às 18h40</span></li>
        <li><small>WhatsApp</small><a href="{SABER}" target="_blank" rel="noopener">{FONE}</a></li>
        <li><small>E-mail</small><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><small>Instagram</small><a href="{INSTA}" target="_blank" rel="noopener">@colegiocristao.girafinhas</a></li>
      </ul>
      <div class="actions"><a class="btn btn--primary" href="{MAPS}" target="_blank" rel="noopener">Como chegar</a><a class="btn btn--ghost" href="visita.html">Agendar visita</a></div>
    </div>
    <div class="map" data-reveal="img"><div class="map-fallback"><a class="link-arrow" href="{MAPS}" target="_blank" rel="noopener">Abrir no Google Maps</a></div><iframe src="{MAP_EMBED}" title="Mapa: {NOME}, {ENDERECO}, {CIDADE}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</section>
'''
preload_hero = '<link rel="preload" as="image" href="img/%s.webp" imagesrcset="img/%s-sm.webp 800w, img/%s.webp %dw" imagesizes="(max-width:1020px) 92vw, 46vw" fetchpriority="high">\n' % (
    ('fotos/hero-1',) * 3 + (_size('img/fotos/hero-1.webp')[0],) if real1 else ('sorrindo',) * 3 + (_size('img/sorrindo.webp')[0],))
page('index.html', 'Colégio Cristão Girafinhas | Educação infantil em Contagem/MG',
     'Educação infantil cristã em Contagem (MG): berçário ao Infantil 5, integral das 6h40 às 18h40, no Jardim Riacho das Pedras. Matrículas 2027 abertas.',
     home, preload=preload_hero)

# ================================================================== A ESCOLA
escola = page_head('A escola', 'Nossa história', 'Uma história que começou <em>em casa.</em>',
                   'Uma escola conduzida de perto pelas diretoras Déia e Rebeka, desde o primeiro dia.',
                   photo('escola', 'photo--45', 'photo--arch', reveal=False, priority=True, lazy=False, sizes='(max-width:1020px) 100vw, 40vw')) + f'''
<section class="section section--paper">
  <div class="container story">
    <div data-reveal><span class="eyebrow">Desde o começo</span></div>
    <div class="prose" data-reveal>
      <p>O Girafinhas nasceu na casa das diretoras <strong>Déia e Rebeka</strong>, que abriram as portas para cuidar das crianças do bairro como cuidariam das suas.</p>
      <p>A indicação de família para família fez a escola crescer: vieram novas turmas, do berçário ao Infantil 5, o período integral e uma equipe escolhida com o mesmo cuidado.</p>
      <p>Em agosto de 2026, o Girafinhas ganhou um <strong>espaço novo</strong> no Jardim Riacho das Pedras. E o nome cresceu junto: o Centro de Educação Infantil Girafinhas agora é <strong>Colégio Cristão Girafinhas</strong>.</p>
    </div>
    <aside data-reveal><p>“Cuidar das crianças do bairro como cuidariam das suas.”</p><span class="small muted">O propósito que deu origem à escola</span></aside>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head" data-reveal><span class="eyebrow">Trajetória</span><h2>Da sala de casa ao <em>novo espaço</em></h2></div>
    <ol class="timeline">
      <li data-reveal><small>O começo</small><h3>Na casa das diretoras</h3><p>Poucas crianças, rotina de família e muito colo.</p></li>
      <li data-reveal><small>Crescimento</small><h3>Uma família por vez</h3><p>Novas turmas, período integral e equipe ampliada.</p></li>
      <li data-reveal><small>Agosto de 2026</small><h3>Um novo capítulo</h3><p>Espaço próprio, planejado para a primeira infância.</p></li>
    </ol>
  </div>
</section>

<section class="section section--sand">
  <div class="container">
    <div class="section-head" data-reveal><span class="eyebrow">Direção</span><h2>Quem conduz <em>a escola</em></h2><p class="muted">A direção acompanha de perto cada turma, cada família e cada criança.</p></div>
    <div class="directors">
      <article class="director" data-reveal><span class="mono" aria-hidden="true">D</span><div><h3>Déia</h3><p>Diretora e fundadora do Girafinhas.</p></div></article>
      <article class="director" data-reveal><span class="mono" aria-hidden="true">R</span><div><h3>Rebeka</h3><p>Diretora e fundadora do Girafinhas.</p></div></article>
    </div>
  </div>
</section>

<section class="section section--navy">
  <div class="container">
    <div class="section-head" data-reveal><span class="eyebrow">Valores</span><h2>O que guia <em>cada decisão</em></h2></div>
    <ul class="values" data-reveal>
      <li><b>Fé</b><span>Amor, respeito e gratidão vividos na rotina.</span></li>
      <li><b>Acolhimento</b><span>Cada criança conhecida pelo nome.</span></li>
      <li><b>Desenvolvimento</b><span>Proposta por fases, do berçário ao Infantil 5.</span></li>
      <li><b>Segurança</b><span>Equipe preparada e ambiente cuidado.</span></li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="container"><figure class="verse" data-reveal><blockquote>“Ensina a criança no caminho em que deve andar, e, ainda quando for velho, não se desviará dele.”</blockquote><cite>Provérbios 22:6</cite></figure></div>
</section>
''' + cta('Conheça a escola pessoalmente', 'Visita presencial ou reunião on-line com a direção.')
page('escola.html', 'Nossa história | Colégio Cristão Girafinhas, Contagem',
     'A história do Colégio Cristão Girafinhas: da casa das diretoras Déia e Rebeka ao novo espaço no Jardim Riacho das Pedras, em Contagem (MG).',
     escola, crumb='A escola')

# ================================================================== TURMAS
DET = {
 'bercario': ('Acolhimento, vínculo e estímulos sensoriais, no ritmo de cada bebê.',
   ['Vínculo seguro com as educadoras', 'Estímulos com sons, texturas e cores', 'Movimentos: rolar, sentar, engatinhar'],
   ['Sono e alimentação no ritmo do bebê', 'Colo, cuidado e higiene com atenção individual', 'Rotina registrada para a família no app']),
 'infantil-1': ('Primeiros passos, primeiras palavras e muita descoberta.',
   ['Andar, explorar e descobrir o espaço', 'Primeiras palavras e gestos', 'Brincar ao lado dos colegas'],
   ['Músicas, histórias e brincadeiras sensoriais', 'Pequenas conquistas de autonomia', 'Cuidado próximo na alimentação e no descanso']),
 'infantil-2': ('Linguagem, convivência e desfralde, em parceria com a família.',
   ['Ampliação do vocabulário', 'Convivência e partilha', 'Autonomia no desfralde, junto com a família'],
   ['Roda de conversa e histórias', 'Brincadeiras de movimento', 'Primeiras experiências com arte']),
 'infantil-3': ('Coordenação motora, imaginação e curiosidade.',
   ['Coordenação motora ampla e fina', 'Faz de conta e imaginação', 'Combinados de convivência'],
   ['Projetos que partem da curiosidade', 'Artes, música e movimento', 'Contação de histórias']),
 'infantil-4': ('Letras, números e expressão pela arte.',
   ['Contato com letras e números', 'Expressão oral e pela arte', 'Trabalho em grupo'],
   ['Projetos e investigações', 'Musicalização e inglês', 'Brincar e se movimentar']),
 'infantil-5': ('Pré-alfabetização e preparação para o Ensino Fundamental.',
   ['Pré-alfabetização', 'Raciocínio lógico e matemático', 'Autonomia e responsabilidade'],
   ['Projetos e registros', 'Rotina que prepara para o Fundamental', 'Valores cristãos no convívio']),
}
blocks = ''
for i, (k, n, a, _) in enumerate(TURMAS):
    foco, dev, dia = DET[k]
    li = lambda xs: ''.join('<li>%s</li>' % x for x in xs)
    blocks += f'''<article class="turma" id="{k}">
      <div class="turma-id" data-reveal><span class="num" aria-hidden="true">{i+1:02d}</span><h2>{n}</h2><span class="pill">{a}</span></div>
      <div class="turma-body" data-reveal><p class="focus">{foco}</p>
        <div><h3>Desenvolvimento</h3><ul class="ticks">{li(dev)}</ul></div>
        <div><h3>No dia a dia</h3><ul class="ticks">{li(dia)}</ul></div>
      </div>
    </article>'''
chips = ''.join('<a class="chip" href="#%s">%s</a>' % (k, n) for k, n, _, _ in TURMAS) + '<a class="chip" href="#rotina">Rotina</a><a class="chip" href="#atividades">Atividades</a>'
turmas = page_head('Turmas', 'Turmas e rotina', 'Uma turma para <em>cada fase.</em>',
                   'Turmas organizadas por faixa etária, do berçário ao Infantil 5, com período integral ou meio período.',
                   photo('turmas', 'photo--45', 'photo--arch', reveal=False, priority=True, lazy=False, sizes='(max-width:1020px) 100vw, 40vw')) + f'''
<nav class="subnav" aria-label="Turmas"><div class="container"><div class="chips" data-subnav>{chips}</div></div></nav>
<section class="section section--paper section--none">
  <div class="container">{blocks}</div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head" data-reveal><span class="eyebrow">Períodos</span><h2>Integral ou <em>meio período</em></h2></div>
    <div class="periods">
      <div class="period" data-reveal><span class="eyebrow">Integral</span><b>6h40 às 18h40</b><p class="muted">Refeições, descanso e atividades ao longo do dia.</p></div>
      <div class="period" data-reveal><span class="eyebrow">Meio período</span><b>Manhã ou tarde</b><p class="muted">Conforme a disponibilidade de vagas.</p></div>
    </div>
  </div>
</section>

<section class="section section--sand" id="rotina">
  <div class="container">
    <div class="section-head" data-reveal><span class="eyebrow">Rotina</span><h2>Um dia no <em>Girafinhas</em></h2><p class="muted">Uma rotina previsível dá segurança à criança.</p></div>
    <ol class="routine" data-reveal>
      <li><b>Acolhida</b><span>Chegada, roda de conversa e oração</span></li>
      <li><b>Lanche</b><span>Comer junto e aprender hábitos</span></li>
      <li><b>Atividades</b><span>Projetos, arte e música</span></li>
      <li><b>Almoço</b><span>Com acompanhamento da equipe</span></li>
      <li><b>Descanso</b><span>Sono e tranquilidade</span></li>
      <li><b>Brincar</b><span>Movimento até a saída</span></li>
    </ol>
  </div>
</section>

<section class="section" id="atividades">
  <div class="container split">
    <div class="stack" data-reveal>
      <span class="eyebrow">Atividades</span><h2>Aprender <em>brincando</em></h2>
      <ul class="tags">{''.join('<li>%s</li>' % a for a in ATIVIDADES)}</ul>
      <p class="muted small">Datas especiais ao longo do ano: Festa das Nações, 7 de Setembro, Dia das Crianças e apresentações das turmas.</p>
    </div>
    {photo('patio', 'photo--43', sizes='(max-width:1020px) 100vw, 50vw')}
  </div>
</section>
''' + cta('Encontre a turma do seu filho', 'Agende uma visita e conheça a rotina de perto.')
page('turmas.html', 'Turmas e rotina | Berçário ao Infantil 5 em Contagem | Girafinhas',
     'Berçário, Infantil 1, 2, 3, 4 e 5 no Colégio Cristão Girafinhas, em Contagem: desenvolvimento por fase, rotina do dia e período integral das 6h40 às 18h40.',
     turmas, crumb='Turmas')

# ================================================================== DEPOIMENTOS
REVIEWS = [
    ('Conheço de perto o trabalho da Déia e da Rebeka e posso afirmar a integridade, responsabilidade e o compromisso que elas têm com cada criança. O Colégio Girafinhas é referência em educação infantil, com um ambiente seguro, acolhedor e profissionais realmente preparados.', 'Tabada Microni'),
    ('Gente, esse acolhimento não tem preço e não encontrei em nenhum outro lugar!', 'Áurea Isabel Corradi de Oliveira'),
    ('Escola linda, organizada, funcionários super atenciosos.', 'Natalia Moura'),
]
reviews = ''.join(f'<figure class="review" data-reveal><span class="stars" aria-label="5 estrelas">★★★★★</span><blockquote>“{q}”</blockquote><figcaption><b>{n}</b>Avaliação no Google</figcaption></figure>' for q, n in REVIEWS)
depo = page_head('Depoimentos', 'Depoimentos', 'O que dizem <em>as famílias.</em>',
                 'Palavras de quem confia o cuidado dos filhos ao Girafinhas.') + f'''
<section class="section section--flush">
  <div class="container">
    <div class="score-band" data-reveal><span class="big">4,9</span><div><span class="stars" aria-hidden="true">★★★★★</span><p>Nota no Google, com 82 avaliações de famílias.</p></div><a class="link-arrow" href="{MAPS}" target="_blank" rel="noopener">Ver no Google</a></div>
    <div class="reviews">{reviews}</div>
  </div>
</section>

<section class="section section--sand">
  <div class="container split split--top">
    <div class="stack" data-reveal><span class="eyebrow">Sua família</span><h2>Deixe o seu <em>depoimento</em></h2><p class="muted">O texto é enviado à coordenação pelo WhatsApp e, depois de aprovado, pode entrar nesta página.</p></div>
    <form class="form form-card" id="depForm" novalidate data-reveal>
      <div class="fields">
        <div class="field"><label for="dNome">Seu nome</label><input id="dNome" maxlength="60" autocomplete="name" required></div>
        <div class="field"><label for="dRel">Você é</label><select id="dRel"><option>Mãe de aluno</option><option>Pai de aluno</option><option>Avó ou avô de aluno</option><option>Responsável por aluno</option><option>Ex-aluno ou família antiga</option></select></div>
        <div class="field field--full"><span class="field-label" id="notaLbl">Nota</span><div class="rate" id="dNota" role="radiogroup" aria-labelledby="notaLbl"></div></div>
        <div class="field field--full"><label for="dTexto">Depoimento</label><textarea id="dTexto" maxlength="600" required placeholder="O que você mais gosta no Girafinhas?"></textarea></div>
      </div>
      <div class="form-foot"><button class="btn btn--primary" type="submit">{I_WA}Enviar pelo WhatsApp</button><p class="msg" id="depMsg" role="status"></p></div>
    </form>
  </div>
</section>
''' + cta('Veja de perto o que as famílias vivem', 'Agende uma visita presencial ou uma reunião on-line.')
depo = depo.replace('<span class="field-label" id="notaLbl">Nota</span>', '<span class="field-label" id="notaLbl">Nota</span>')
page('depoimentos.html', 'Depoimentos de famílias | Colégio Cristão Girafinhas',
     'O que as famílias dizem sobre o Colégio Cristão Girafinhas, escola de educação infantil em Contagem (MG). Nota 4,9 no Google, com 82 avaliações.',
     depo, crumb='Depoimentos')

# ================================================================== MURAL
mural = page_head('Mural', 'Mural da escola', 'Comunicados <em>e eventos.</em>',
                  'Avisos e datas importantes publicados pela direção.') + '''
<section class="section section--flush">
  <div class="container">
    <div class="board-tools">
      <div class="chips" role="group" aria-label="Filtrar">
        <button class="chip" type="button" data-filter="todos" aria-pressed="true">Todos</button>
        <button class="chip" type="button" data-filter="evento" aria-pressed="false">Eventos</button>
        <button class="chip" type="button" data-filter="comunicado" aria-pressed="false">Comunicados</button>
      </div>
      <p class="small muted">Famílias de alunos também recebem tudo pelo <a class="link" href="pais.html">app Diário Escola</a>.</p>
    </div>
    <div id="board"><p class="empty">Ainda não há comunicados publicados.</p></div>
  </div>
</section>
''' + cta('Quer conhecer a escola?', 'Agende uma visita presencial ou uma reunião on-line.')
page('mural.html', 'Mural: comunicados e eventos | Colégio Cristão Girafinhas',
     'Comunicados, eventos e datas importantes do Colégio Cristão Girafinhas, escola de educação infantil em Contagem (MG).',
     mural, crumb='Mural', scripts='<script src="mural.js?v=%s" defer></script>\n' % V)

# ================================================================== FESTAS
festas = page_head('Espaço para festas', 'Espaço Girafinhas', 'Um espaço para <em>celebrar.</em>',
                   'Aniversários e datas especiais num espaço seguro, grande e aconchegante, nos fins de semana e recessos.',
                   photo('festas', 'photo--45', 'photo--arch', reveal=False, priority=True, lazy=False, sizes='(max-width:1020px) 100vw, 40vw')) + f'''
<section class="section section--paper">
  <div class="container split split--top">
    <div class="stack" data-reveal><span class="eyebrow">Como funciona</span><h2>O mesmo cuidado do dia a dia, <em>para a sua festa</em></h2></div>
    <div class="stack" data-reveal>
      <p class="lead">Nos <strong>fins de semana</strong> e nos <strong>períodos de recesso escolar</strong>, o espaço da escola é cedido para o aniversário do seu filho e outras datas especiais, com <strong>preços promocionais</strong>.</p>
      <ul class="ticks">
        <li><span><strong>Seguro e conhecido:</strong> o mesmo cuidado do dia a dia da escola</span></li>
        <li><span><strong>Grande e aconchegante,</strong> pensado para crianças</span></li>
        <li><span><strong>Datas e valores</strong> combinados diretamente com a equipe</span></li>
      </ul>
      <div class="actions"><a class="btn btn--wa" href="{FESTAS}" target="_blank" rel="noopener">{I_WA}Consultar datas</a></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head" data-reveal><span class="eyebrow">Possibilidades</span><h2>Para quais <em>momentos</em></h2></div>
    <ol class="features">
      <li data-reveal><h3>Aniversários infantis</h3><p>Um lugar pensado para crianças, com espaço para brincar e celebrar.</p></li>
      <li data-reveal><h3>Datas especiais</h3><p>Encontros de família e comemorações em um ambiente acolhedor.</p></li>
      <li data-reveal><h3>Fins de semana e recessos</h3><p>Disponível fora do horário escolar, conforme a agenda da escola.</p></li>
    </ol>
  </div>
</section>

<section class="section section--navy">
  <div class="container">
    <div class="section-head" data-reveal><span class="eyebrow">Passo a passo</span><h2>Do contato <em>à festa</em></h2></div>
    <ol class="how" data-reveal>
      <li><b>Consulte a data</b><span>Fale com a equipe pelo WhatsApp e veja a disponibilidade.</span></li>
      <li><b>Combine os detalhes</b><span>Valores promocionais e horários acertados diretamente com a escola.</span></li>
      <li><b>Celebre</b><span>Aproveite o dia num espaço seguro, grande e aconchegante.</span></li>
    </ol>
  </div>
</section>
''' + cta('Vamos reservar a sua data?', 'Converse com a equipe e consulte a disponibilidade.', primary=(FESTAS, 'Consultar datas'), wa_label='Agendar visita à escola', wa_link='visita.html')
festas = festas.replace(f'<a class="btn btn--gold" href="{FESTAS}">', f'<a class="btn btn--gold" href="{FESTAS}" target="_blank" rel="noopener">').replace(
    '<a class="btn btn--ghost-light" href="visita.html" target="_blank" rel="noopener">' + I_WA, '<a class="btn btn--ghost-light" href="visita.html">')
page('festas.html', 'Espaço para festas e aniversários em Contagem | Girafinhas',
     'Espaço Girafinhas em Contagem (MG): cedido para aniversários infantis e datas especiais nos fins de semana e recessos, com preços promocionais.',
     festas, crumb='Espaço para festas')

# ================================================================== DÚVIDAS
FAQ = [
 ('matricula', 'Matrícula e visita', [
   ('As matrículas para 2027 já estão abertas?', 'Sim. Agende uma visita para conhecer a escola e conversar sobre a vaga do seu filho.'),
   ('Como agendo uma visita?', 'Pela página <a class="link" href="visita.html">Agendar visita</a>: escolha o formato, o dia e o horário. O pedido abre pronto no WhatsApp da escola e a coordenação confirma com você.'),
   ('Posso conversar com a direção sem ir até a escola?', 'Sim. Ao agendar, escolha "Reunião on-line": o link da videochamada já vai na mensagem para a escola.'),
   ('Quanto custa a mensalidade?', 'Os valores são apresentados na visita, junto com a proposta pedagógica e as opções de período.')]),
 ('turmas', 'Turmas e horários', [
   ('Quais idades a escola atende?', 'Do berçário ao Infantil 5, com turmas separadas por faixa etária. Na visita, a direção explica a idade de entrada em cada turma.'),
   ('Qual é o horário de funcionamento?', 'O período integral é das 6h40 às 18h40, de segunda a sexta. Também há opção de meio período, conforme a disponibilidade de vagas.'),
   ('Onde fica a escola?', f'Na {ENDERECO}, {BAIRRO}, em {CIDADE}/{UF}. <a class="link" href="{MAPS}" target="_blank" rel="noopener">Ver rotas</a>.')]),
 ('cuidado', 'Rotina e cuidado', [
   ('Como funciona a adaptação?', 'A adaptação é feita aos poucos e em conversa com a família, respeitando o tempo de cada criança.'),
   ('A equipe está preparada para emergências?', 'Sim. A equipe passou pelo treinamento de primeiros socorros previsto na Lei Lucas.'),
   ('A proposta é cristã?', 'Sim. Histórias bíblicas, oração e valores como amor, respeito e gratidão fazem parte da rotina.')]),
 ('familia', 'Família e comunicação', [
   ('Como acompanho o dia do meu filho?', 'Pelo app Diário Escola Pais: agenda, comunicados, rotina do dia e financeiro. Veja a <a class="link" href="pais.html">Área da família</a>.'),
   ('Não recebi o código de acesso do app. E agora?', f'Peça o código à secretaria pelo <a class="link" href="{CODIGO}" target="_blank" rel="noopener">WhatsApp</a>.')]),
 ('festas', 'Espaço para festas', [
   ('O espaço pode ser usado para festas?', 'Sim. Nos fins de semana e recessos, o espaço é cedido para aniversários e datas especiais, com preços promocionais. <a class="link" href="festas.html">Saiba mais</a>.')]),
]
import re
faq_groups = ''.join(f'''<div class="faq-group" data-group="{k}"><h2>{t}</h2><div class="acc">{''.join('<details><summary>%s</summary><p>%s</p></details>' % qa for qa in qs)}</div></div>''' for k, t, qs in FAQ)
faq_chips = '<button class="chip" type="button" data-faq="todos" aria-pressed="true">Todas</button>' + ''.join(f'<button class="chip" type="button" data-faq="{k}" aria-pressed="false">{t}</button>' for k, t, _ in FAQ)
faq_ld = {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for _, _, qs in FAQ for q, a in qs]}
duv = page_head('Dúvidas', 'Dúvidas frequentes', 'Perguntas <em>frequentes.</em>',
                'Respostas rápidas sobre matrícula, turmas, rotina e comunicação com a família.') + f'''
<section class="section section--flush">
  <div class="container">
    <div class="chips faq-chips" role="group" aria-label="Categorias" data-reveal>{faq_chips}</div>
    <div class="faq-layout">
      <div data-reveal>{faq_groups}</div>
      <aside class="help-card" aria-label="Contato" data-reveal>
        <h2>Ficou alguma dúvida?</h2>
        <p>A equipe responde pelo WhatsApp em horário escolar.</p>
        <ul class="info">
          <li><small>WhatsApp</small><a href="https://wa.me/{WA}" target="_blank" rel="noopener">{FONE}</a></li>
          <li><small>E-mail</small><span>{EMAIL}</span><button class="copy-btn" type="button" data-copy="{EMAIL}">Copiar e-mail</button></li>
          <li><small>Endereço</small><a href="{MAPS}" target="_blank" rel="noopener">{ENDERECO} · {BAIRRO} · {CIDADE}/{UF}</a></li>
        </ul>
        <a class="btn btn--gold btn--block" href="{DUVIDA}" target="_blank" rel="noopener">{I_WA}Enviar uma dúvida</a>
      </aside>
    </div>
  </div>
</section>
''' + cta('A melhor resposta é conhecer de perto', 'Agende uma visita presencial ou uma reunião on-line.')
page('duvidas.html', 'Dúvidas frequentes | Colégio Cristão Girafinhas, Contagem',
     'Perguntas frequentes sobre matrícula, turmas, horários, adaptação e app da família no Colégio Cristão Girafinhas, em Contagem (MG). WhatsApp (31) 4112-3690.',
     duv, crumb='Dúvidas', ld_extra=faq_ld)

# ================================================================== ÁREA DA FAMÍLIA
pais = page_head('Área da família', 'Área da família', 'Acompanhe tudo <em>pelo app.</em>',
                 'Agenda, comunicados, rotina e financeiro do seu filho no app Diário Escola Pais.') + f'''
<section class="section section--flush">
  <div class="container app-panel">
    <div class="stack" data-reveal>
      <h2 class="h-sm">Primeiro acesso em <em>3 passos</em></h2>
      <ol class="steps">
        <li><div><b>Abra o Diário Escola</b><span>Use o link oficial ao lado ou busque por “Diário Escola Pais” na loja de aplicativos.</span></div></li>
        <li><div><b>Faça o primeiro acesso</b><span>Toque em “Primeiro acesso” e informe seu e-mail e o código enviado pela escola.</span></div></li>
        <li><div><b>Crie sua senha</b><span>Pronto: é só entrar e acompanhar o dia a dia do seu filho.</span></div></li>
      </ol>
    </div>
    <aside class="app-card" data-reveal>
      <span class="app-icon">{I_BOOK}</span>
      <h2>Diário Escola Pais</h2>
      <p class="muted">O canal oficial entre a escola e as famílias.</p>
      <a class="btn btn--primary btn--block" href="{APP}" target="_blank" rel="noopener">Acessar o Diário Escola</a>
      <p class="small muted">Abre a página oficial do app.</p>
      <hr>
      <p class="small">Não recebeu o código de acesso?</p>
      <a class="btn btn--ghost btn--block" href="{CODIGO}" target="_blank" rel="noopener">{I_WA}Pedir código à secretaria</a>
    </aside>
  </div>
</section>
<section class="section section--sand">
  <div class="container">
    <div class="section-head" data-reveal><span class="eyebrow">No app</span><h2>O que você <em>acompanha</em></h2></div>
    <ul class="features-mini" data-reveal>
      <li><b>Agenda</b><span>Datas e lembretes da turma.</span></li>
      <li><b>Comunicados</b><span>Avisos da direção e da coordenação.</span></li>
      <li><b>Rotina do dia</b><span>Como foi o dia do seu filho.</span></li>
      <li><b>Financeiro</b><span>Informações de mensalidade.</span></li>
    </ul>
  </div>
</section>
'''
page('pais.html', 'Área da família: app Diário Escola | Colégio Cristão Girafinhas',
     'Famílias Girafinhas: acesse o app Diário Escola Pais para acompanhar agenda, comunicados, rotina e financeiro do seu filho. Peça o código à secretaria.',
     pais, crumb='Área da família')

# ================================================================== AGENDAR VISITA
idades = ['Berçário (até 1 ano)', '1 ano', '2 anos', '3 anos', '4 anos', '5 anos', 'Ainda vai nascer']
origens = ['Indicação de outra família', 'Instagram', 'Google', 'Passei na frente da escola', 'Outro']
opts = lambda xs: '<option value="" selected disabled>Selecione</option>' + ''.join('<option>%s</option>' % x for x in xs)
visita = page_head('Agendar visita', 'Matrículas 2027', 'Venha conhecer <em>a escola.</em>',
                   'Escolha entre visita presencial ou reunião on-line com a direção. Leva menos de um minuto.') + f'''
<section class="section section--flush">
  <div class="container book">
    <aside class="book-aside" data-reveal>
      {photo('visita', 'photo--43', reveal=False, sizes='(max-width:1020px) 100vw, 40vw')}
      <h2 class="h-sm">Na visita, você vai</h2>
      <ul class="ticks">
        <li><span>Conhecer as salas, o espaço de brincar e a rotina das turmas</span></li>
        <li><span>Entender a proposta pedagógica e os valores da escola</span></li>
        <li><span>Tirar dúvidas sobre vagas, horários e investimento</span></li>
        <li><span><strong>Reunião on-line:</strong> o link da videochamada já vai na mensagem</span></li>
      </ul>
      <p class="small muted">Nenhum horário serve? <a class="link" href="{OUTRO_HORARIO}" target="_blank" rel="noopener">Combine pelo WhatsApp</a>.</p>
    </aside>
    <div class="form-card" data-reveal>
      <form class="form" id="bookForm" novalidate>
        <div class="form-step">
          <span class="step-label"><i>1</i>Formato</span>
          <div class="modes" role="radiogroup" aria-label="Formato">
            <label class="mode"><input type="radio" name="bModo" value="presencial" checked><span><b>Visita presencial</b><small>Conheça a escola pessoalmente</small></span></label>
            <label class="mode"><input type="radio" name="bModo" value="online"><span><b>Reunião on-line</b><small>Converse com a direção por vídeo</small></span></label>
          </div>
        </div>
        <div class="form-step"><span class="step-label"><i>2</i>Dia</span><div class="days" id="days" role="group" aria-label="Dias disponíveis"></div></div>
        <div class="form-step"><span class="step-label"><i>3</i>Horário</span><div class="slots" id="slots" role="group" aria-label="Horários"></div></div>
        <div class="form-step">
          <span class="step-label"><i>4</i>Seus dados</span>
          <div class="fields">
            <div class="field"><label for="bNome">Seu nome</label><input id="bNome" maxlength="80" autocomplete="name" required></div>
            <div class="field"><label for="bFone">WhatsApp</label><input id="bFone" maxlength="20" inputmode="tel" autocomplete="tel" placeholder="(31) 9 0000-0000" required></div>
            <div class="field"><label for="bCrianca">Nome da criança</label><input id="bCrianca" maxlength="80" autocomplete="off" required></div>
            <div class="field"><label for="bIdade">Idade da criança</label><select id="bIdade" required>{opts(idades)}</select></div>
            <div class="field field--full"><label for="bOrigem">Como conheceu o Girafinhas?</label><select id="bOrigem" required>{opts(origens)}</select></div>
            <div class="field field--full"><label for="bObs">Observações (opcional)</label><textarea id="bObs" maxlength="500"></textarea></div>
          </div>
        </div>
        <div class="form-foot"><button class="btn btn--primary" id="bookBtn" type="submit" disabled>{I_WA}Enviar pelo WhatsApp</button><p class="msg" id="bookMsg" role="status">Escolha um dia e um horário.</p></div>
      </form>
      <div class="done" id="bookDone" hidden></div>
    </div>
  </div>
</section>
'''
page('visita.html', 'Agendar visita | Matrículas 2027 | Colégio Cristão Girafinhas',
     'Agende uma visita presencial ou uma reunião on-line com a direção do Colégio Cristão Girafinhas, em Contagem (MG). Matrículas 2027 abertas.',
     visita, crumb='Agendar visita', body_class='no-bar')

# ================================================================== 404
nf = f'''<section class="page-head" style="min-height:60vh;display:grid;align-items:center">{SPOTS}
  <div class="container intro"><img class="gigi gigi--sm" src="img/gigi.svg" alt="" width="130" height="170"><span class="eyebrow">Página não encontrada</span><h1>Ops, essa página <em>não existe.</em></h1>
  <p class="lead">O endereço pode ter mudado. Que tal começar pelo início?</p>
  <div class="actions"><a class="btn btn--primary" href="index.html">Ir para o início</a><a class="btn btn--ghost" href="visita.html">Agendar visita</a></div></div>
</section>'''
page('404.html', 'Página não encontrada | Colégio Cristão Girafinhas', 'Página não encontrada.', nf, crumb='404')

# ================================================================== SEO: sitemap e robots
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    '  <url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n' % (u, HOJE, p) for u, p in PAGES) + '</urlset>\n'
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sm)
open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8').write('User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n' % SITE)

print('%d páginas geradas em %s' % (len(PAGES) + 1, ROOT))
