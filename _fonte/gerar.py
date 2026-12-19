#!/usr/bin/env python3
"""Gera as 9 páginas do site a partir de um modelo único.
Uso: python3 _fonte/gerar.py   (rodar na raiz do repositório)
"""
import os, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = '43'  # versão dos arquivos estáticos (cache)

WA = '553141123690'
def wa(text): return 'https://wa.me/%s?text=%s' % (WA, urllib.parse.quote(text))
SABER = wa("Olá, equipe Girafinhas! 🦒\nQuero *saber mais* sobre a escola para o meu filho(a).\n\nGostaria de informações sobre turmas, horários e valores. Obrigado(a)!")
FESTAS = wa("Olá, equipe Girafinhas! 🦒\nGostaria de informações sobre o *Espaço Girafinhas para festas e aniversários*.")
CODIGO = wa("Olá, equipe Girafinhas! 🦒\nSou responsável por aluno(a) e preciso do *código de acesso* do app Diário Escola Pais.\n\nNome do aluno(a): ")
OUTRO_HORARIO = wa("Olá, equipe Girafinhas! 🦒\nGostaria de combinar um horário de visita diferente dos disponíveis no site.")
VITRINE = 'https://wa.me/5581992702353?text=' + urllib.parse.quote("Olá! Vi o site do Colégio Girafinhas e quero um site também.")
MAPS = 'https://www.google.com/maps/search/?api=1&query=Av.%20Riacho%20das%20Pedras%2C%20568%20-%20Jardim%20Riacho%20das%20Pedras%2C%20Contagem%20-%20MG%2C%2032241-320'
INSTA = 'https://www.instagram.com/colegiocristao.girafinhas/'
APP = 'https://app.diarioescola.com.br/fundamental/pais/'
EMAIL = 'girafinhas.coordenacao@gmail.com'

ICON_WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.2c0-.1-.2-.2-.5-.3z"/></svg>'
ICON_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M10.5 18.5h3"/></svg>'
CHEV = '<svg class="chev" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'

NAV = [('escola.html', 'A escola'), ('turmas.html', 'Turmas'), ('depoimentos.html', 'Depoimentos'),
       ('mural.html', 'Mural'), ('duvidas.html', 'Dúvidas')]

def img(name, alt, cls='media--landscape', lazy=True, sizes='(max-width:820px) 100vw, 50vw', priority=False):
    attrs = ' loading="lazy"' if lazy else (' fetchpriority="high"' if priority else '')
    return ('<figure class="media %s"><img src="img/%s.webp" srcset="img/%s-sm.webp 700w, img/%s.webp 1400w" '
            'sizes="%s" alt="%s" decoding="async"%s><figcaption>Imagem ilustrativa</figcaption></figure>'
            % (cls, name, name, name, sizes, alt, attrs))

def header(cur):
    links = ''.join('<li><a href="%s"%s>%s</a></li>' % (u, ' aria-current="page"' if u == cur else '', t) for u, t in NAV)
    fam = ' aria-current="page"' if cur == 'pais.html' else ''
    return '''<header class="site-header">
  <div class="container">
    <a class="brand" href="index.html" aria-label="Colégio Cristão Girafinhas, página inicial"><img src="img/logo.svg" alt="Colégio Cristão Girafinhas" width="79" height="42"></a>
    <button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav" aria-label="Principal">
      <ul class="nav-links">%s</ul>
      <a class="nav-family" href="pais.html"%s>%sÁrea da família</a>
      <a class="btn btn--primary" href="visita.html">Agendar visita</a>
    </nav>
  </div>
</header>''' % (links, fam, ICON_PHONE)

FOOTER = '''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="img/logo.svg" alt="Colégio Cristão Girafinhas" width="90" height="48" loading="lazy">
        <p>Educação infantil cristã em Contagem (MG), do berçário ao Infantil 5.</p>
      </div>
      <div><h4>A escola</h4><ul><li><a href="escola.html">Nossa história</a></li><li><a href="turmas.html">Turmas e rotina</a></li><li><a href="festas.html">Espaço para festas</a></li><li><a href="mural.html">Mural</a></li></ul></div>
      <div><h4>Famílias</h4><ul><li><a href="visita.html">Agendar visita</a></li><li><a href="pais.html">Área da família</a></li><li><a href="depoimentos.html">Depoimentos</a></li><li><a href="duvidas.html">Dúvidas frequentes</a></li></ul></div>
      <div><h4>Contato</h4><ul>
        <li><a href="%s" target="_blank" rel="noopener">Av. Riacho das Pedras, 568<br>Jardim Riacho das Pedras, Contagem</a></li>
        <li><a href="https://wa.me/%s" target="_blank" rel="noopener">WhatsApp (31) 4112-3690</a></li>
        <li><a href="mailto:%s">%s</a></li>
        <li><a href="%s" target="_blank" rel="noopener">Instagram @colegiocristao.girafinhas</a></li>
      </ul></div>
    </div>
    <div class="footer-legal"><span>© 2026 Colégio Cristão Girafinhas</span><a class="credit" href="%s" target="_blank" rel="noopener">Site por <b>Vitrine Viva</b></a></div>
  </div>
</footer>''' % (MAPS, WA, EMAIL, EMAIL, INSTA, VITRINE)

