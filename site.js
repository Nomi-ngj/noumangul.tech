{
const $=i=>document.getElementById(i), calm=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* Home: the phone */
if($('grid')){
const P=JSON.parse($('icons').textContent), R='Read the project';
/* short name, full name, colour, role and years, what it does, icon, link, link text */
const apps=[
 ['DHA','Dubai Health Authority','#0a6e7a','Lead iOS developer, 2023 to 2024','Led the revamp of the health authority\u2019s app.','heart','app-dha.html',R],
 ['My TRA','My TRA','#4632c8','Team lead, 2021 to 2023','UAE telecom services in Arabic and English, with UAE Pass sign-in.','signal','app-my-tra.html',R],
 ['COVID-19','COVID-19 UAE','#b5301a','Ministry of Health UAE, 2021 to 2023','Contact tracing over Bluetooth. Built in one week.','shield','app-covid-19-uae.html',R],
 ['Thahabi','Thahabi','#8a5b00','Lead iOS developer, 2024 to today','Buy and sell gold and jewellery.','gem','app-thahabi.html',R],
 ['Zabehaty','Zabehaty','#1d6b3a','Oasis Livestock, 2026','Order fresh meat and livestock, choose the cut and get it delivered.','lamb','app-zabehaty.html',R],
 ['Cargoo','Cargoo','#123a7a','2026','Book a vehicle, send goods and track them to the door.','truck','app-cargoo.html',R],
 ['iPowerUp','iPowerUp','#7a5200','2026','Controls a solar charging phone case over Bluetooth.','power','app-ipowerup.html',R],
 ['Priv\u00e9','Priv\u00e9','#33407a','2021 to 2022','A brand app for a sustainable denim maker.','jeans'],
 ['Doctor','Virtual Doctor','#1d5fbf','Ministry of Health UAE, 2020','Video and audio calls for booked appointments, using Cisco Jabber.','video'],
 ['Pillway','Pillway','#a3206a','2019 to 2020','A Canadian pharmacy app with medication reminders and refills.','pill'],
 ['Cloudamart','Cloudamart','#0c6b45','2019 to 2020','Shops, groceries, pharmacy, food and rides, with separate agent and vendor apps.','cart'],
 ['Link Vet','Link Vet','#7a3f12','2019 to 2020','Text and video access to certified vets and trainers.','paw'],
 ['Minivnt','Minivnt','#6a2a9c','2018 to 2019','Plan small events, sell tickets and see guests arrive on a map.','cal'],
 ['Hearsay','Hearsay Pro and Assist','#260a20','2021','A pair of apps that pass live messages to a performer on stage.','chat'],
 ['Races','RaceMapps','#a1261f','2019','Find motorsport events near or far.','flag'],
 ['Driver','Cloud Driver','#22566e','2021 to 2022','Rides and parcel deliveries for drivers.','car']];
const dock=[
 ['Jadeed Dawaa','Jadeed Dawaa','#7a1a35','Website','A herbal store in English and Urdu.','bag','web-jadeed-dawaa.html',R],
 ['ASLI Herbals','ASLI Herbals','#1f4a37','Website','A one-product hair oil store.','leaf','web-asli-herbals.html',R],
 ['Apps','All my apps','#c43a1b','iOS, 2015 to today','See every app in one list.','phone','apps.html','Open the list'],
 ['Contact','Say hello','#3a49c9','Freelance, business or full-time','Tell me what you want built.','mail','contact.html','Contact me']];
const svg=k=>`<svg class="g" viewBox="0 0 24 24" aria-hidden="true">${P[k]}</svg>`;
const icon=(a,i,s)=>`<button class="ic" type="button" data-s="${s}" data-i="${i}" aria-label="Open ${a[1]}"><b style="background:${a[2]}">${svg(a[5])}</b>${a[0]}</button>`;
$('grid').innerHTML=apps.map((a,i)=>icon(a,i,0)).join('');$('dock').innerHTML=dock.map((a,i)=>icon(a,i,1)).join('');
const app=$('app'),scr=$('screen');let from=null,timer;
/* First load: icons fly in from outside the screen and spring into place, then the dock rises.
   Starts when the phone is in view, and is skipped when coming back from another page of the site. */
const nav=performance.getEntriesByType('navigation')[0],back=nav&&nav.type!=='reload'&&document.referrer.startsWith(location.origin+'/')&&!window.PREVIEW;
if(!calm&&!back){
 [...$('grid').children].forEach((b,i)=>{const c=i%4-1.5,r=(i>>2)-1.5;b.style.setProperty('--x',c*130+'px');b.style.setProperty('--y',r*150+'px');b.style.setProperty('--r',c*14+'deg');b.style.setProperty('--d',(200+(Math.abs(c)+Math.abs(r))*110+i*28)+'ms')});
 [...$('dock').children].forEach((b,i)=>b.style.setProperty('--d',(1050+i*80)+'ms'));
 scr.classList.add('wait');
 const io=new IntersectionObserver(e=>{if(e.some(x=>x.isIntersecting)){scr.classList.replace('wait','fly');io.disconnect()}},{threshold:.3});io.observe(scr);
}
/* Opens out of the icon and closes back into it, like iOS */
const toIcon=()=>{const b=from.querySelector('b');let x=0,y=0,e=b;while(e&&e!==scr){x+=e.offsetLeft;y+=e.offsetTop;e=e.offsetParent}return `translate(${x}px,${y}px) scale(${b.offsetWidth/scr.offsetWidth},${b.offsetHeight/scr.offsetHeight})`};
function open(btn){clearTimeout(timer);from=btn;const a=(btn.dataset.s==='1'?dock:apps)[btn.dataset.i];
 const h=a[6]?(window.PREVIEW?'#'+a[6].replace('.html',''):a[6]):'';
 app.style.background=a[2];
 app.innerHTML=`${svg(a[5])}<div class="big">${a[1]}</div><p class="meta">${a[3]}</p><p>${a[4]}</p>${h?`<a href="${h}">${a[7]}</a>`:''}<button class="home" type="button">Back to home screen</button>`;
 app.hidden=false;app.style.transition='none';app.style.transform=toIcon();app.style.opacity=calm?1:.4;app.offsetWidth;app.style.transition='';app.style.transform='none';app.style.opacity=1;
 app.querySelector('.home').focus({preventScroll:true})}
function close(){if(app.hidden)return;app.style.transform=toIcon();app.style.opacity=0;timer=setTimeout(()=>app.hidden=true,calm?0:330);from.focus({preventScroll:true})}
scr.addEventListener('click',e=>{const b=e.target.closest('.ic');if(b)open(b);else if(e.target.closest('.home'))close()});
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
