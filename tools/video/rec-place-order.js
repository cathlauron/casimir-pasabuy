// Tutorial video: "Place my order" update (Dec 31, 2026). Frame-by-frame, 9:16 1080x1920, 30 fps.
// Uses the local copy of the site; Firestore + Apps Script calls are faked so no real order is created.
const {chromium}=require('playwright-core');const fs=require('fs');const path=require('path');
const FM=path.join(__dirname,'node_modules/@fontsource');
const OUT=path.join(__dirname,'frames'); fs.rmSync(OUT,{recursive:true,force:true}); fs.mkdirSync(OUT);
const W=360,H=640,DSF=3;
const fontCss=[['Fredoka',500],['Fredoka',600],['Fredoka',700],['Nunito',400],['Nunito',600],['Nunito',700],['Nunito',800]]
 .map(([f,w])=>`@font-face{font-family:${f};font-weight:${w};font-display:block;src:url(http://localhost:8765/__fonts/${f.toLowerCase()}/files/${f.toLowerCase()}-latin-${w}-normal.woff2)}`).join('\n');
let n=0; const marks=[];
(async()=>{
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'});
const ctx=await b.newContext({viewport:{width:W,height:H},deviceScaleFactor:DSF});
const p=await ctx.newPage();
await p.route('**/fonts.googleapis.com/**',r=>r.fulfill({status:200,contentType:'text/css',body:fontCss}));
await p.route('**/fonts.gstatic.com/**',r=>r.abort());
await p.route('**/__fonts/**',r=>{const f=path.join(FM,r.request().url().split('/__fonts/')[1]);r.fulfill({status:200,contentType:'font/woff2',body:fs.readFileSync(f)})});
await p.route('**/documents/orderInbox**',r=>r.fulfill({status:200,contentType:'application/json',body:'{}'}));
await p.route('**/documents/status/**',r=>r.fulfill({status:404,contentType:'application/json',body:'{}'}));
await p.route('**/documents/reviews**',r=>r.fulfill({status:200,contentType:'application/json',body:'{"documents":[]}'}));
await p.route('**/script.google.com/**',r=>r.fulfill({status:200,body:'ok'}));
await p.route('**/accounts.google.com/**',r=>r.abort());
await p.addInitScript(()=>{try{Object.defineProperty(navigator,'clipboard',{value:{writeText:async()=>{}},configurable:true})}catch(e){}});
await p.goto('http://localhost:8765/index.html');
await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(800);
await p.evaluate(()=>{
  const st=document.createElement('style');st.textContent=`
  #cap{position:fixed;left:50%;top:16px;transform:translateX(-50%);z-index:9999;background:rgba(58,47,54,.93);color:#fff;font:800 15px/1.3 Nunito;padding:10px 18px;border-radius:999px;white-space:nowrap;box-shadow:0 4px 14px rgba(0,0,0,.2)}
  #cap b{color:#ffb8cf}
  #tap{position:fixed;z-index:9998;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(217,67,122,.28);border:3px solid rgba(217,67,122,.9);pointer-events:none;display:none}
  #newbadge{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);z-index:9997;background:#fff;border-radius:26px;padding:26px 24px;width:300px;text-align:center;box-shadow:0 18px 50px rgba(0,0,0,.25);font-family:Nunito}
  #newbadge .t{font:700 30px/1.1 Fredoka;color:#d9437a;margin:6px 0 10px}#newbadge p{margin:0;color:#5b4b55;font-size:15.5px;line-height:1.4}#newbadge .e{font-size:44px}
  #newbadge .pill{display:inline-block;margin-top:14px;background:#dff3e6;color:#2f7a52;font-weight:800;border-radius:999px;padding:7px 14px;font-size:14px}
  html{scroll-behavior:auto!important}`;document.head.appendChild(st);
  const c=document.createElement('div');c.id='cap';c.style.opacity=0;document.body.appendChild(c);
  const t=document.createElement('div');t.id='tap';document.body.appendChild(t);
  document.addEventListener('click',e=>{const a=e.target.closest('a[target=_blank]');if(a)e.preventDefault()},true);
});
const frame=async()=>{await p.screenshot({path:path.join(OUT,String(n++).padStart(5,'0')+'.jpg'),type:'jpeg',quality:92});};
const hold=async(f)=>{for(let i=0;i<f;i++)await frame();};
const cap=async(html,f=0)=>{marks.push([n/30,html.replace(/<[^>]+>/g,'')]);await p.evaluate(h=>{const c=document.getElementById('cap');c.innerHTML=h;c.style.opacity=h?1:0},html);if(f)await hold(f);};
const ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
const scrollTo=async(target,f=24)=>{const y0=await p.evaluate(()=>scrollY);const y1=typeof target==='number'?target:await p.evaluate(([s,off])=>{const el=document.querySelector(s);return el.getBoundingClientRect().top+scrollY-off},target);
  for(let i=1;i<=f;i++){await p.evaluate(y=>window.scrollTo(0,y),y0+(y1-y0)*ease(i/f));await frame();}};
const tap=async(sel,act)=>{const box=await p.locator(sel).first().boundingBox();const x=box.x+box.width/2,y=box.y+box.height/2;
  for(let i=0;i<6;i++){await p.evaluate(([x,y,s])=>{const t=document.getElementById('tap');t.style.display='block';t.style.left=x+'px';t.style.top=y+'px';t.style.transform=`scale(${s})`},[x,y,0.6+i*0.08]);await frame();}
  await (act?act():p.locator(sel).first().click()); await p.waitForTimeout(120);
  for(let i=0;i<6;i++){await p.evaluate(o=>{document.getElementById('tap').style.opacity=o},1-i*0.18);await frame();}
  await p.evaluate(()=>{const t=document.getElementById('tap');t.style.display='none';t.style.opacity=1});};
const type=async(sel,text,step=2)=>{for(let i=0;i<text.length;i+=step){await p.evaluate(([s,v])=>{const e=document.querySelector(s);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))},[sel,text.slice(0,i+step)]);await frame();}};
const set=async(sel,v)=>p.evaluate(([s,v])=>{const e=document.querySelector(s);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))},[sel,v]);