MOBILE_BAR = '<div class="mobile-bar" aria-label="Ações rápidas"><a class="btn btn--wa" href="%s" target="_blank" rel="noopener">%sQuero saber mais</a><a class="btn btn--primary" href="visita.html">Agendar visita</a></div>' % (SABER, ICON_WA)

JSONLD = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Preschool","name":"Colégio Cristão Girafinhas","telephone":"+55 31 4112-3690","email":"%s","url":"https://girafinhas.github.io/","address":{"@type":"PostalAddress","streetAddress":"Av. Riacho das Pedras, 568","addressLocality":"Contagem","addressRegion":"MG","postalCode":"32241-320","addressCountry":"BR"},"openingHours":"Mo-Fr 06:40-18:40","sameAs":["%s"]}</script>\n' % (EMAIL, INSTA)

def page(fname, title, desc, body, body_class='', extra_head=''):
    cur = fname
    html = '''<!doctype html>
<html lang="pt-BR">
<head>
<script>document.documentElement.className+=' js'</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>%s</title>
<meta name="description" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:type" content="website">
<meta property="og:image" content="https://girafinhas.github.io/img/sorrindo.webp">
<meta name="theme-color" content="#f7f4ee">
<link rel="icon" href="img/logo.svg" type="image/svg+xml">
%s<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="styles.css?v=%s">
</head>
<body%s>
%s
<main id="conteudo">
%s
</main>
%s
%s
%s<script src="site.js?v=%s"></script>
</body>
</html>
''' % (title, desc, title, desc, extra_head, V, (' class="%s"' % body_class) if body_class else '',
       header(cur), body.strip('\n'), FOOTER, MOBILE_BAR,
       ('<script src="mural.js?v=%s"></script>\n' % V) if fname == 'mural.html' else '', V)
    open(os.path.join(ROOT, fname), 'w', encoding='utf-8').write(html)

def page_head(crumb, eyebrow, h1, lead):
    return '''<section class="page-head">
  <div class="container">
    <nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a><span aria-hidden="true">/</span><span>%s</span></nav>
    <span class="eyebrow">%s</span>
    <h1>%s</h1>
    <p class="lead">%s</p>
  </div>
</section>''' % (crumb, eyebrow, h1, lead)

# ------------------------------------------------------------------ Início
def tab(i, label, body, selected=False):
    return '''<button class="tab-btn" type="button" role="tab" id="tab-%d" aria-controls="panel-%d" aria-selected="%s">%s%s</button>
        <div class="tab-panel" id="panel-%d" role="tabpanel" aria-labelledby="tab-%d"%s>%s</div>''' % (
        i, i, 'true' if selected else 'false', label, CHEV, i, i, '' if selected else ' hidden', body)

