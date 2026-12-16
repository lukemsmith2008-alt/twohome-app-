/* Hearth visit report PDF, shared by the team app (index.html) and the client portal (portal.html).
   renderReportPDF(jsPDF, R, getPhoto) draws the report and returns a PDF Blob.
   R is a plain report object:
     { id, dateLabel, address, client, plan, started, finished, duration, by, nextVisit,
       items:[{area,label,status,note,photos:[{id,time,tag}]}],
       arrival:[photo], walk:[photo], departure:[photo],
       biz:{biz,phone,email}, approveText }
   getPhoto(id) resolves to a JPEG data URL (or null if the photo is not available). */
(function(){
const C={dark:'#1A2230',teal:'#2B5876',org:'#B8541C',orgbg:'#FFF1E6',red:'#B42318',redbg:'#FDECEA',green:'#1E7B4F',greenbg:'#E6F4EC',mist:'#E6E9EE',line:'#D3D2CA',txt:'#1E2533',mut:'#566070',sand:'#F4F5F2',peach:'#F2C46D',pale:'#C3CDD8'};
const flaggedOf=R=>R.items.filter(i=>i.status==='soon'||i.status==='urgent');
function headline(R){const fl=flaggedOf(R);if(fl.some(i=>i.status==='urgent'))return {t:'Action needed',s:'We found an urgent issue at your home and will call you to discuss next steps.',bg:C.redbg,fg:C.red};
  if(fl.length)return {t:'Your home is secure',s:`We noticed ${fl.length} item${fl.length>1?'s':''} that will need attention soon. Details and photos are below.`,bg:C.orgbg,fg:C.org};
  return {t:'Your home is secure',s:'Everything we checked today is in good condition. No action is needed.',bg:C.greenbg,fg:C.green};}

/* Shrink a photo Blob onto a 4:3 canvas and return a JPEG data URL. */
async function photoBlobToData(blob){
  if(!blob) return null;
  const bmp=await createImageBitmap(blob);
  const W=1000,H=750; const cv=document.createElement('canvas');cv.width=W;cv.height=H;
  const g=cv.getContext('2d'); g.fillStyle='#EEF0F3'; g.fillRect(0,0,W,H);
  const sc=Math.min(W/bmp.width,H/bmp.height); const w=bmp.width*sc,h=bmp.height*sc;
  g.drawImage(bmp,(W-w)/2,(H-h)/2,w,h);
  return cv.toDataURL('image/jpeg',.8);
}

async function renderReportPDF(jsPDF,R,getPhoto){
  const biz=R.biz||{}; const bizName=biz.biz||'Hearth Home Watch & Concierge';
  const doc=new jsPDF({unit:'pt',format:'letter'}); const W=612,H=792,M=46,CW=W-2*M, BOT=H-56;
  let y=0;
  const fill=c=>doc.setFillColor(c), col=c=>doc.setTextColor(c), draw=c=>doc.setDrawColor(c);
  const font=(s,w='normal')=>{doc.setFont('helvetica',w);doc.setFontSize(s);};
  const T=(t,x,yy,o)=>doc.text(Array.isArray(t)?t:String(t),x,yy,o);
  const wrap=(t,w)=>doc.splitTextToSize(String(t||''),w);
  const contHead=()=>{fill(C.dark);doc.rect(0,0,W,30,'F');font(8.5,'bold');col(C.peach);T(bizName.toUpperCase(),M,19);font(8.5);col(C.pale);T(`${R.address||''}  ·  ${R.dateLabel||''}`,W-M,19,{align:'right'});y=54;};
  const ensure=n=>{if(y+n>BOT){doc.addPage();contHead();}};
  const section=(t,next=0)=>{ensure(32+next);font(10,'bold');col(C.teal);T(t.toUpperCase(),M,y+10,{charSpace:.8});draw(C.line);doc.setLineWidth(.8);doc.line(M,y+17,W-M,y+17);y+=30;};
  const pill=(txt,x,yy,bg,fg)=>{font(7.5,'bold');const w=doc.getTextWidth(txt)+12;fill(bg);doc.roundedRect(x,yy-9,w,13,6.5,6.5,'F');col(fg);T(txt,x+6,yy);return w;};
  const imgCache={}; const img=async id=>{if(!(id in imgCache)){try{imgCache[id]=await getPhoto(id);}catch(e){imgCache[id]=null;}}return imgCache[id];};
  const photo=async(p,x,yy,w,cap)=>{const d=await img(p.id);const hh=w*.75;if(d){doc.addImage(d,'JPEG',x,yy,w,hh,undefined,'FAST');}else{fill(C.mist);doc.rect(x,yy,w,hh,'F');font(8);col(C.mut);T('Photo not available',x+w/2,yy+hh/2,{align:'center'});}draw(C.line);doc.setLineWidth(.6);doc.rect(x,yy,w,hh);if(cap){font(8);col(C.mut);T(cap,x,yy+hh+11);}};

  /* --- cover header --- */
  fill(C.dark);doc.rect(0,0,W,128,'F');
  font(9,'bold');col(C.peach);T(bizName.toUpperCase(),M,42,{charSpace:1.2});
  font(24,'bold');col('#FFFFFF');T('Home Watch Visit Report',M,74);
  font(11);col(C.pale);T(R.address||'',M,96);
  font(8.5,'bold');col(C.peach);T('REPORT',W-M,42,{align:'right',charSpace:1});
  font(11,'bold');col('#FFFFFF');T('#'+String(R.id||'').slice(0,6).toUpperCase(),W-M,58,{align:'right'});
  font(9);col(C.pale);T(R.dateLabel||'',W-M,74,{align:'right'});
  y=152;

  /* --- details grid --- */
  const det=[['Client',R.client||''],['Plan',R.plan||''],['Visit date',R.dateLabel||''],['Time on site',`${R.started||''} – ${R.finished||''}${R.duration?'  ('+R.duration+')':''}`],['Checked by',R.by||bizName],['Next visit',R.nextVisit||'As scheduled']];
  fill('#FFFFFF');draw(C.line);doc.setLineWidth(.8);doc.roundedRect(M,y,CW,92,6,6,'FD');
  det.forEach(([k,val],i)=>{const cx=M+16+(i%3)*(CW/3),cy=y+24+Math.floor(i/3)*40;font(7.5,'bold');col(C.mut);T(k.toUpperCase(),cx,cy,{charSpace:.6});font(10.5,'bold');col(C.txt);T(wrap(val,CW/3-24)[0]||'',cx,cy+15);});
  y+=110;

  /* --- status summary --- */
  const hl=headline(R); const fl=flaggedOf(R).sort(a=>a.status==='urgent'?-1:1); const done=R.items.filter(i=>i.status==='done'); const ok=R.items.filter(i=>i.status==='ok');
  const sLines=wrap(hl.s,CW*0.55);
  const bh=Math.max(78,36+sLines.length*13);
  fill(hl.bg);doc.roundedRect(M,y,CW,bh,6,6,'F');
  font(14,'bold');col(hl.fg);T(hl.t,M+18,y+28);font(10);col(C.txt);T(sLines,M+18,y+46);
  const tiles=[[ok.length+done.length,'Checks passed'],[done.length,'Serviced'],[fl.length,'Need attention']];
  const tw=62; tiles.forEach(([n,l],i)=>{const tx=M+CW-18-(3-i)*tw-(2-i)*8+8;fill('#FFFFFF');doc.roundedRect(tx,y+14,tw,bh-28,5,5,'F');font(18,'bold');col(i===2&&n?hl.fg:C.dark);T(String(n),tx+tw/2,y+14+(bh-28)/2+2,{align:'center'});font(7);col(C.mut);T(l,tx+tw/2,y+14+(bh-28)/2+15,{align:'center'});});
  y+=bh+22;

  /* --- arrival & departure --- */
  const ad=[...(R.arrival||[]).slice(0,1).map(p=>[p,`Arrival · ${p.time}`]),...(R.departure||[]).slice(0,1).map(p=>[p,`Departure · ${p.time}`])];
  if(ad.length){const pw=(CW-14)/2;section('Arrival & departure',pw*.75+20);for(const [i,[p,c]] of ad.entries())await photo(p,M+i*(pw+14),y,pw,c);y+=pw*.75+24;}

  /* --- recommendations --- */
  const approve=R.approveText||`To approve, reply to this message${biz.phone?' or call '+biz.phone:''}.`;
  if(fl.length){const recH=i=>{font(10);return 34+wrap(i.note||'See photo.',CW-32).length*13+(i.photos.length?((CW-32-24)/3)*.75+20:0)+26;};section('Recommended service',recH(fl[0]));
    for(const i of fl){const urg=i.status==='urgent';font(10);const nl=wrap(i.note||'See photo.',CW-32);const ph=i.photos.slice(0,3);const pw=(CW-32-24)/3;
      const need=34+nl.length*13+(ph.length?pw*.75+20:0)+26; ensure(need);
      fill(urg?C.redbg:C.orgbg);doc.roundedRect(M,y,CW,need,6,6,'F');
      const pwid=pill(urg?'URGENT':'RECOMMENDED SOON',M+16,y+22,urg?C.red:C.org,'#FFFFFF');
      font(11.5,'bold');col(C.txt);T(i.label,M+16+pwid+8,y+22);
      font(10);col(C.txt);T(nl,M+16,y+40);
      let yy=y+40+nl.length*13; if(ph.length){yy+=4;for(const [k,p] of ph.entries())await photo(p,M+16+k*(pw+12),yy,pw,`Photo · ${p.time}`);yy+=pw*.75+18;}
      font(9,'italic');col(urg?C.red:C.org);T(approve,M+16,yy+6);
      y+=need+12;}
  }

  /* --- serviced --- */
  if(done.length){const spw=(CW-28)/3;section('Serviced today',70+spw*.75);
    for(const i of done){font(10);const nl=wrap(i.note,CW);const pw=spw;const b=i.photos.find(p=>p.tag==='before'),a=i.photos.find(p=>p.tag==='after');
      ensure(20+nl.length*13+(b||a?pw*.75+22:0));
      font(11.5,'bold');col(C.txt);T(i.label,M,y+10);y+=16;if(i.note){font(10);col(C.mut);T(nl,M,y+6);y+=nl.length*13+2;}
      if(b||a){y+=4;if(b)await photo(b,M,y,pw,`Before · ${b.time}`);if(a)await photo(a,M+pw+14,y,pw,`After · ${a.time}`);y+=pw*.75+22;}
      y+=8;}
  }

  /* --- checklist table --- */
  section('Full inspection checklist',84);
  const cw=[CW*.46,CW*.17,CW*.37]; const rowH=(n)=>Math.max(22,10+n*12);
  const headRow=()=>{fill(C.dark);doc.rect(M,y,CW,22,'F');font(8,'bold');col('#FFFFFF');['ITEM','STATUS','NOTES'].forEach((t,k)=>T(t,M+8+cw.slice(0,k).reduce((a,b)=>a+b,0),y+14.5,{charSpace:.6}));y+=22;};
  headRow();
  const SP={ok:['OK',C.greenbg,C.green],done:['SERVICED',C.mist,C.teal],soon:['SOON',C.orgbg,C.org],urgent:['URGENT',C.redbg,C.red]};
  const areas=[...new Set(R.items.map(i=>i.area))];
  for(const a of areas){
    ensure(22+22);fill(C.sand);doc.rect(M,y,CW,20,'F');font(8.5,'bold');col(C.teal);T(String(a||'').toUpperCase(),M+8,y+13.5,{charSpace:.6});y+=20;
    for(const i of R.items.filter(x=>x.area===a)){
      font(9.5);const il=wrap(i.label,cw[0]-14);font(9);const nl=wrap(i.note||'',cw[2]-14);const rh=rowH(Math.max(il.length,nl.length||1));
      if(y+rh>BOT){doc.addPage();contHead();headRow();}
      draw(C.line);doc.setLineWidth(.5);doc.line(M,y+rh,W-M,y+rh);
      font(9.5);col(C.txt);T(il,M+8,y+14);
      const s=SP[i.status]||['—',C.mist,C.mut];pill(s[0],M+cw[0]+8,y+14.5,s[1],s[2]);
      font(9);col(C.mut);T(nl,M+cw[0]+cw[1]+8,y+14);
      y+=rh;}
  }
  y+=16;

  /* --- walk-through --- */
  const walk=R.walk||[];
  if(walk.length){const pw=(CW-28)/3;section('Walk-through photos',pw*.75+24);
    for(let k=0;k<walk.length;k+=3){ensure(pw*.75+24);for(const [j,p] of walk.slice(k,k+3).entries())await photo(p,M+j*(pw+14),y,pw,`Photo · ${p.time}`);y+=pw*.75+24;}}

  /* --- closing note --- */
  font(9);const close=wrap(`Every photo in this report was taken during this visit and is stamped with the date, time and address. The full set is kept on file and is available on request. ${biz.phone||biz.email?`Questions? Contact us at ${[biz.phone,biz.email].filter(Boolean).join(' or ')}.`:''}`,CW-32);
  ensure(30+close.length*12);fill(C.mist);doc.roundedRect(M,y,CW,22+close.length*12,6,6,'F');font(9);col(C.txt);T(close,M+16,y+16);

  /* --- footers --- */
  const n=doc.getNumberOfPages();
  for(let p=1;p<=n;p++){doc.setPage(p);draw(C.line);doc.setLineWidth(.6);doc.line(M,H-38,W-M,H-38);font(8);col(C.mut);
    T([bizName,biz.phone,biz.email].filter(Boolean).join('  ·  '),M,H-24);T(`Page ${p} of ${n}`,W-M,H-24,{align:'right'});}
  return doc.output('blob');
}
window.renderReportPDF=renderReportPDF;
window.photoBlobToData=photoBlobToData;
})();