// 1. Intro card
await p.evaluate(()=>{const d=document.createElement('div');d.id='newbadge';d.innerHTML='<div class="e">💌</div><div class="t">New update!</div><p>Ordering just got easier.<br>No more copy-paste.<br>Just tap <b>Place my order</b>.</p><div class="pill">✅ Saved to us right away</div>';document.body.appendChild(d)});
await cap('',0); await hold(110);
await p.evaluate(()=>document.getElementById('newbadge').remove());
// 2. Pick items
await cap('<b>1</b> · Pick your items');
await scrollTo(['#shop',8],30); await hold(20);
await scrollTo(['button[data-k="randoll"][data-d="1"]',380],26);
await tap('button[data-k="randoll"][data-d="1"]'); await hold(14);
await scrollTo(['button[data-k="bag"][data-d="1"]',380],24);
await tap('button[data-k="bag"][data-d="1"]'); await hold(24);
// 3. Details
await cap('<b>2</b> · Fill in your details');
await scrollTo(['#f-name',150],30); await hold(6);
await type('#f-name','Sample Buyer'); await type('#f-handle','@samplebuyer'); await type('#f-mobile','0917 123 4567',3); await hold(10);
await scrollTo(['#f-street',150],22);
await type('#f-street','123 Sampaguita St.',3); await type('#f-brgy','San Juan',3); await type('#f-city','General Trias',3);
await set('#f-prov','Cavite'); await set('#f-zip','4107'); await frame(); await hold(10);
await scrollTo(['#f-gname',200],24); await type('#f-gname','Sample Buyer',3); await hold(14);
// 4. Checkboxes + review
await cap('<b>3</b> · Tick both boxes');
await scrollTo(['#c1',260],24);
await tap('label.check:has(#c1)'); await tap('label.check:has(#c2)'); await hold(14);
await cap('<b>4</b> · Tap <b>Review &amp; send</b>');
await scrollTo(['#form button[type=submit]',420],18); await hold(8);
await tap('#form button[type=submit]'); await hold(26);
// 5. Place my order
await cap('<b>5</b> · Tap <b>✅ Place my order</b>');
await hold(16); await tap('#place'); await p.waitForTimeout(500); await hold(10);
await cap('Done! We got your order 🎉',60);
// 6. DM code
await cap('<b>6</b> · Send us your <b>order code</b>');
await p.evaluate(()=>{const b=document.querySelector('#modal .box');b.scrollTop=0}); await hold(8);
const boxScroll=async(sel,f=20)=>{const [s0,s1]=await p.evaluate(s=>{const b=document.querySelector('#modal .box');const el=document.querySelector(s);return [b.scrollTop,b.scrollTop+el.getBoundingClientRect().top-260]},sel);
  for(let i=1;i<=f;i++){await p.evaluate(y=>{document.querySelector('#modal .box').scrollTop=y},s0+(s1-s0)*ease(i/f));await frame();}};
await boxScroll('#go-ig'); await hold(10);
await tap('#go-ig'); await hold(20);
await cap('Paste it in our DMs &amp; send 📩',60);
await cap('We confirm, then you pay 💸',60);
// 7. Track
await cap('Track your order anytime 📦');
await tap('#close'); await hold(6);
await scrollTo(0,30); await hold(8);
await tap('a[href="#order"]'); await p.waitForTimeout(500); await hold(10);
await scrollTo(['#stcode',200],20); await type('#stcode','CSB-XXXXX',3); await hold(36);
// 8. Outro
await scrollTo(0,30);
await p.evaluate(()=>{const d=document.createElement('div');d.id='newbadge';d.innerHTML='<div class="e">🛍️</div><div class="t">Order now!</div><p>cathlauron.github.io/<br>casimir-pasabuy</p><div class="pill">Link in bio · @csmrzrzr</div>';document.body.appendChild(d)});
await cap('',0); await hold(100);
fs.writeFileSync(path.join(__dirname,'timing.txt'),marks.map(([t,s])=>t.toFixed(1)+'s  '+s).join('\n'));
console.log('frames',n,'secs',(n/30).toFixed(1));
await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