GIR = lambda n: '<span class="gs" aria-hidden="true">' + ''.join('<img src="img/girafa.svg" alt="" width="18" height="31">' for _ in range(n)) + '</span>'
GS1, GS2, GS3 = GIR(1), GIR(2), GIR(3)
home = '''
<section class="hero">
  <div class="container">
    <div class="hero-grid">
      <div class="hero-copy intro">
        <span class="eyebrow">Colégio Cristão Girafinhas · Contagem</span>
        <h1>Os primeiros anos merecem o melhor cuidado.</h1>
        <p class="lead">Educação infantil cristã, do berçário ao Infantil 5, num espaço novo no Jardim Riacho das Pedras.</p>
        <div class="hero-actions"><a class="btn btn--primary" href="visita.html">Agendar visita</a><a class="btn btn--secondary" href="turmas.html">Conhecer as turmas</a></div>
        <a class="hero-proof" href="depoimentos.html"><span class="star">★</span> <b>4,9</b> no Google · 82 avaliações de famílias</a>
      </div>
      %s
    </div>
  </div>
</section>

<section aria-label="A escola em números">
  <div class="container">
    <ul class="trust">
      <li><span class="ico ico--sun" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M5 21c1-4 4-6 7-6s6 2 7 6"/></svg></span><b>Berçário ao Infantil 5</b><span>turmas por faixa etária</span></li>
      <li><span class="ico ico--sky" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><b>6h40 às 18h40</b><span>período integral</span></li>
      <li><span class="ico ico--leaf" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg></span><b>Lei Lucas</b><span>equipe treinada em primeiros socorros</span></li>
      <li><span class="ico ico--coral" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg></span><b>Matrículas 2027</b><span>vagas abertas</span></li>
    </ul>
  </div>
</section>

<section class="section" id="turmas">
  <div class="container">
    <div class="section-head section-head--row">
      <div><span class="eyebrow">Turmas</span><h2>Uma turma para cada fase</h2></div>
      <a class="link-arrow" href="turmas.html">Turmas, rotina e atividades</a>
    </div>
    <div class="cards-3">
      <a class="card seg seg--sun" href="turmas.html">%s<span class="age">Até 1 ano</span><h3>Berçário</h3><p>Acolhimento, rotina de sono e estímulos sensoriais.</p></a>
      <a class="card seg seg--sky" href="turmas.html">%s<span class="age">1 e 2 anos</span><h3>Infantil 1 e 2</h3><p>Linguagem, autonomia e convivência.</p></a>
      <a class="card seg seg--leaf" href="turmas.html">%s<span class="age">3 a 5 anos</span><h3>Infantil 3, 4 e 5</h3><p>Projetos, letramento e preparação para o Fundamental.</p></a>
    </div>
    <p class="note-row"><span><strong>Integral</strong> das 6h40 às 18h40 · <strong>Meio período</strong> pela manhã ou à tarde</span></p>
  </div>
</section>

<section class="section section--sky" id="proposta">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Proposta pedagógica</span><h2>O que faz do Girafinhas uma escola de confiança</h2></div>
    <div class="tabs" data-tabs role="tablist" aria-label="Diferenciais">
        %s
        %s
        %s
    </div>
  </div>
</section>

<section class="section" id="depoimentos">
  <div class="container">
    <div class="section-head section-head--row">
      <div><span class="eyebrow">Depoimentos</span><h2>O que dizem as famílias</h2></div>
      <a class="link-arrow" href="depoimentos.html">Todos os depoimentos</a>
    </div>
    <div class="quotes slider">
      <figure class="card quote"><blockquote>“Posso afirmar a integridade, a responsabilidade e o compromisso que elas têm com cada criança.”</blockquote><figcaption><b>Tabada Microni</b>Avaliação no Google</figcaption></figure>
      <figure class="card quote"><blockquote>“Esse acolhimento não tem preço e não encontrei em nenhum outro lugar.”</blockquote><figcaption><b>Áurea Isabel Corradi de Oliveira</b>Avaliação no Google</figcaption></figure>
      <figure class="card quote"><blockquote>“Escola linda, organizada, funcionários super atenciosos.”</blockquote><figcaption><b>Natalia Moura</b>Avaliação no Google</figcaption></figure>
    </div>
  </div>
</section>

<section class="cta-band cta-band--sun">
  <div class="container">
    <div><h2>Venha conhecer a escola</h2><p>Visita presencial ou reunião on-line com a direção.</p></div>
    <div class="cta-actions"><a class="btn btn--primary" href="visita.html">Agendar visita</a><a class="btn btn--secondary" href="%s" target="_blank" rel="noopener">Quero saber mais</a></div>
  </div>
</section>
''' % (
    '<div class="hero-media">' +
      '<div class="slides" data-slides>' +
      '<figure class="slide is-active"><img src="img/sorrindo.webp" srcset="img/sorrindo-sm.webp 700w, img/sorrindo.webp 1400w" sizes="(max-width:820px) 100vw, 50vw" alt="Três crianças abraçadas e sorrindo numa sala de aula clara" fetchpriority="high" decoding="async"></figure>' +
      '<figure class="slide"><img src="img/roda.webp" srcset="img/roda-sm.webp 700w, img/roda.webp 1400w" sizes="(max-width:820px) 100vw, 50vw" alt="Crianças brincando de roda num pátio coberto" decoding="async"></figure>' +
      '<figure class="slide"><img src="img/bercario.webp" srcset="img/bercario-sm.webp 700w, img/bercario.webp 1400w" sizes="(max-width:820px) 100vw, 50vw" alt="Educadora brincando com dois bebês no berçário" decoding="async"></figure>' +
      '<span class="slides-cap">Imagens ilustrativas</span>' +
      '<div class="slides-dots" role="tablist" aria-label="Fotos"><button type="button" aria-label="Foto 1" aria-selected="true"></button><button type="button" aria-label="Foto 2"></button><button type="button" aria-label="Foto 3"></button></div>' +
      '</div>' +
      '<a class="ring" href="visita.html" aria-label="Matrículas 2027: agende sua visita"><svg viewBox="0 0 120 120" aria-hidden="true"><defs><path id="ringPath" d="M60,60 m-46,0 a46,46 0 1,1 92,0 a46,46 0 1,1 -92,0"/></defs><text><textPath href="#ringPath">MATRÍCULAS 2027 · AGENDE SUA VISITA · </textPath></text></svg><img src="img/girafa.svg" alt="" width="22" height="38"></a>' +
      '</div>',
    GS1, GS2, GS3,
    tab(1, 'Metodologia', '<div class="tab-body"><div><h3>Aprender brincando, com valores</h3><p class="muted">Uma proposta por fases, que une fé, afeto e desenvolvimento.</p><ul class="checklist"><li><span><strong>Educação cristã:</strong> histórias bíblicas e valores vividos na rotina</span></li><li><span><strong>Projetos e brincadeiras</strong> que despertam a curiosidade</span></li><li><span><strong>Musicalização, inglês e artes</strong> desde cedo</span></li><li><span><strong>Preparação para o Fundamental</strong> no Infantil 5</span></li></ul></div>%s</div>' % img('roda', 'Crianças brincando de roda num pátio coberto'), True),
    tab(2, 'Cuidado e segurança', '<div class="tab-body"><div><h3>Atenção de perto, todos os dias</h3><p class="muted">Cada criança é acompanhada pelo nome, com a família por perto.</p><ul class="checklist"><li><span><strong>Turmas pequenas</strong> e adaptação no tempo de cada criança</span></li><li><span><strong>Equipe treinada</strong> em primeiros socorros (Lei Lucas)</span></li><li><span><strong>App Diário Escola:</strong> agenda, comunicados e rotina do dia</span></li></ul></div>%s</div>' % img('bercario', 'Educadora brincando com dois bebês no berçário')),
    tab(3, 'Espaço e comunidade', '<div class="tab-body"><div><h3>Um espaço novo, pensado para a primeira infância</h3><p class="muted">Desde agosto de 2026, a escola funciona em casa nova, no Jardim Riacho das Pedras.</p><ul class="checklist"><li><span><strong>Ambientes amplos</strong>, organizados e seguros</span></li><li><span><strong>Espaço para festas:</strong> aniversários e datas especiais, com preços promocionais</span></li><li><span><strong>Mural da escola</strong> com comunicados e eventos</span></li></ul><p style="margin-top:16px"><a class="link-arrow" href="festas.html">Espaço para festas</a></p></div><div class="panel-art"><img src="img/girafas.svg" alt="" loading="lazy" width="160" height="250"></div></div>'),
    SABER)

