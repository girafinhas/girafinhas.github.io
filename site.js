/* Colégio Cristão Girafinhas — interações do site */
(function(){
  'use strict';
  var WA_NUM='5531984089026';
  function wa(text){return 'https://wa.me/'+WA_NUM+'?text='+encodeURIComponent(text)}
  function $(id){return document.getElementById(id)}
  function $$(sel,root){return Array.prototype.slice.call((root||document).querySelectorAll(sel))}
  var still=window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Cabeçalho reage à rolagem; barra do celular some ao descer e volta ao subir */
  var header=document.querySelector('.site-header'),bar=$('mobileBar'),lastY=0,ticking=false;
  function onScroll(){
    var y=window.scrollY;
    if(header)header.classList.toggle('is-scrolled',y>12);
    if(bar)bar.classList.toggle('is-hidden',y>lastY+4&&y>400);
    if(bar&&y<lastY-4)bar.classList.remove('is-hidden');
    lastY=y;ticking=false;
  }
  window.addEventListener('scroll',function(){if(!ticking){requestAnimationFrame(onScroll);ticking=true}},{passive:true});
  onScroll();

  /* Menu do celular (tela cheia) */
  var nav=$('nav'),menuBtn=$('menuBtn');
  if(nav&&menuBtn){
    var label=menuBtn.querySelector('span');
    function setMenu(open){nav.classList.toggle('open',open);menuBtn.setAttribute('aria-expanded',open);document.body.classList.toggle('menu-open',open);if(label)label.textContent=open?'Fechar':'Menu'}
    menuBtn.addEventListener('click',function(){setMenu(!nav.classList.contains('open'))});
    nav.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&nav.classList.contains('open')){setMenu(false);menuBtn.focus()}});
    window.matchMedia('(min-width:1021px)').addEventListener('change',function(m){if(m.matches)setMenu(false)});
  }

  /* Copiar e-mail */
  $$('[data-copy]').forEach(function(b){b.addEventListener('click',function(){
    var t=b.getAttribute('data-copy'),txt=b.textContent;
    function done(s){b.textContent=s;setTimeout(function(){b.textContent=txt},1800)}
    try{navigator.clipboard.writeText(t).then(function(){done('Copiado')},function(){done('Selecione e copie')})}catch(e){done('Selecione e copie')}
  })});

  /* Abas (computador) / acordeão (celular) */
  $$('[data-tabs]').forEach(function(box){
    var btns=$$('.tab-btn',box),mobile=window.matchMedia('(max-width:820px)');
    function select(btn,toggle){
      var isOpen=btn.getAttribute('aria-selected')==='true';
      btns.forEach(function(b){b.setAttribute('aria-selected','false');$(b.getAttribute('aria-controls')).hidden=true});
      if(toggle&&isOpen&&mobile.matches)return;
      btn.setAttribute('aria-selected','true');$(btn.getAttribute('aria-controls')).hidden=false;
    }
    btns.forEach(function(b,i){
      b.addEventListener('click',function(){select(b,true)});
      b.addEventListener('keydown',function(e){
        if(mobile.matches)return;
        var k=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!k)return;
        var n=btns[(i+k+btns.length)%btns.length];n.focus();select(n,false);
      });
    });
  });

  /* Datas */
  var WD=['dom','seg','ter','qua','qui','sex','sáb'];
  var MES=['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez'];
  var WDL=['domingo','segunda-feira','terça-feira','quarta-feira','quinta-feira','sexta-feira','sábado'];
  var MESL=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'];
  function pad(n){return String(n).padStart(2,'0')}
  function iso(d){return d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate())}
  function parse(s){var p=s.split('-').map(Number);return new Date(p[0],p[1]-1,p[2])}
  function fmt(s){var d=parse(s);return WD[d.getDay()]+', '+d.getDate()+' de '+MES[d.getMonth()]}
  function fmtLong(s){var d=parse(s);return WDL[d.getDay()]+', '+d.getDate()+' de '+MESL[d.getMonth()]}

  /* Agendamento de visita (presencial ou on-line) */
  var HOURS=['08:30','09:30','10:30','14:00','15:00','16:00','17:00'];
  var form=$('bookForm');
  if(form){
    var days=[],d=new Date();d.setHours(0,0,0,0);d.setDate(d.getDate()+1);
    /* sem fins de semana, feriados nacionais e vésperas de Natal e Ano-Novo */
    var OFF=['01-01','04-21','05-01','09-07','10-12','11-02','11-15','11-20','12-24','12-25','12-31'];
    while(days.length<15){if(d.getDay()>0&&d.getDay()<6&&OFF.indexOf(iso(d).slice(5))<0)days.push(new Date(d));d.setDate(d.getDate()+1)}
    var selDay=iso(days[0]),selHour=null;
    var daysEl=$('days'),slotsEl=$('slots'),btn=$('bookBtn'),msg=$('bookMsg');
    function renderDays(){daysEl.innerHTML='';days.forEach(function(x){
      var b=document.createElement('button');b.type='button';b.className='day';b.setAttribute('aria-pressed',iso(x)===selDay);
      b.setAttribute('aria-label',fmtLong(iso(x)));
      b.innerHTML='<small>'+WD[x.getDay()]+'</small><b>'+x.getDate()+'</b><small>'+MES[x.getMonth()]+'</small>';
      b.onclick=function(){selDay=iso(x);selHour=null;renderDays();renderSlots()};daysEl.appendChild(b)})}
    function renderSlots(){slotsEl.innerHTML='';HOURS.forEach(function(h){
      var b=document.createElement('button');b.type='button';b.className='slot';b.textContent=h;b.setAttribute('aria-pressed',selHour===h);
      b.onclick=function(){selHour=h;renderSlots()};slotsEl.appendChild(b)});
      btn.disabled=!selHour;msg.className='msg';msg.textContent=selHour?fmt(selDay)+' às '+selHour:'Escolha um dia e um horário.'}
    renderDays();renderSlots();
    $$('input,select',form).forEach(function(el){
      function clear(){el.classList.remove('invalid');el.removeAttribute('aria-invalid')}
      el.addEventListener('input',clear);el.addEventListener('change',clear)});

    form.addEventListener('submit',function(e){
      e.preventDefault();if(!selHour)return;
      function v(id){return $(id).value.trim()}
      var checks=[['bNome',v('bNome').length>=2,'seu nome'],['bFone',v('bFone').replace(/\D/g,'').length>=10,'um WhatsApp com DDD'],
        ['bCrianca',v('bCrianca').length>=2,'o nome da criança'],['bIdade',!!v('bIdade'),'a idade da criança'],['bOrigem',!!v('bOrigem'),'como conheceu a escola']];
      var missing=[];checks.forEach(function(c){var el=$(c[0]);el.classList.toggle('invalid',!c[1]);el.setAttribute('aria-invalid',!c[1]);if(!c[1])missing.push(c[2])});
      if(missing.length){msg.className='msg err';msg.textContent='Falta preencher: '+missing.join(', ')+'.';var f=form.querySelector('.invalid');if(f)f.focus();return}

      var modeEl=form.querySelector('input[name="bModo"]:checked'),online=modeEl&&modeEl.value==='online';
      var room='https://meet.jit.si/Girafinhas-'+selDay.replace(/-/g,'')+'-'+selHour.replace(':','')+'-'+Math.random().toString(36).slice(2,7);
      var text='Olá, equipe Girafinhas! 🦒\n'+
        (online?'Gostaria de agendar uma *reunião on-line com a direção* para conhecer a escola e conversar sobre a matrícula do meu filho(a).\n\n'
               :'Gostaria de *agendar uma visita* para conhecer a escola e conversar sobre a matrícula do meu filho(a).\n\n')+
        (online?'💻 *Formato:* reunião on-line por vídeo\n🔗 *Link da reunião:* '+room+'\n':'🏫 *Formato:* visita presencial na escola\n')+
        '📅 *Dia:* '+fmtLong(selDay)+'\n🕐 *Horário:* '+selHour+'\n\n'+
        '👤 *Responsável:* '+v('bNome')+'\n📱 *WhatsApp:* '+v('bFone')+'\n'+
        '🧒 *Criança:* '+v('bCrianca')+' · '+v('bIdade')+'\n💬 *Conheci a escola por:* '+v('bOrigem')+
        (v('bObs')?'\n📝 *Observações:* '+v('bObs'):'')+
        (online?'\n\nNo horário, é só abrir o link: funciona no celular ou no computador, sem cadastro.':'')+
        '\n\nFico no aguardo da confirmação. Obrigado(a)!';
      var link=wa(text),done=$('bookDone');done.innerHTML='';
      var big=document.createElement('p');big.className='big';big.textContent=online?'Reunião on-line pronta':'Pedido de visita pronto';
      var p=document.createElement('p');p.className='muted';p.textContent='Abrimos o WhatsApp da escola com o seu pedido. Toque em enviar por lá, e a coordenação confirma o horário com você.';
      var sm=document.createElement('div');sm.className='summary';sm.textContent=text;
      var acts=document.createElement('div');acts.className='actions';
      var a=document.createElement('a');a.className='btn btn--wa';a.href=link;a.textContent='Abrir o WhatsApp de novo';
      var again=document.createElement('button');again.type='button';again.className='btn btn--ghost';again.textContent='Escolher outro horário';
      again.onclick=function(){done.hidden=true;form.hidden=false;selHour=null;renderSlots()};
      acts.append(a,again);done.append(big,p,sm,acts);form.hidden=true;done.hidden=false;
      done.scrollIntoView({block:'start',behavior:still?'auto':'smooth'});
      window.location.href=link;
    });
  }

  /* Depoimento enviado pelo WhatsApp */
  var rateEl=$('dNota'),depForm=$('depForm'),nota=5;
  function renderRate(){rateEl.innerHTML='';for(var i=1;i<=5;i++)(function(i){
    var b=document.createElement('button');b.type='button';b.textContent='★';b.className=i<=nota?'on':'';
    b.setAttribute('role','radio');b.setAttribute('aria-checked',i===nota);b.setAttribute('aria-label',i+' estrela'+(i>1?'s':''));
    b.onclick=function(){nota=i;renderRate()};rateEl.appendChild(b)})(i)}
  if(rateEl)renderRate();
  if(depForm)depForm.addEventListener('submit',function(e){
    e.preventDefault();var m=$('depMsg');function g(id){return $(id).value.trim()}
    if(!g('dNome')||!g('dTexto')){m.className='msg err';m.textContent='Preencha seu nome e o depoimento.';return}
    var txt='Olá, equipe Girafinhas! 🦒\nQuero deixar um *depoimento para o site*.\n\n'+
      '👤 *Nome:* '+g('dNome')+'\n👨‍👩‍👧 *Sou:* '+g('dRel')+'\n⭐ *Nota:* '+'★'.repeat(nota)+' ('+nota+'/5)\n\n'+
      '💛 *Depoimento:*\n"'+g('dTexto')+'"\n\nAutorizo a publicação no site da escola.';
    window.open(wa(txt),'_blank','noopener');
    m.className='msg ok';m.textContent='Obrigado! Se o WhatsApp não abriu, ';
    var a=document.createElement('a');a.href=wa(txt);a.target='_blank';a.rel='noopener';a.className='link';a.textContent='toque aqui para enviar';m.appendChild(a);
  });

  /* Mural: próximos eventos, avisos e o que já aconteceu */
  var board=$('board'),items=(window.MURAL||[]).filter(function(x){return x&&x.titulo});
  if(board&&items.length){
    var today=iso(new Date());
    var NOTE='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 11v2a1 1 0 0 0 1 1h2l5 4V6L7 10H5a1 1 0 0 0-1 1z"/><path d="M16 9a4 4 0 0 1 0 6M18.5 6.5a8 8 0 0 1 0 11"/></svg>';
    function card(x,past){
      var tipo=['evento','urgente'].indexOf(x.tipo)>=0?x.tipo:'comunicado';
      var art=document.createElement('article');art.className='post'+(past?' post--past':'');art.setAttribute('data-tipo',tipo==='urgente'?'comunicado':tipo);
      var when=document.createElement('div');
      if(x.data){var dt=parse(x.data);when.className='when';when.innerHTML='<b>'+dt.getDate()+'</b><small>'+MES[dt.getMonth()]+' '+dt.getFullYear()+'</small>'}
      else{when.className='when when--note';when.innerHTML=NOTE}
      var body=document.createElement('div');
      var meta=document.createElement('div');meta.className='meta';
      var pill=document.createElement('span');pill.className='pill'+(tipo==='urgente'?' pill--red':tipo==='comunicado'?' pill--navy':'')+(past?' pill--muted':'');
      pill.textContent=past?'Realizado':tipo;meta.appendChild(pill);
      if(x.data){var w=document.createElement('span');w.textContent=fmtLong(x.data);meta.appendChild(w)}
      var h=document.createElement('h3');h.textContent=x.titulo;
      var p=document.createElement('p');p.textContent=x.texto||'';
      body.append(meta,h,p);art.append(when,body);return art;
    }
    var groups=[
      ['Próximos eventos',items.filter(function(x){return x.data&&x.data>=today}).sort(function(a,b){return a.data<b.data?-1:1}),false],
      ['Avisos',items.filter(function(x){return !x.data}),false],
      ['Já aconteceu',items.filter(function(x){return x.data&&x.data<today}).sort(function(a,b){return a.data<b.data?1:-1}),true]
    ];
    board.innerHTML='';
    groups.forEach(function(g){
      if(!g[1].length)return;
      var sec=document.createElement('section');sec.className='board-group';
      var h=document.createElement('h2');h.textContent=g[0]+' ';var c=document.createElement('small');c.textContent='('+g[1].length+')';h.appendChild(c);
      var list=document.createElement('div');list.className='posts';
      g[1].forEach(function(x){list.appendChild(card(x,g[2]))});
      sec.append(h,list);board.appendChild(sec);
    });
    $$('[data-filter]').forEach(function(b){b.addEventListener('click',function(){
      var f=b.getAttribute('data-filter');
      $$('[data-filter]').forEach(function(o){o.setAttribute('aria-pressed',o===b)});
      $$('.post',board).forEach(function(p){p.hidden=!(f==='todos'||p.getAttribute('data-tipo')===f)});
      $$('.board-group',board).forEach(function(s){s.hidden=!$$('.post:not([hidden])',s).length});
    })});
  }

  /* Dúvidas por categoria */
  $$('[data-faq]').forEach(function(b){b.addEventListener('click',function(){
    var f=b.getAttribute('data-faq');
    $$('[data-faq]').forEach(function(o){o.setAttribute('aria-pressed',o===b)});
    $$('[data-group]').forEach(function(g){g.hidden=!(f==='todos'||g.getAttribute('data-group')===f)});
  })});

  /* Fotos do topo que se revezam */
  $$('[data-slides]').forEach(function(box){
    var slides=$$('.slide',box),dots=$$('.slides-dots button',box),i=0,timer;
    if(slides.length<2)return;
    function show(n){slides[i].classList.remove('is-active');dots[i].setAttribute('aria-selected','false');i=n;slides[i].classList.add('is-active');dots[i].setAttribute('aria-selected','true')}
    function start(){if(still)return;clearInterval(timer);timer=setInterval(function(){show((i+1)%slides.length)},6000)}
    dots.forEach(function(d,n){d.addEventListener('click',function(){show(n);start()})});
    document.addEventListener('visibilitychange',function(){if(document.hidden)clearInterval(timer);else start()});
    start();
  });

  /* Depoimentos em destaque */
  $$('[data-quotes]').forEach(function(box){
    var qs=$$('figure',box),i=0,timer,count=box.parentNode.querySelector('[data-qcount]');
    function show(n){qs[i].classList.remove('is-active');i=(n+qs.length)%qs.length;qs[i].classList.add('is-active');if(count)count.textContent=(i+1)+' / '+qs.length}
    function start(){if(still)return;clearInterval(timer);timer=setInterval(function(){show(i+1)},7000)}
    $$('[data-q]',box.parentNode).forEach(function(b){b.addEventListener('click',function(){show(i+(b.getAttribute('data-q')==='next'?1:-1));start()})});
    box.addEventListener('mouseenter',function(){clearInterval(timer)});box.addEventListener('mouseleave',start);
    start();
  });

  /* Turmas: destaca a turma visível no menu de atalhos */
  var sub=document.querySelector('[data-subnav]');
  if(sub&&'IntersectionObserver' in window){
    var links=$$('a',sub);
    var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){
      links.forEach(function(a){var on=a.getAttribute('href')==='#'+e.target.id;a.classList.toggle('is-active',on);if(on)a.scrollIntoView({block:'nearest',inline:'center',behavior:'smooth'})})}})},{rootMargin:'-45% 0px -50% 0px'});
    links.forEach(function(a){var t=document.querySelector(a.getAttribute('href'));if(t)so.observe(t)});
  }

  /* Conteúdo chegando conforme a rolagem */
  var rv=$$('[data-reveal]');
  if('IntersectionObserver' in window&&!still){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -5% 0px'});
    rv.forEach(function(el){
      var sib=el.parentNode?$$(':scope > [data-reveal]',el.parentNode):[];var k=sib.indexOf(el);
      if(k>0)el.style.transitionDelay=Math.min(k,5)*80+'ms';
      if(el.getAttribute('data-reveal')==='grow')el.classList.add('growth');
      io.observe(el);
    });
  }else{rv.forEach(function(el){el.classList.add('in')})}
})();
(function(){
  var gw=document.getElementById('gigiWelcome');if(!gw)return;
  try{if(sessionStorage.getItem('gigiOi'))return}catch(e){}
  function close(){gw.classList.remove('is-in');setTimeout(function(){gw.hidden=true},400);try{sessionStorage.setItem('gigiOi','1')}catch(e){}}
  gw.querySelector('.gw-close').addEventListener('click',close);
  gw.querySelector('.gw-cta').addEventListener('click',function(){try{sessionStorage.setItem('gigiOi','1')}catch(e){}});
  setTimeout(function(){gw.hidden=false;requestAnimationFrame(function(){gw.classList.add('is-in')});setTimeout(close,9000)},1800);
})();
