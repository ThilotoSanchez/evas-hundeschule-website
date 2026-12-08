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

  d.querySelectorAll('.year').forEach(function(y){y.textContent=new Date().getFullYear()});
})();
