(function(){
  var d=document, root=d.documentElement;
  root.classList.add('js');
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;


  /* Scrollposition beim Zurückgehen wiederherstellen */
  var KEY='scroll:'+location.pathname;
  if('scrollRestoration' in history)history.scrollRestoration='manual';
  function savePos(){try{sessionStorage.setItem(KEY,String(Math.round(scrollY)))}catch(e){}}
  addEventListener('pagehide',savePos);
  d.addEventListener('visibilitychange',function(){if(d.visibilityState==='hidden')savePos()});
  var nav=performance.getEntriesByType&&performance.getEntriesByType('navigation')[0];
  var isBack=nav?(nav.type==='back_forward'||nav.type==='reload'):false;
  if(isBack&&!location.hash){
    var target=0;try{target=parseInt(sessionStorage.getItem(KEY),10)||0}catch(e){}
    if(target>0){
      var done=false;
      var jump=function(){if(!done)scrollTo({top:target,left:0,behavior:'instant'})};
      jump();
      addEventListener('load',jump);
      if(d.fonts&&d.fonts.ready)d.fonts.ready.then(jump);
      var stop=function(){done=true;removeEventListener('wheel',stop);removeEventListener('touchstart',stop);removeEventListener('keydown',stop)};
      addEventListener('wheel',stop,{passive:true});addEventListener('touchstart',stop,{passive:true});addEventListener('keydown',stop);
    }
  }

  /* Sanftes Scrollen nur bei Klick auf Anker-Links */
  if(!reduce)d.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href^="#"]');
    if(a){root.classList.add('smooth');setTimeout(function(){root.classList.remove('smooth')},1200)}
  });

  /* Menü (mobil) */
  var burger=d.querySelector('.burger'), menu=d.getElementById('menu');
  function setMenu(open){
    menu.classList.toggle('open',open);
    d.documentElement.classList.toggle('menu-open',open);
    burger.setAttribute('aria-expanded',open);
    burger.setAttribute('aria-label',open?'Menü schließen':'Menü öffnen');
  }
  burger.addEventListener('click',function(){setMenu(!menu.classList.contains('open'))});
  menu.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
  d.querySelector('.nav').addEventListener('click',function(e){if(e.target.classList.contains('nav'))setMenu(false)});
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

  /* Willkommens-Pop-up: einmal beim ersten Besuch, nicht auf den Rechtsseiten */
  var w=d.getElementById('welcome'),pg=d.body.dataset.page;
  if(w&&w.showModal&&pg!=='impressum'&&pg!=='datenschutz'){
    var seen=false;try{seen=localStorage.getItem('welcome-seen')}catch(e){}
    if(!seen){
      setTimeout(function(){if(!w.open)w.showModal()},1500);
      w.addEventListener('close',function(){try{localStorage.setItem('welcome-seen','1')}catch(e){}});
      w.querySelector('a').addEventListener('click',function(){w.close()}); /* schließt auch bei Ziel auf derselben Seite */
    }
  }
})();