page('index.html', 'Colégio Cristão Girafinhas | Educação infantil em Contagem',
     'Educação infantil cristã em Contagem (MG): berçário ao Infantil 5, integral das 6h40 às 18h40, em espaço novo no Jardim Riacho das Pedras. Matrículas 2027 abertas.',
     home, extra_head=JSONLD)

# ------------------------------------------------------------------ A escola
escola = page_head('A escola', 'A escola', 'Da sala de casa ao novo espaço', 'Uma escola conduzida de perto pelas diretoras Déia e Rebeka, desde o primeiro dia.') + '''
<section class="section">
  <div class="container grid-2 grid-2--center">
    <div class="prose">
      <h2 style="color:var(--ink)">Nossa história</h2>
      <p>O Girafinhas nasceu na casa das diretoras <strong>Déia e Rebeka</strong>, que abriram as portas para cuidar das crianças do bairro como cuidariam das suas.</p>
      <p>A indicação de família para família fez a escola crescer: vieram novas turmas, do berçário ao Infantil 5, o período integral e uma equipe escolhida com o mesmo cuidado.</p>
      <p>Em agosto de 2026, o Girafinhas ganhou um <strong>espaço novo</strong> no Jardim Riacho das Pedras. E o nome cresceu junto: o Centro de Educação Infantil Girafinhas agora é <strong>Colégio Cristão Girafinhas</strong>.</p>
    </div>
    %s
  </div>
</section>

<section class="section section--tight">
  <div class="container">
    <ol class="timeline timeline--cards">
      <li><small>O começo</small><h3>Na casa das diretoras</h3><p>Poucas crianças, rotina de família e muito colo.</p></li>
      <li><small>Crescimento</small><h3>Uma família por vez</h3><p>Novas turmas, integral e equipe ampliada.</p></li>
      <li><small>Agosto de 2026</small><h3>Um novo capítulo</h3><p>Espaço próprio, planejado para a primeira infância.</p></li>
    </ol>
  </div>
</section>

<section class="section section--sky">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Valores</span><h2>O que guia cada decisão</h2></div>
    <ul class="values values--cards">
      <li><span class="ico ico--sun" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v18M7 8h10"/></svg></span><b>Fé</b><span>Amor, respeito e gratidão vividos na rotina.</span></li>
      <li><span class="ico ico--coral" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg></span><b>Acolhimento</b><span>Cada criança conhecida pelo nome.</span></li>
      <li><span class="ico ico--leaf" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21c-5 0-8-3-8-8 4 0 8 3 8 8zm0 0c5 0 8-3 8-8-4 0-8 3-8 8zM12 13V3"/></svg></span><b>Desenvolvimento</b><span>Proposta por fases, do berçário ao Infantil 5.</span></li>
      <li><span class="ico ico--sky" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg></span><b>Segurança</b><span>Equipe preparada e ambiente cuidado.</span></li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="container">
    <figure class="verse"><blockquote>“Ensina a criança no caminho em que deve andar, e, ainda quando for velho, não se desviará dele.”</blockquote><cite>Provérbios 22:6</cite></figure>
  </div>
</section>
''' % img('roda', 'Crianças brincando de roda num pátio coberto')
page('escola.html', 'A escola | Colégio Cristão Girafinhas',
     'A história do Colégio Cristão Girafinhas, das salas de casa das diretoras Déia e Rebeka ao novo espaço em Contagem, e os valores que guiam a escola.', escola)

