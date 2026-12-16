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

// Hero: seasonal motion (snow, petals, fireflies or leaves) and a gentle scroll depth effect.
// Off when the visitor prefers reduced motion.
(function(){
  var hero=document.querySelector('.hero');
  if(!hero||window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var season=document.documentElement.dataset.season||'winter';
  var cv=hero.querySelector('.snow'),ctx=cv&&cv.getContext('2d');
  var layers=[].slice.call(hero.querySelectorAll('.street .px'));
  var W=0,H=0,parts=[],run=true,t=0,dpr=Math.min(window.devicePixelRatio||1,2);
  var LEAF=['#C9662F','#D9A13F','#A8452A','#B8612E'];
  var S={
    winter:{n:function(){return Math.min(60,W/20);},mk:function(any){var z=Math.random();return{x:Math.random()*W,y:any?Math.random()*H:-6,r:.8+z*2.2,v:.25+z*.9,d:Math.random()*6.28,a:.25+z*.45};},
      step:function(f){f.y+=f.v;f.d+=.01;f.x+=Math.sin(f.d)*.3;return f.y<H+6;},
      draw:function(f){ctx.globalAlpha=f.a;ctx.fillStyle='#EEF2F5';ctx.beginPath();ctx.arc(f.x,f.y,f.r,0,6.283);ctx.fill();}},
    spring:{n:function(){return Math.min(26,W/45);},mk:function(any){var z=Math.random();return{x:Math.random()*W,y:any?Math.random()*H:-8,r:2+z*2.2,v:.25+z*.45,d:Math.random()*6.28,rot:Math.random()*6.28,a:.45+z*.4};},
      step:function(f){f.y+=f.v;f.d+=.015;f.x+=Math.sin(f.d)*.7+.15;f.rot+=.02;return f.y<H+8;},
      draw:function(f){ctx.globalAlpha=f.a;ctx.fillStyle='#EDB6C6';ctx.save();ctx.translate(f.x,f.y);ctx.rotate(f.rot);ctx.beginPath();ctx.ellipse(0,0,f.r*1.5,f.r*.8,0,0,6.283);ctx.fill();ctx.restore();}},
    summer:{n:function(){return Math.min(40,W/28);},mk:function(){return{x:Math.random()*W,y:H*(.45+Math.random()*.5),r:1.6+Math.random()*1.4,d:Math.random()*6.28,ph:Math.random()*6.28,sp:.6+Math.random()*.8};},
      step:function(f){f.d+=.008;f.x+=Math.cos(f.d*1.3)*.35;f.y+=Math.sin(f.d)*.25;if(f.x<-10)f.x=W+10;if(f.x>W+10)f.x=-10;return true;},
      draw:function(f){var a=Math.max(0,Math.sin(t*.03*f.sp+f.ph));ctx.globalAlpha=a*.9;ctx.fillStyle='#EAF29A';ctx.shadowColor='#EAF29A';ctx.shadowBlur=10;ctx.beginPath();ctx.arc(f.x,f.y,f.r,0,6.283);ctx.fill();ctx.shadowBlur=0;}},
    fall:{n:function(){return Math.min(24,W/48);},mk:function(any){var z=Math.random();return{x:Math.random()*W,y:any?Math.random()*H:-10,r:3+z*3,v:.4+z*.7,d:Math.random()*6.28,rot:Math.random()*6.28,c:LEAF[Math.floor(Math.random()*LEAF.length)],a:.6+z*.35};},
      step:function(f){f.y+=f.v;f.d+=.02;f.x+=Math.sin(f.d)*1.1;f.rot+=.04;return f.y<H+10;},
      draw:function(f){ctx.globalAlpha=f.a;ctx.fillStyle=f.c;ctx.save();ctx.translate(f.x,f.y);ctx.rotate(f.rot);ctx.beginPath();ctx.ellipse(0,0,f.r*1.6,f.r*.7,0,0,6.283);ctx.fill();ctx.restore();}}
  }[season]||null;
  function size(){
    W=hero.clientWidth;H=hero.clientHeight;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);
    parts=[];var n=Math.round(S.n());for(var i=0;i<n;i++)parts.push(S.mk(true));
  }
  function tick(){
    if(run){t++;ctx.clearRect(0,0,W,H);
      for(var i=0;i<parts.length;i++){if(!S.step(parts[i])){parts[i]=S.mk(false);continue;}S.draw(parts[i]);}
      ctx.globalAlpha=1;}
    requestAnimationFrame(tick);
  }
  function depth(){
    var y=Math.min(window.scrollY,H);
    layers.forEach(function(g){g.style.transform='translateY('+(y*parseFloat(g.dataset.k||0)*.6)+'px)';});
  }
  if(ctx&&S){size();window.addEventListener('resize',size);
    new IntersectionObserver(function(e){run=e[0].isIntersecting;}).observe(hero);
    document.addEventListener('visibilitychange',function(){run=!document.hidden;});
    requestAnimationFrame(tick);}
  window.addEventListener('scroll',depth,{passive:true});depth();
})();
