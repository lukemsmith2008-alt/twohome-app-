// Hearth site: mobile menu and the walk-through request form.
(function(){
  var b=document.querySelector('.burger'),m=document.getElementById('menu');
  if(b&&m){b.addEventListener('click',function(){var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});}

  var f=document.getElementById('requestForm');
  if(!f)return;
  var SB_URL='https://hbgsyaofudiuajobwfaa.supabase.co';
  var SB_KEY='sb_publishable_hcjxXEffzVMVgaGlfISj-g_ay_H1yFQ'; // public by design; row-level security only allows inserting a request
  var out=f.querySelector('.msg'),btn=f.querySelector('button[type=submit]');
  function show(kind,text){out.className='msg '+kind;out.textContent=text;out.hidden=false;out.focus&&out.focus();}
  f.addEventListener('submit',async function(e){
    e.preventDefault();
    var v=function(n){return (f.elements[n].value||'').trim();};
    if(v('website')){return;} // spam trap
    var d={name:v('name'),email:v('email'),phone:v('phone'),address:v('address'),service:v('service'),away:v('away'),message:v('message')};
    if(!d.name||(!d.email&&!d.phone)){show('err','Add your name and an email or phone number so we can reach you.');return;}
    btn.disabled=true;btn.textContent='Sending…';
    try{
      if(!window.supabase)throw new Error('offline');
      var sb=window.supabase.createClient(SB_URL,SB_KEY,{auth:{persistSession:false,autoRefreshToken:false,detectSessionInUrl:false}});
      var r=await sb.from('leads').insert(d);
      if(r.error)throw r.error;
      f.reset();
      show('ok','Request sent. We’ll call or email you within one business day to set up your walk-through.');
      btn.textContent='Request sent';
    }catch(err){
      btn.disabled=false;btn.textContent='Request a walk-through';
      show('err','Your request didn’t go through. Please call or email us using the details on this page.');
    }
  });
})();

// Hero: twinkling stars over the street and a gentle scroll depth effect.
// Off when the visitor prefers reduced motion.
(function(){
  var hero=document.querySelector('.hero');
  if(!hero||window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var cv=hero.querySelector('.snow'),ctx=cv&&cv.getContext('2d');
  var layers=[].slice.call(hero.querySelectorAll('.street .px'));
  var W=0,H=0,stars=[],run=true,t=0,dpr=Math.min(window.devicePixelRatio||1,2);
  function size(){
    W=hero.clientWidth;H=hero.clientHeight;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);
    stars=[];var n=Math.round(Math.min(70,W/16));
    for(var i=0;i<n;i++)stars.push({x:Math.random()*W,y:Math.random()*H*.85,r:.5+Math.random()*1.3,ph:Math.random()*6.28,sp:.4+Math.random()*1.2,b:.25+Math.random()*.55});
  }
  function tick(){
    if(run){t++;ctx.clearRect(0,0,W,H);ctx.fillStyle='#E6ECF2';
      for(var i=0;i<stars.length;i++){var s=stars[i];ctx.globalAlpha=s.b*(.55+.45*Math.sin(t*.02*s.sp+s.ph));ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,6.283);ctx.fill();}
      ctx.globalAlpha=1;}
    requestAnimationFrame(tick);
  }
  function depth(){
    var y=Math.min(window.scrollY,H);
    layers.forEach(function(g){g.style.transform='translateY('+(y*parseFloat(g.dataset.k||0)*.6)+'px)';});
  }
  if(ctx){size();window.addEventListener('resize',size);
    new IntersectionObserver(function(e){run=e[0].isIntersecting;}).observe(hero);
    document.addEventListener('visibilitychange',function(){run=!document.hidden;});
    requestAnimationFrame(tick);}
  window.addEventListener('scroll',depth,{passive:true});depth();
})();