# ------------------------------------------------------------------ Turmas
turmas_rows = [('Berçário', 'até 1 ano', 'Acolhimento, sono e estímulos sensoriais'),
               ('Infantil 1', '1 ano', 'Primeiros passos, primeiras palavras'),
               ('Infantil 2', '2 anos', 'Linguagem, convivência e desfralde'),
               ('Infantil 3', '3 anos', 'Coordenação motora e curiosidade'),
               ('Infantil 4', '4 anos', 'Letras, números e expressão pela arte'),
               ('Infantil 5', '5 anos', 'Pré-alfabetização e preparação para o Fundamental')]
turmas = page_head('Turmas', 'Turmas e rotina', 'Uma turma para cada fase', 'Turmas organizadas por faixa etária, do berçário ao Infantil 5.') + '''
<section class="section">
  <div class="container grid-2">
    <div>
      <div class="rows">
%s
      </div>
      <div class="duo" style="margin-top:24px">
        <div class="card tint-sun"><span class="eyebrow">Integral</span><h3 style="margin-top:6px">6h40 às 18h40</h3><p class="muted" style="font-size:.88rem">Refeições, descanso e atividades.</p></div>
        <div class="card tint-sky"><span class="eyebrow">Meio período</span><h3 style="margin-top:6px">Manhã ou tarde</h3><p class="muted" style="font-size:.88rem">Conforme a disponibilidade de vagas.</p></div>
      </div>
    </div>
    %s
  </div>
</section>

<section class="section section--sky">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Rotina</span><h2>Um dia no Girafinhas</h2><p class="muted">Uma rotina previsível dá segurança à criança.</p></div>
    <ol class="steps steps--dots">
      <li><b>Acolhida</b><span>Chegada, roda de conversa e oração</span></li>
      <li><b>Lanche</b><span>Comer junto e aprender hábitos</span></li>
      <li><b>Atividades</b><span>Projetos, arte e música</span></li>
      <li><b>Almoço</b><span>Com acompanhamento da equipe</span></li>
      <li><b>Descanso</b><span>Sono e tranquilidade</span></li>
      <li><b>Brincar</b><span>Pátio e movimento até a saída</span></li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid-2 grid-2--center">
    <div>
    <div class="section-head"><span class="eyebrow">Atividades</span><h2>Aprender brincando</h2></div>
    <ul class="tags tags--color">
      <li>Educação cristã</li><li>Musicalização</li><li>Inglês</li><li>Psicomotricidade</li><li>Natureza</li><li>Artes</li><li>Contação de histórias</li><li>Brincar livre</li>
    </ul>
    <p class="muted" style="margin-top:20px;font-size:.88rem">Datas especiais ao longo do ano: Festa das Nações, 7 de Setembro, Dia das Crianças e apresentações das turmas.</p>
    </div>
    %s
    </div>
  </div>
</section>
''' % ('\n'.join('        <div class="row"><b>%s</b><span class="age">%s</span><span>%s</span></div>' % r for r in turmas_rows),
       img('bercario', 'Educadora brincando com dois bebês no berçário', 'media--portrait'),
       img('roda', 'Crianças brincando de roda num pátio coberto'))
page('turmas.html', 'Turmas e rotina | Colégio Cristão Girafinhas',
     'Turmas do berçário ao Infantil 5, período integral das 6h40 às 18h40, rotina do dia e atividades do Colégio Cristão Girafinhas, em Contagem.', turmas)

