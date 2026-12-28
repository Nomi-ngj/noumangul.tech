{
const $=i=>document.getElementById(i), calm=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* Light and dark. The head script picks the mode before the page draws; the switch pours the other one over the site */
const root=document.documentElement,sw=$('mode');
const set=(m,keep)=>{root.dataset.mode=m;sw.setAttribute('aria-checked',m==='dark');if(keep)try{localStorage.setItem('mode',m)}catch{}};
set(root.dataset.mode==='dark'?'dark':'light');
matchMedia('(prefers-color-scheme:dark)').addEventListener('change',e=>{let s;try{s=localStorage.getItem('mode')}catch{}if(!s)set(e.matches?'dark':'light')});
sw.addEventListener('click',()=>{const next=root.dataset.mode==='dark'?'light':'dark';
 if(calm||!document.startViewTransition){set(next,1);return}
 const b=sw.getBoundingClientRect(),x=b.left+b.width/2,y=b.top+b.height/2,W=innerWidth,H=innerHeight,far=Math.hypot(Math.max(x,W-x),Math.max(y,H-y));
 /* A blob with a rippling edge: small at the switch, calm and larger than the window at the end */
 const F=30,N=96,frames=Array.from({length:F+1},(_,f)=>{const t=f/F,r=far*1.12*(t*t*(3-2*t)*.75+t*.25),amp=.17*Math.sin(Math.PI*Math.min(1,t*1.08))*(1-t*.55);
  return 'polygon('+Array.from({length:N},(_,i)=>{const a=i/N*Math.PI*2,w=r*(1+amp*(Math.sin(a*5+t*7)*.5+Math.sin(a*9-t*9)*.28+Math.sin(a*3+t*4)*.4));return `${(x+Math.cos(a)*w).toFixed(1)}px ${(y+Math.sin(a)*w).toFixed(1)}px`}).join()+')'});
 root.classList.add('flow');
 const v=document.startViewTransition(()=>set(next,1));
 v.ready.then(()=>root.animate({clipPath:frames},{duration:1100,easing:'linear',fill:'both',pseudoElement:'::view-transition-new(root)'})).catch(()=>{});
 v.finished.finally(()=>root.classList.remove('flow'))});

/* Home: the phone */
if($('pager')){
const P=JSON.parse($('icons').textContent), R='Read the project';
/* [label, name, colour, role and years, what it is, icon, link, link text], written by source/build.py */
const apps=JSON.parse($('projects').textContent), PER=16;
const dock=[
 ['Jadeed Dawaa','Jadeed Dawaa','#7a1a35','Website','A herbal store in English and Urdu.','bag','web-jadeed-dawaa.html',R],
 ['ASLI Herbals','ASLI Herbals','#1f4a37','Website','A one-product hair oil store.','leaf','web-asli-herbals.html',R],
 ['Apps','All my apps','#c43a1b','iOS, 2015 to today','See every app in one list.','phone','apps.html','Open the list'],
 ['Contact','Say hello','#3a49c9','Freelance, business or full-time','Tell me what you want built.','mail','contact.html','Contact me']];
const svg=k=>`<svg class="g" viewBox="0 0 24 24" aria-hidden="true">${P[k]}</svg>`;
const icon=(a,i,s)=>`<button class="ic" type="button" data-s="${s}" data-i="${i}" aria-label="Open ${a[1]}"><b style="background:${a[2]}">${svg(a[5])}</b>${a[0]}</button>`;
const pager=$('pager'),pages=Math.ceil(apps.length/PER);
pager.innerHTML=Array.from({length:pages},(_,p)=>`<div class="grid">${apps.slice(p*PER,p*PER+PER).map((a,i)=>icon(a,p*PER+i,0)).join('')}</div>`).join('');
$('dots').innerHTML=Array.from({length:pages},(_,p)=>`<button type="button" aria-label="Screen ${p+1} of ${pages}"></button>`).join('');
$('dock').innerHTML=dock.map((a,i)=>icon(a,i,1)).join('');
const app=$('app'),scr=$('screen');let from=null,timer;
/* First load: icons fly in from outside the screen and spring into place, then the dock rises.
   Starts when the phone is in view, and is skipped when coming back from another page of the site. */
const nav=performance.getEntriesByType('navigation')[0],back=nav&&nav.type!=='reload'&&document.referrer.startsWith(location.origin+'/')&&!window.PREVIEW;
if(!calm&&!back){
 [...pager.firstElementChild.children].forEach((b,i)=>{const c=i%4-1.5,r=(i>>2)-1.5;b.style.setProperty('--x',c*130+'px');b.style.setProperty('--y',r*150+'px');b.style.setProperty('--r',c*14+'deg');b.style.setProperty('--d',(200+(Math.abs(c)+Math.abs(r))*110+i*28)+'ms')});
 [...$('dock').children].forEach((b,i)=>b.style.setProperty('--d',(1050+i*80)+'ms'));
 scr.classList.add('wait');
 const io=new IntersectionObserver(e=>{if(e.some(x=>x.isIntersecting)){scr.classList.replace('wait','fly');io.disconnect()}},{threshold:.3});io.observe(scr);
}
/* Opens out of the icon and closes back into it, like iOS */
const toIcon=()=>{const b=from.querySelector('b');let x=0,y=0,e=b;while(e&&e!==scr){x+=e.offsetLeft;y+=e.offsetTop;e=e.offsetParent}if(pager.contains(b))x-=pager.scrollLeft;return `translate(${x}px,${y}px) scale(${b.offsetWidth/scr.offsetWidth},${b.offsetHeight/scr.offsetHeight})`};
function open(btn){clearTimeout(timer);from=btn;const a=(btn.dataset.s==='1'?dock:apps)[btn.dataset.i];
 const h=a[6]?(window.PREVIEW?'#'+a[6].replace('.html',''):a[6]):'';
 app.style.background=a[2];
 app.innerHTML=`${svg(a[5])}<div class="big">${a[1]}</div><p class="meta">${a[3]}</p><p>${a[4]}</p>${h?`<a href="${h}">${a[7]}</a>`:''}<button class="home" type="button">Back to home screen</button>`;
 app.hidden=false;app.style.transition='none';app.style.transform=toIcon();app.style.opacity=calm?1:.4;app.offsetWidth;app.style.transition='';app.style.transform='none';app.style.opacity=1;
 app.querySelector('.home').focus({preventScroll:true})}
function close(){if(app.hidden)return;app.style.transform=toIcon();app.style.opacity=0;timer=setTimeout(()=>app.hidden=true,calm?0:330);from.focus({preventScroll:true})}
/* Swipe between screens: touch and trackpad scroll natively, a mouse can drag, dots and arrow keys also work */
const at=()=>Math.round(pager.scrollLeft/pager.clientWidth),go=p=>pager.scrollTo({left:Math.max(0,Math.min(pages-1,p))*pager.clientWidth,behavior:calm?'auto':'smooth'});
const mark=()=>[...$('dots').children].forEach((d,i)=>i===at()?d.setAttribute('aria-current','true'):d.removeAttribute('aria-current'));mark();
pager.addEventListener('scroll',mark,{passive:true});
$('dots').addEventListener('click',e=>{const i=[...$('dots').children].indexOf(e.target.closest('button'));if(i>=0)go(i)});
let drag=null,moved=false,snap;
pager.addEventListener('pointerdown',e=>{moved=false;if(e.pointerType==='mouse'&&e.button===0){clearTimeout(snap);drag={x:e.clientX,l:pager.scrollLeft,p:at(),t:e.timeStamp}}});
addEventListener('pointermove',e=>{if(!drag)return;const d=e.clientX-drag.x;if(!moved&&Math.abs(d)>6){moved=true;pager.classList.add('drag')}if(moved)pager.scrollLeft=drag.l-d});
const drop=e=>{if(!drag)return;const d=e.clientX-drag.x,q=Math.abs(d)>pager.clientWidth*.3||(Math.abs(d)>30&&e.timeStamp-drag.t<300);if(moved){go(drag.p+(q?-Math.sign(d):0));snap=setTimeout(()=>pager.classList.remove('drag'),calm?0:500)}drag=null};
addEventListener('pointerup',drop);addEventListener('pointercancel',drop);
pager.addEventListener('dragstart',e=>e.preventDefault());
scr.addEventListener('keydown',e=>{if(app.hidden&&(e.key==='ArrowRight'||e.key==='ArrowLeft')){e.preventDefault();go(at()+(e.key==='ArrowRight'?1:-1))}});
scr.addEventListener('click',e=>{if(moved){moved=false;return}const b=e.target.closest('.ic');if(b)open(b);else if(e.target.closest('.home'))close()});
scr.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
const tick=()=>{$('clock').textContent=new Date().toLocaleTimeString([],{hour:'numeric',minute:'2-digit'}).replace(/\s?[AP]M/i,'')};tick();setInterval(tick,20000);

/* The name: letters near the pointer stretch and the others give way */
const lines=[...document.querySelectorAll('#name span')].map(s=>{s.innerHTML=[...s.textContent].map(c=>`<i>${c}</i>`).join('');return [...s.children]});
const shape=(els,c,amt)=>{const n=els.length,w=els.map((_,i)=>Math.exp(-((i-c)**2)/1.1)),m=w.reduce((a,b)=>a+b)/n;els.forEach((e,i)=>e.style.fontVariationSettings=`"wdth" ${Math.max(50,Math.min(150,90+amt*(w[i]-m)*62)).toFixed(1)}`)};
if(!calm){let tx=0,x=-1,amt=0,ta=0,run=false,over=false,intro=performance.now();
 const step=t=>{const k=(t-intro)/2600;if(k<1){tx=k*1.3-.15;ta=1}else if(!over)ta=0;x+=(tx-x)*.12;amt+=(ta-amt)*.08;lines.forEach(l=>shape(l,x*l.length-.5,amt));if(k<1||over||amt>.005)requestAnimationFrame(step);else run=false};
 const start=()=>{if(!run){run=true;requestAnimationFrame(step)}};start();
 $('name').addEventListener('pointermove',e=>{const l=lines[0][0].getBoundingClientRect().left,r=lines[0].at(-1).getBoundingClientRect().right;over=true;intro=-1e4;ta=1;tx=(e.clientX-l)/(r-l);start()});
 $('name').addEventListener('pointerleave',()=>{over=false;ta=0});
 $('name').addEventListener('click',()=>{over=false;intro=performance.now();start()})}
}

/* Project names widen as they cross the middle of the screen */
if(!calm){const f=[...document.querySelectorAll('.band')];let q=false;
 const sc=()=>{q=false;f.forEach(e=>{const r=e.getBoundingClientRect(),d=Math.abs(r.top+r.height/2-innerHeight/2)/(innerHeight*.6);e.style.setProperty('--w',(62+44*Math.max(0,1-d)).toFixed(1))})};
 if(f.length){addEventListener('scroll',()=>{if(!q){q=true;requestAnimationFrame(sc)}},{passive:true});addEventListener('resize',sc);sc()}}

/* Apps: filter the list */
if($('filters'))$('filters').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 for(const x of $('filters').children)x.setAttribute('aria-pressed',x===b);
 for(const l of $('list').children)l.hidden=b.dataset.f!=='all'&&l.dataset.c!==b.dataset.f});

/* About: current jobs run to today, bars grow when seen */
if($('tl')){const d=new Date(),n=Math.min(2027,d.getFullYear()+d.getMonth()/12);for(const i of document.querySelectorAll('.track i[data-now]'))i.style.width=(n-i.dataset.now)/12*100+'%';
 const seen=new IntersectionObserver(e=>{if(e.some(x=>x.isIntersecting)){$('tl').classList.add('go');seen.disconnect()}},{threshold:.15});seen.observe($('tl'))}

/* Contact: only when an email was set at build time */
if($('copy'))$('copy').addEventListener('click',async e=>{const b=e.currentTarget;try{await navigator.clipboard.writeText($('mail').textContent.trim());b.textContent='Email copied'}catch{const r=document.createRange();r.selectNodeContents($('mail'));const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Email selected, now copy it'}setTimeout(()=>b.textContent='Copy email',2200)});
}
