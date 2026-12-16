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