# ------------------------------------------------------------------ Depoimentos
depo = page_head('Depoimentos', 'Depoimentos', 'O que dizem as famílias', 'Nota 4,9 no Google, com 82 avaliações.') + '''
<section class="section">
  <div class="container">
    <div class="quotes">
      <figure class="card quote"><span class="stars" aria-label="5 estrelas">★★★★★</span><blockquote>“Conheço de perto o trabalho da Déia e da Rebeka e posso afirmar a integridade, responsabilidade e o compromisso que elas têm com cada criança. O Colégio Girafinhas é referência em educação infantil, com um ambiente seguro, acolhedor e profissionais realmente preparados.”</blockquote><figcaption><b>Tabada Microni</b>Avaliação no Google</figcaption></figure>
      <figure class="card quote"><span class="stars" aria-label="5 estrelas">★★★★★</span><blockquote>“Gente, esse acolhimento não tem preço e não encontrei em nenhum outro lugar!”</blockquote><figcaption><b>Áurea Isabel Corradi de Oliveira</b>Avaliação no Google</figcaption></figure>
      <figure class="card quote"><span class="stars" aria-label="5 estrelas">★★★★★</span><blockquote>“Escola linda, organizada, funcionários super atenciosos.”</blockquote><figcaption><b>Natalia Moura</b>Avaliação no Google</figcaption></figure>
    </div>
  </div>
</section>

<section class="section section--surface">
  <div class="container grid-2">
    <div class="section-head" style="margin:0"><span class="eyebrow">Sua família</span><h2>Deixe o seu depoimento</h2><p class="muted">O texto é enviado à coordenação pelo WhatsApp e, depois de aprovado, entra nesta página.</p></div>
    <form class="form card" id="depForm" novalidate>
      <div class="fields">
        <div class="field"><label for="dNome">Seu nome</label><input id="dNome" maxlength="60" autocomplete="name" required></div>
        <div class="field"><label for="dRel">Você é</label><select id="dRel"><option>Mãe de aluno</option><option>Pai de aluno</option><option>Avó ou avô de aluno</option><option>Responsável por aluno</option><option>Ex-aluno ou família antiga</option></select></div>
        <div class="field field--full"><span class="step-label" id="notaLbl">Nota</span><div class="rate" id="dNota" role="radiogroup" aria-labelledby="notaLbl"></div></div>
        <div class="field field--full"><label for="dTexto">Depoimento</label><textarea id="dTexto" maxlength="600" required placeholder="O que você mais gosta no Girafinhas?"></textarea></div>
      </div>
      <div class="cta-actions" style="align-items:center"><button class="btn btn--primary" type="submit">Enviar pelo WhatsApp</button><p class="msg" id="depMsg" role="status"></p></div>
    </form>
  </div>
</section>
'''
page('depoimentos.html', 'Depoimentos | Colégio Cristão Girafinhas',
     'O que as famílias dizem sobre o Colégio Cristão Girafinhas. Nota 4,9 no Google, com 82 avaliações.', depo)

# ------------------------------------------------------------------ Mural
mural = page_head('Mural', 'Mural', 'Comunicados e eventos', 'Avisos e datas importantes publicados pela direção.') + '''
<section class="section">
  <div class="container">
    <div class="posts" id="posts"><p class="empty">Ainda não há comunicados publicados.</p></div>
    <p class="muted" style="margin-top:24px;font-size:.88rem">Famílias de alunos também recebem os comunicados pelo <a class="link" href="pais.html">app Diário Escola</a>.</p>
  </div>
</section>
'''
page('mural.html', 'Mural | Colégio Cristão Girafinhas', 'Comunicados, eventos e datas importantes do Colégio Cristão Girafinhas.', mural)

# ------------------------------------------------------------------ Festas
festas = page_head('Espaço para festas', 'Espaço Girafinhas', 'Um espaço para celebrar', 'Aniversários e datas especiais num espaço seguro, grande e aconchegante.') + '''
<section class="section">
  <div class="container grid-2 grid-2--center">
    <div class="prose">
      <p>Nos <strong>fins de semana</strong> e nos <strong>períodos de recesso escolar</strong>, o espaço da escola é cedido para o aniversário do seu filho e outras datas especiais, com <strong>preços promocionais</strong>.</p>
      <ul class="checklist" style="margin:0">
        <li><span><strong>Seguro e conhecido:</strong> o mesmo cuidado do dia a dia da escola</span></li>
        <li><span><strong>Grande e aconchegante,</strong> pensado para crianças</span></li>
        <li><span><strong>Datas e valores</strong> combinados diretamente com a equipe</span></li>
      </ul>
      <div class="cta-actions" style="margin-top:8px"><a class="btn btn--wa" href="%s" target="_blank" rel="noopener">%sPedir informações</a></div>
    </div>
    <div class="hero-media hero-media--coral">%s</div>
  </div>
</section>
''' % (FESTAS, ICON_WA, img('roda', 'Crianças brincando e celebrando juntas'))
page('festas.html', 'Espaço para festas | Colégio Cristão Girafinhas',
     'O Espaço Girafinhas, em Contagem, é cedido para aniversários e datas especiais nos fins de semana e recessos, com preços promocionais.', festas)

