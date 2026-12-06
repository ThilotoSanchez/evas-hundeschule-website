(function(){
  var d=document, root=d.documentElement;
  root.classList.add('js');
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Menü (mobil) */
  var burger=d.querySelector('.burger'), menu=d.getElementById('menu');
  function setMenu(open){
    menu.classList.toggle('open',open);
    burger.setAttribute('aria-expanded',open);
    burger.setAttribute('aria-label',open?'Menü schließen':'Menü öffnen');
  }
  burger.addEventListener('click',function(){setMenu(!menu.classList.contains('open'))});
  menu.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
  d.addEventListener('keydown',function(e){if(e.key==='Escape'&&menu.classList.contains('open')){setMenu(false);burger.focus()}});

  /* Aktive Seite im Menü */
  var page=d.body.getAttribute('data-page');
  menu.querySelectorAll('a[data-page]').forEach(function(a){
    if(a.getAttribute('data-page')===page)a.setAttribute('aria-current','page');
  });

  /* Einblenden beim Scrollen, gestaffelt */
  var items=[].slice.call(d.querySelectorAll('.rv'));
  if('IntersectionObserver' in window && !reduce){
    var io=new IntersectionObserver(function(es){
      es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}});
    },{rootMargin:'0px 0px -8% 0px',threshold:.08});
    items.forEach(function(el){io.observe(el)});
  } else items.forEach(function(el){el.classList.add('in')});

  /* Leinen-Fortschritt */
  var leash=d.getElementById('leash'), ticking=false;
  function onScroll(){
    var h=root.scrollHeight-innerHeight;
    leash.style.transform='scaleX('+(h>0?Math.min(scrollY/h,1):0)+')';
    ticking=false;
  }
  addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(onScroll)}},{passive:true});
  onScroll();

  /* Wetter-Schalter */
  var stage=d.getElementById('stage');
  if(stage){
    var bs=d.getElementById('b-sun'), br=d.getElementById('b-rain');
    var weather=function(rain){
      stage.classList.toggle('rain',rain);
      bs.setAttribute('aria-pressed',!rain); br.setAttribute('aria-pressed',rain);
      d.getElementById('p-sun').classList.toggle('on',!rain);
      d.getElementById('p-rain').classList.toggle('on',rain);
    };
    bs.addEventListener('click',function(){weather(false)});
    br.addEventListener('click',function(){weather(true)});
  }

  /* Formular (nur Kontaktseite) */
  var form=d.getElementById('form');
  if(form){
    var status=d.getElementById('form-status'), ok=d.getElementById('success'), topic=d.getElementById('f-topic');
    var wanted=new URLSearchParams(location.search).get('thema');
    if(wanted){[].slice.call(topic.options).forEach(function(o){if(o.text===wanted)topic.value=o.text})}
    var map={name:'f-name',dog:'f-dog',topic:'f-topic',contact:'f-contact',privacy:'f-privacy'};
    var rules={
      name:function(v){return v.trim().length>1},
      dog:function(v){return v.trim().length>1},
      topic:function(v){return v!==''},
      contact:function(v){v=v.trim();return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)||(v.replace(/[^\d]/g,'').length>=6&&/^[\d\s+()\/-]+$/.test(v))},
      privacy:function(v,el){return el.checked}
    };
    var field=function(id){return d.getElementById(id)};
    var check=function(key){
      var el=field(map[key]), good=rules[key](el.value,el);
      el.closest('.field').classList.toggle('bad',!good);
      el.setAttribute('aria-invalid',!good);
      return good;
    };
    Object.keys(map).forEach(function(k){
      var el=field(map[k]);
      el.addEventListener('blur',function(){check(k)});
      ['input','change'].forEach(function(ev){el.addEventListener(ev,function(){if(el.closest('.field').classList.contains('bad'))check(k)})});
    });
    form.addEventListener('submit',function(e){
      e.preventDefault();
      var bad=Object.keys(map).filter(function(k){return !check(k)});
      if(bad.length){
        status.textContent='Bitte prüfe die markierten Felder ('+bad.length+').';
        field(map[bad[0]]).focus();
        return;
      }
      status.textContent='';
      var msg='Hallo Eva, ich möchte ein Kennenlerngespräch vereinbaren.\n'+
        'Name: '+field('f-name').value.trim()+'\n'+
        'Hund: '+field('f-dog').value.trim()+'\n'+
        'Anliegen: '+field('f-topic').value+'\n'+
        'Erreichbar unter: '+field('f-contact').value.trim()+
        (field('f-msg').value.trim()?'\nNachricht: '+field('f-msg').value.trim():'');
      d.getElementById('wa-send').href='https://wa.me/4915234124401?text='+encodeURIComponent(msg);
      form.classList.add('sent');
      ok.classList.add('show');
      ok.focus();
    });
  }

  d.querySelectorAll('.year').forEach(function(y){y.textContent=new Date().getFullYear()});
})();
