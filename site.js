/* Colégio Cristão Girafinhas — interações do site */
(function(){
  var WA_NUM='553141123690';
  function wa(text){return 'https://wa.me/'+WA_NUM+'?text='+encodeURIComponent(text)}
  function $(id){return document.getElementById(id)}

  /* Menu do celular */
  var nav=$('nav'),menuBtn=$('menuBtn');
  if(nav&&menuBtn){
    menuBtn.addEventListener('click',function(){var open=nav.classList.toggle('open');menuBtn.setAttribute('aria-expanded',open);menuBtn.textContent=open?'Fechar':'Menu'});
    nav.addEventListener('click',function(e){if(e.target.closest('a')){nav.classList.remove('open');menuBtn.setAttribute('aria-expanded','false');menuBtn.textContent='Menu'}});
  }

  /* Copiar e-mail ou telefone */
  document.querySelectorAll('[data-copy]').forEach(function(b){b.addEventListener('click',function(){
    var t=b.getAttribute('data-copy'),label=b.textContent;
    function done(txt){b.textContent=txt;setTimeout(function(){b.textContent=label},1800)}
    try{navigator.clipboard.writeText(t).then(function(){done('Copiado')},function(){done('Selecione e copie')})}catch(e){done('Selecione e copie')}
  })});

  /* Abas (desktop) / acordeão (celular) */
  document.querySelectorAll('[data-tabs]').forEach(function(box){
    var btns=box.querySelectorAll('.tab-btn');
    var mobile=window.matchMedia('(max-width:820px)');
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

  /* Agendamento */
  var HOURS=['08:30','09:30','10:30','14:00','15:00','16:00','17:00'];
  var WD=['dom','seg','ter','qua','qui','sex','sáb'];
  var MES=['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez'];
  var WDL=['domingo','segunda-feira','terça-feira','quarta-feira','quinta-feira','sexta-feira','sábado'];
  var MESL=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'];
  function pad(n){return String(n).padStart(2,'0')}
  function iso(d){return d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate())}
  function parse(s){var p=s.split('-').map(Number);return new Date(p[0],p[1]-1,p[2])}
  function fmt(s){var d=parse(s);return WD[d.getDay()]+', '+d.getDate()+' de '+MES[d.getMonth()]}
  function fmtLong(s){var d=parse(s);return WDL[d.getDay()]+', '+d.getDate()+' de '+MESL[d.getMonth()]}

  var form=$('bookForm');
  if(form){
    var days=[],d=new Date();d.setHours(0,0,0,0);d.setDate(d.getDate()+1);
    while(days.length<15){if(d.getDay()>0&&d.getDay()<6)days.push(new Date(d));d.setDate(d.getDate()+1)}
    var selDay=iso(days[0]),selHour=null;
    var daysEl=$('days'),slotsEl=$('slots'),btn=$('bookBtn'),msg=$('bookMsg');
    function renderDays(){daysEl.innerHTML='';days.forEach(function(x){
      var b=document.createElement('button');b.type='button';b.className='day';b.setAttribute('aria-pressed',iso(x)===selDay);
      b.innerHTML='<small>'+WD[x.getDay()]+'</small><b>'+x.getDate()+'</b><small>'+MES[x.getMonth()]+'</small>';
      b.onclick=function(){selDay=iso(x);selHour=null;renderDays();renderSlots()};daysEl.appendChild(b)})}
    function renderSlots(){slotsEl.innerHTML='';HOURS.forEach(function(h){
      var b=document.createElement('button');b.type='button';b.className='slot';b.textContent=h;b.setAttribute('aria-pressed',selHour===h);
      b.onclick=function(){selHour=h;renderSlots()};slotsEl.appendChild(b)});
      btn.disabled=!selHour;msg.className='msg';msg.textContent=selHour?fmt(selDay)+' às '+selHour:'Escolha um dia e um horário.'}
    renderDays();renderSlots();
    form.querySelectorAll('input,select').forEach(function(el){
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
      var acts=document.createElement('div');acts.className='cta-actions';
      var a=document.createElement('a');a.className='btn btn--wa';a.href=link;a.textContent='Abrir o WhatsApp de novo';
      var again=document.createElement('button');again.type='button';again.className='btn btn--secondary';again.textContent='Escolher outro horário';
      again.onclick=function(){done.hidden=true;form.hidden=false;selHour=null;renderSlots()};
      acts.append(a,again);done.append(big,p,sm,acts);form.hidden=true;done.hidden=false;
      window.location.href=link;
    });
  }

  /* Depoimento */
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

  /* Mural */
  var posts=$('posts'),items=window.MURAL||[];
  if(posts&&items.length){posts.innerHTML='';items.forEach(function(x){
    var art=document.createElement('article');art.className='card post';
    var meta=document.createElement('div');meta.className='meta';
    var tipo=['evento','urgente'].indexOf(x.tipo)>=0?x.tipo:'comunicado';
    var pill=document.createElement('span');pill.className='pill '+tipo;pill.textContent=tipo;meta.appendChild(pill);
    if(x.data){var w=document.createElement('span');w.textContent=fmt(x.data);meta.appendChild(w)}
    var h=document.createElement('h3');h.textContent=x.titulo||'';var p=document.createElement('p');p.textContent=x.texto||'';
    art.append(meta,h,p);posts.appendChild(art)})}

  /* Fotos do topo que se revezam */
  document.querySelectorAll('[data-slides]').forEach(function(box){
    var slides=box.querySelectorAll('.slide'),dots=box.querySelectorAll('.slides-dots button'),i=0,timer;
    var still=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function show(n){slides[i].classList.remove('is-active');dots[i].setAttribute('aria-selected','false');i=n;slides[i].classList.add('is-active');dots[i].setAttribute('aria-selected','true')}
    function next(){show((i+1)%slides.length)}
    function start(){if(!still){clearInterval(timer);timer=setInterval(next,5500)}}
    dots.forEach(function(d,n){d.addEventListener('click',function(){show(n);start()})});
    start();
  });

  /* Conteúdo chegando conforme a rolagem */
  var targets=document.querySelectorAll('.section-head,.trust li,.card:not(.slider .card),.slider,.tabs,.timeline li,.values li,.steps li,.rows,.faq,.prose,.app-steps,.cta-band .container > *');
  var imgs=document.querySelectorAll('main .media,main .hero-media--coral');
  if('IntersectionObserver' in window){
    targets.forEach(function(el,k){el.classList.add('reveal');el.style.transitionDelay=((k%4)*70)+'ms'});
    imgs.forEach(function(el){el.classList.add('reveal','reveal-img')});
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});
  }
})();