# ------------------------------------------------------------------ Dúvidas
faq = [('Quais idades a escola atende?', 'Do berçário ao Infantil 5, com turmas separadas por faixa etária. Na visita, a direção explica a idade de entrada em cada turma.'),
       ('Qual é o horário de funcionamento?', 'O período integral é das 6h40 às 18h40. Também há opção de meio período, conforme a disponibilidade de vagas.'),
       ('As matrículas para 2027 já estão abertas?', 'Sim. Agende uma visita para conhecer a escola e garantir a vaga do seu filho.'),
       ('Quanto custa a mensalidade?', 'Os valores são apresentados na visita, junto com a proposta pedagógica e as opções de período.'),
       ('Como funciona a adaptação?', 'A adaptação é feita aos poucos e em conversa com a família, respeitando o tempo de cada criança.'),
       ('A equipe está preparada para emergências?', 'Sim. A equipe passou pelo treinamento de primeiros socorros previsto na Lei Lucas.'),
       ('Posso conversar com a direção sem ir até a escola?', 'Sim. Ao agendar, escolha "Reunião on-line": o link da videochamada já vai na mensagem para a escola.'),
       ('O espaço pode ser usado para festas?', 'Sim. Nos fins de semana e recessos, o espaço é cedido para aniversários e datas especiais. <a class="link" href="festas.html">Saiba mais</a>.')]
duv = page_head('Dúvidas', 'Dúvidas frequentes', 'Perguntas frequentes', 'Respostas rápidas sobre turmas, horários, matrícula e adaptação.') + '''
<section class="section">
  <div class="container grid-2">
    <div class="faq">
%s
    </div>
    <aside class="card tint-sky" aria-label="Contato">
      <h2 style="font-size:1.4rem;margin-bottom:16px">Fale com a escola</h2>
      <ul class="info">
        <li><small>WhatsApp</small><a href="https://wa.me/%s" target="_blank" rel="noopener">(31) 4112-3690</a></li>
        <li><small>E-mail</small><span>%s</span><button class="copy-btn" type="button" data-copy="%s">Copiar e-mail</button></li>
        <li><small>Endereço</small><span>Av. Riacho das Pedras, 568 · Jardim Riacho das Pedras · Contagem (MG)</span><a class="link-arrow" href="%s" target="_blank" rel="noopener">Ver rotas</a></li>
      </ul>
      <a class="btn btn--wa btn--block" style="margin-top:20px" href="%s" target="_blank" rel="noopener">%sEnviar uma dúvida</a>
    </aside>
  </div>
</section>
''' % ('\n'.join('      <details><summary>%s</summary><p>%s</p></details>' % q for q in faq), WA, EMAIL, EMAIL, MAPS,
       wa("Olá, equipe Girafinhas! 🦒\nTenho uma dúvida sobre a escola:\n\n"), ICON_WA)
page('duvidas.html', 'Dúvidas frequentes | Colégio Cristão Girafinhas',
     'Perguntas frequentes e contato do Colégio Cristão Girafinhas: WhatsApp (31) 4112-3690, e-mail e endereço em Contagem.', duv)

# ------------------------------------------------------------------ Área da família
pais = page_head('Área da família', 'Área da família', 'Acompanhe tudo pelo app', 'Agenda, comunicados, rotina e financeiro do seu filho no app Diário Escola Pais.') + '''
<section class="section">
  <div class="container grid-2">
    <ol class="app-steps">
      <li><div><b>Baixe o app</b><span>Busque por Diário Escola Pais ou use o link oficial abaixo.</span></div></li>
      <li><div><b>Faça o primeiro acesso</b><span>Toque em Primeiro acesso e informe seu e-mail e o código de acesso enviado pela escola.</span></div></li>
      <li><div><b>Crie sua senha</b><span>Pronto: é só entrar e acompanhar o dia a dia do seu filho.</span></div></li>
    </ol>
    <div class="card tint-sun" style="display:grid;gap:12px">
      <a class="btn btn--primary btn--block" href="%s" target="_blank" rel="noopener">Baixar o app Diário Escola</a>
      <p class="muted" style="font-size:.88rem">O link abre a página oficial do app.</p>
      <hr style="border:0;border-top:1px solid var(--line);margin:4px 0">
      <p style="font-size:.94rem">Não recebeu o código de acesso?</p>
      <a class="btn btn--secondary btn--block" href="%s" target="_blank" rel="noopener">Pedir código à secretaria</a>
    </div>
  </div>
</section>
''' % (APP, CODIGO)
page('pais.html', 'Área da família | Colégio Cristão Girafinhas',
     'Famílias Girafinhas: baixe o app Diário Escola Pais para acompanhar agenda, comunicados, rotina e financeiro do seu filho.', pais)

# ------------------------------------------------------------------ Agendar visita
idades = ['Berçário (até 1 ano)', '1 ano', '2 anos', '3 anos', '4 anos', '5 anos', 'Ainda vai nascer']
origens = ['Indicação de outra família', 'Instagram', 'Google', 'Passei na frente da escola', 'Outro']
opts = lambda xs: '<option value="" selected disabled>Selecione</option>' + ''.join('<option>%s</option>' % x for x in xs)
visita = page_head('Agendar visita', 'Matrículas 2027', 'Venha conhecer a escola', 'Escolha entre visita presencial ou reunião on-line com a direção.') + '''
<section class="section">
  <div class="container grid-2">
    <div class="prose">
      %s
      <h2 style="color:var(--ink);font-size:1.5rem">Como funciona</h2>
      <p>Escolha o formato, o dia e o horário e preencha seus dados. No final, o pedido abre pronto no WhatsApp da escola: é só tocar em enviar. A coordenação confirma com você.</p>
      <ul class="checklist" style="margin:0">
        <li><span>Conheça as salas, o pátio e a rotina das turmas</span></li>
        <li><span>Entenda a proposta pedagógica e os valores da escola</span></li>
        <li><span>Tire dúvidas sobre vagas, horários e investimento</span></li>
        <li><span><strong>Reunião on-line:</strong> o link da videochamada já vai na mensagem</span></li>
      </ul>
      <p style="font-size:.88rem">Nenhum horário serve? <a class="link" href="%s" target="_blank" rel="noopener">Combine pelo WhatsApp</a>.</p>
    </div>
    <div class="card">
      <form class="form" id="bookForm" novalidate>
        <div class="form-step">
          <span class="step-label">1 · Formato</span>
          <div class="modes" role="radiogroup" aria-label="Formato">
            <label class="mode"><input type="radio" name="bModo" value="presencial" checked><span><b>Visita presencial</b><small>Conheça a escola pessoalmente</small></span></label>
            <label class="mode"><input type="radio" name="bModo" value="online"><span><b>Reunião on-line</b><small>Converse com a direção por vídeo</small></span></label>
          </div>
        </div>
        <div class="form-step"><span class="step-label">2 · Dia</span><div class="days" id="days" role="group" aria-label="Dias disponíveis"></div></div>
        <div class="form-step"><span class="step-label">3 · Horário</span><div class="slots" id="slots" role="group" aria-label="Horários"></div></div>
        <div class="form-step">
          <span class="step-label">4 · Seus dados</span>
          <div class="fields">
            <div class="field"><label for="bNome">Seu nome</label><input id="bNome" maxlength="80" autocomplete="name" required></div>
            <div class="field"><label for="bFone">WhatsApp</label><input id="bFone" maxlength="20" inputmode="tel" autocomplete="tel" placeholder="(31) 9 0000-0000" required></div>
            <div class="field"><label for="bCrianca">Nome da criança</label><input id="bCrianca" maxlength="80" autocomplete="off" required></div>
            <div class="field"><label for="bIdade">Idade da criança</label><select id="bIdade" required>%s</select></div>
            <div class="field field--full"><label for="bOrigem">Como conheceu o Girafinhas?</label><select id="bOrigem" required>%s</select></div>
            <div class="field field--full"><label for="bObs">Observações (opcional)</label><textarea id="bObs" maxlength="500" style="min-height:72px"></textarea></div>
          </div>
        </div>
        <div class="cta-actions" style="align-items:center"><button class="btn btn--primary" id="bookBtn" type="submit" disabled>Enviar pelo WhatsApp</button><p class="msg" id="bookMsg" role="status">Escolha um dia e um horário.</p></div>
      </form>
      <div class="done" id="bookDone" hidden></div>
    </div>
  </div>
</section>
''' % (img('sorrindo', 'Crianças sorrindo numa sala de aula', 'media--wide'), OUTRO_HORARIO, opts(idades), opts(origens))
page('visita.html', 'Agendar visita | Colégio Cristão Girafinhas',
     'Agende uma visita presencial ou uma reunião on-line com a direção do Colégio Cristão Girafinhas, em Contagem. Matrículas 2027 abertas.', visita, body_class='no-bar')

print('páginas geradas em', ROOT)
