/* Moving pictures for the explainer. Each runs only while it is on screen, and each has a Pause button. */
(function(){
'use strict';
var still=matchMedia('(prefers-reduced-motion: reduce)').matches;
var PAL=['#e9c46a','#e7a15a','#dd7f5b','#c9606a','#a4578c','#6f5aa5','#4767b0','#2f5597','#234379','#1b3460','#152a50','#10213f'];
function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e}
function inv(a){var c=0;for(var i=0;i<a.length;i++)for(var j=i+1;j<a.length;j++)if(a[i]>a[j])c++;return c}
function des(a){var c=0;for(var i=0;i+1<a.length;i++)if(a[i]>a[i+1])c++;return c}
function lis(a){var t=[];a.forEach(function(v){var i=0;while(i<t.length&&t[i]<v)i++;t[i]=v});return t.length}
function cyc(a){var s=a.slice().sort(function(x,y){return x-y}),pos={},seen={},c=0;s.forEach(function(v,i){pos[v]=i});
  for(var i=0;i<a.length;i++){if(seen[i])continue;c++;var j=i;while(!seen[j]){seen[j]=1;j=pos[a[j]]}}return c}
function descents(a){var d=[];for(var i=0;i+1<a.length;i++)if(a[i]>a[i+1])d.push(i);return d}
function shuffle(n){var a=[];for(var i=1;i<=n;i++)a.push(i);do{for(i=n-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}}while(inv(a)<n);return a}
function pick(a){return a[Math.floor(Math.random()*a.length)]}

/* a line of marbles that can be rearranged */
function Line(host,opts){opts=opts||{};var box=el('div','line'+(opts.tall?' tall':''));host.appendChild(box);var nodes={};
  function step(){var w=box.clientWidth||520,sz=w<420?28:34;return {sz:sz,gap:Math.min(sz+10,(w-sz)/Math.max(1,(opts.slots||8)-1))}}
  function place(order,fresh){var g=step();order.forEach(function(k,i){var m=nodes[k.id];if(!m){m=el('div','mb'+(fresh?' new':''));m.style.background=k.col;m.textContent=k.text==null?'':k.text;if(k.sub){m.appendChild(el('small',null,k.sub))}box.appendChild(m);nodes[k.id]=m;m.style.left=(i*g.gap)+'px';void m.offsetWidth;m.classList.remove('new')}
      m.style.left=(i*g.gap)+'px';if(k.sub!=null&&m.lastChild&&m.lastChild.tagName==='SMALL')m.lastChild.textContent=k.sub});
    Object.keys(nodes).forEach(function(id){if(!order.some(function(k){return String(k.id)===id})){box.removeChild(nodes[id]);delete nodes[id]}})}
  function hot(ids){Object.keys(nodes).forEach(function(id){nodes[id].classList.toggle('hot',ids.indexOf(+id)>=0||ids.indexOf(id)>=0)})}
  return {place:place,hot:hot,box:box}}
function spark(colour){var s=document.createElementNS('http://www.w3.org/2000/svg','svg');s.setAttribute('class','spark');s.setAttribute('viewBox','0 0 200 30');s.setAttribute('preserveAspectRatio','none');
  var p=document.createElementNS('http://www.w3.org/2000/svg','polyline');p.setAttribute('fill','none');p.setAttribute('stroke',colour);p.setAttribute('stroke-width','2');p.setAttribute('vector-effect','non-scaling-stroke');s.appendChild(p);
  return {svg:s,draw:function(h,max,len){p.setAttribute('points',h.map(function(v,i){return (len>1?i*200/(len-1):0).toFixed(1)+','+(27-24*v/Math.max(1,max)).toFixed(1)}).join(' '))}}}

/* runs a demo's tick while it is on screen and playing */
function runner(fig,tick,ms,reset){var on=true,vis=false,timer=0;var ctl=el('div','ctl');
  var b=el('button',null,on?'Pause':'Play');b.type='button';b.addEventListener('click',function(){on=!on;b.textContent=on?'Pause':'Play';go()});ctl.appendChild(b);
  var s=el('button',null,'One step');s.type='button';s.addEventListener('click',function(){on=false;b.textContent='Play';go();tick()});ctl.appendChild(s);
  if(reset){var r=el('button',null,'Start again');r.type='button';r.addEventListener('click',reset);ctl.appendChild(r)}
  function go(){clearInterval(timer);timer=0;if(on&&vis)timer=setInterval(tick,ms)}
  new IntersectionObserver(function(es){vis=es[0].isIntersecting;go()},{threshold:.25}).observe(fig);
  document.addEventListener('visibilitychange',function(){if(document.hidden){clearInterval(timer);timer=0}else go()});
  return ctl}

var RUL={E:{name:'Eagle. Every pair out of order',f:inv,col:'var(--eagle)'},U:{name:'Marbles outside the longest run in order',f:function(a){return a.length-lis(a)},col:'var(--rose)'},
  C:{name:'Tangled loops',f:function(a){return a.length-cyc(a)},col:'var(--goldc)'},D:{name:'Mole. Neighbours out of order',f:des,col:'var(--mole)'}};

function sorter(fig,cfg){var n=cfg.n,a,hist,sets,rest=0,total,gentle=false,memo={};
  var line=Line(fig,{slots:n}),rows={};
  cfg.rulers.forEach(function(k){var r=el('div','row'),sp=spark(RUL[k].col);r.appendChild(el('span','lab',RUL[k].name));var v=el('span','val');r.appendChild(v);r.appendChild(sp.svg);var sb=el('span','sb');r.appendChild(sb);fig.appendChild(r);rows[k]={v:v,sp:sp,sb:sb}});
  var say=el('p','say');fig.appendChild(say);
  function col(v){return cfg.groups?(v>n/2?'#2f5597':'#c9703f'):PAL[Math.round((v-1)*(PAL.length-1)/(n-1))]}
  function draw(){line.place(a.map(function(v){return {id:v,col:col(v),text:v}}));cfg.rulers.forEach(function(k){var h=hist[k];rows[k].v.textContent=h[h.length-1];rows[k].sp.draw(h,Math.max.apply(null,h.concat([k==='E'?total:n-1])),total+1);rows[k].sb.textContent=sets[k]?sets[k]+(sets[k]===1?' setback':' setbacks'):(hist.E.length>1?'no setbacks':'')})}
  function minR(s){var key=s.join(',');if(key in memo)return memo[key];var d=descents(s),best=1e9;if(!d.length)return memo[key]=0;var base=des(s);d.forEach(function(i){var t=s.slice();t[i]=s[i+1];t[i+1]=s[i];var c=(des(t)>base?1:0)+minR(t);if(c<best)best=c});return memo[key]=best}
  function reset(){a=cfg.start?cfg.start.slice():shuffle(n);total=inv(a);hist={};sets={};['E','U','C','D'].forEach(function(k){hist[k]=[RUL[k].f(a)];sets[k]=0});rest=0;line.hot([]);draw();say.textContent=cfg.intro||''}
  function tick(){var d=descents(a);if(!d.length){if(++rest>3)reset();else if(rest===1)say.textContent=cfg.done?cfg.done(sets):'Sorted. The Eagle never turned back. The Mole had '+sets.D+(sets.D===1?' setback.':' setbacks.');return}
    var i;if(gentle){var base=des(a),best=1e9,opts=[];d.forEach(function(j){var t=a.slice();t[j]=a[j+1];t[j+1]=a[j];var c=(des(t)>base?1:0)+minR(t);if(c<best){best=c;opts=[j]}else if(c===best)opts.push(j)});i=pick(opts)}else i=pick(d);
    var x=a[i],y=a[i+1];a[i]=y;a[i+1]=x;line.hot([x,y]);var msg='';
    ['E','U','C','D'].forEach(function(k){var h=hist[k],v=RUL[k].f(a);if(v>h[h.length-1])sets[k]++;h.push(v)});
    var hd=hist.D,l=hd.length;if(hd[l-1]>hd[l-2])msg='<span class="flash">A setback for the Mole.</span> The Eagle still counts one fewer.';else if(hd[l-1]===hd[l-2])msg='The Mole sees no change. The Eagle counts one fewer.';else msg='Both rulers count one fewer.';
    if(cfg.groups)msg=x+' and '+y+' change places. One from each group, as always.'+(hd[l-1]>hd[l-2]?' <span class="flash">A setback.</span>':'');
    say.innerHTML=msg;draw()}
  var ctl=runner(fig,tick,cfg.ms||850,reset);
  if(cfg.groups){var gb=el('button',null,'Take the gentlest route');gb.type='button';gb.setAttribute('aria-pressed','false');gb.addEventListener('click',function(){gentle=!gentle;gb.setAttribute('aria-pressed',gentle);reset()});ctl.appendChild(gb)}
  fig.appendChild(ctl);reset();addEventListener('resize',draw)}

var DEMOS={
eaglemole:function(f){sorter(f,{n:7,rulers:['E','D'],intro:'Seven marbles in the wrong order. Any two neighbours that are the wrong way round may change places.'})},
fourrulers:function(f){sorter(f,{n:8,rulers:['E','U','C','D'],ms:800,intro:'One journey, four rulers.',done:function(s){return 'Sorted. Setbacks seen by each ruler in turn were '+s.E+', '+s.U+', '+s.C+' and '+s.D+'.'}})},
edges:function(f){sorter(f,{n:8,start:[5,6,7,8,1,2,3,4],groups:true,rulers:['D'],ms:900,intro:'Two groups, each in perfect order. Nothing can happen inside either. Everything happens between them.',done:function(s){return 'Sorted, with '+s.D+' setbacks on this route. No route can manage with fewer than 3.'}})},

surplus:function(f){var NS='http://www.w3.org/2000/svg',s=document.createElementNS(NS,'svg');s.setAttribute('viewBox','0 0 400 150');s.style.width='100%';s.style.height='150px';f.appendChild(s);var row=el('div','row'),say=el('p','say');f.appendChild(row);f.appendChild(say);var seq,k;
  function mk(){var r=Math.floor(Math.random()*4),st=[],i;for(i=0;i<r;i++)st.push(1);for(i=0;i<3+r;i++)st.push(-1);do{for(i=st.length-1;i>0;i--){var q=Math.floor(Math.random()*(i+1)),t=st[i];st[i]=st[q];st[q]=t}var v=3,ok=true;seq=[3];st.forEach(function(d){v+=d;if(v<0||v>5)ok=false;seq.push(v)})}while(!ok);k=0}
  function draw(){while(s.firstChild)s.removeChild(s.firstChild);var n=seq.length,X=function(i){return 20+i*360/Math.max(9,n-1)},Y=function(v){return 135-v*24};
    for(var v=0;v<=5;v++){var g=document.createElementNS(NS,'line');g.setAttribute('x1',10);g.setAttribute('x2',390);g.setAttribute('y1',Y(v));g.setAttribute('y2',Y(v));g.setAttribute('stroke','currentColor');g.setAttribute('opacity','.12');s.appendChild(g)}
    var d=document.createElementNS(NS,'line');d.setAttribute('x1',X(0));d.setAttribute('y1',Y(3));d.setAttribute('x2',X(k));d.setAttribute('y2',Y(seq[k]));d.setAttribute('stroke','var(--eagle)');d.setAttribute('stroke-width',2);d.setAttribute('stroke-dasharray','5 5');s.appendChild(d);
    var p=document.createElementNS(NS,'polyline');p.setAttribute('points',seq.slice(0,k+1).map(function(v,i){return X(i)+','+Y(v)}).join(' '));p.setAttribute('fill','none');p.setAttribute('stroke','var(--mole)');p.setAttribute('stroke-width',3.5);p.setAttribute('stroke-linejoin','round');p.setAttribute('stroke-linecap','round');s.appendChild(p);
    var tr=0,up=0;for(var i=1;i<=k;i++){tr++;if(seq[i]>seq[i-1])up++}var need=Math.abs(seq[k]-3);
    row.innerHTML='<span>Needed <b style="color:var(--ink)">'+need+'</b></span><span>Travelled <b style="color:var(--ink)">'+tr+'</b></span><span>Surplus <b style="color:var(--mole)">'+(tr-need)+'</b></span><span>Steps back '+up+'</span>'}
  function tick(){if(k>=seq.length-1){if(k++>seq.length+1){mk();say.textContent=''}else{var up=0;for(var i=1;i<seq.length;i++)if(seq[i]>seq[i-1])up++;say.textContent=up?'It arrived at nought, as it had to. It went back '+up+(up===1?' time':' times')+', so its Surplus is '+(2*up)+'.':'Straight there. No Surplus at all.'}draw0();return}k++;draw()}
  function draw0(){}
  mk();draw();f.appendChild(runner(f,tick,650,function(){mk();draw()}))},

struggle:function(f){var cv=el('canvas');cv.style.height='170px';f.appendChild(cv);var lg=el('div','row');lg.innerHTML='<span style="color:var(--mole)">&#9473; single routes, as the Mole sees them</span><span style="color:var(--goldc)">&#9473; the mean of all 292,864</span>';f.appendChild(lg);var say=el('p','say');f.appendChild(say);
  var n=6,from={},to={},levels=[],start=[6,5,4,3,2,1],L=15;
  function nexts(a){return descents(a).map(function(i){var b=a.slice();b[i]=a[i+1];b[i+1]=a[i];return b})}
  function cnt(a){var k=a.join('');if(k in from)return from[k];var nx=nexts(a);if(!nx.length)return from[k]=1;var t=0;nx.forEach(function(b){t+=cnt(b)});return from[k]=t}
  var total=cnt(start),cur={};cur[start.join('')]={a:start,w:1};var mean=[];
  for(var lv=0;lv<=L;lv++){var m=0,nxt={};Object.keys(cur).forEach(function(k){var c=cur[k];m+=c.w*from[k]*des(c.a);nexts(c.a).forEach(function(b){var kb=b.join('');if(!nxt[kb])nxt[kb]={a:b,w:0};nxt[kb].w+=c.w})});mean.push(m/total);cur=nxt}
  var routes=[],hit=0;
  function sample(){var a=start,tr=[des(a)],sb=false;while(true){var nx=nexts(a);if(!nx.length)break;var r=Math.random()*from[a.join('')],b;for(var i=0;i<nx.length;i++){r-=from[nx[i].join('')];if(r<=0){b=nx[i];break}}b=b||nx[nx.length-1];if(des(b)>des(a))sb=true;a=b;tr.push(des(a))}return {tr:tr,sb:sb,j:(Math.random()-.5)*.5}}
  function draw(){var d=Math.min(devicePixelRatio||1,2),W=cv.clientWidth,H=170;if(cv.width!==W*d){cv.width=W*d;cv.height=H*d}var c=cv.getContext('2d'),cs=getComputedStyle(f);c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,W,H);
    function X(i){return 10+i*(W-20)/L}function Y(v){return H-10-v*(H-24)/5}
    c.lineWidth=1.2;c.strokeStyle=cs.getPropertyValue('--mole');routes.forEach(function(r,q){c.globalAlpha=q===routes.length-1?1:.13;c.lineWidth=q===routes.length-1?2.2:1.2;c.beginPath();r.tr.forEach(function(v,i){i?c.lineTo(X(i),Y(v+r.j)):c.moveTo(X(i),Y(v+r.j))});c.stroke()});
    c.globalAlpha=1;c.lineWidth=3.5;c.strokeStyle=cs.getPropertyValue('--goldc');c.beginPath();mean.forEach(function(v,i){i?c.lineTo(X(i),Y(v)):c.moveTo(X(i),Y(v))});c.stroke()}
  function tick(){if(routes.length>=240){routes=[];hit=0}var r=sample();routes.push(r);if(r.sb)hit++;draw();say.textContent=routes.length+' routes drawn so far, each picked fairly from all of them. '+hit+' met a setback. The golden mean has not risen once.'}
  f.appendChild(runner(f,tick,140,function(){routes=[];hit=0;draw()}));draw();addEventListener('resize',draw)},

crowd:function(f){f.classList.add('bars');var data=[['One learner',38],['Four',17],['Ten',8],['A hundred',1]],bars=[];
  f.appendChild(el('p','say','The largest share of its own voice that a pool can hear and still do its best.'));
  data.forEach(function(d){var r=el('div','row');r.appendChild(el('span','lab',d[0]));var b=el('span','bar'),i=el('i');b.appendChild(i);r.appendChild(b);var v=el('span','val','');r.appendChild(v);f.appendChild(r);bars.push([i,v,d[1]])});
  var done=false;function show(){if(done)return;done=true;bars.forEach(function(b,k){setTimeout(function(){b[0].style.width=b[2]+'%';b[1].textContent=b[2]+' per cent'},k*450)})}
  new IntersectionObserver(function(es){if(es[0].isIntersecting)show()},{threshold:.4}).observe(f);
  var c=el('div','ctl'),b=el('button',null,'Show again');b.type='button';b.addEventListener('click',function(){bars.forEach(function(x){x[0].style.width='0';x[1].textContent=''});done=false;setTimeout(show,300)});c.appendChild(b);f.appendChild(c)},

mirror:function(f){var w=el('div','pair'),a=el('div'),b=el('div');a.appendChild(el('span',null,'A history, from the reversed line to here'));b.appendChild(el('span',null,'A route home, from the mirror line'));w.appendChild(a);w.appendChild(b);f.appendChild(w);var la=Line(a,{slots:6}),lb=Line(b,{slots:6}),ra=el('div','row'),rb=el('div','row');a.appendChild(ra);b.appendChild(rb);var say=el('p','say');f.appendChild(say);var H,k,K=9;
  function comp(x){return x.map(function(v){return 7-v})}function col(v){return PAL[Math.round((v-1)*(PAL.length-1)/5)]}
  function show(l,x){l.place(x.map(function(v){return {id:v,col:col(v),text:v}}))}
  function ch(seq,upto){var o=[];for(var i=1;i<=upto;i++){var d=des(seq[i])-des(seq[i-1]);o.push(d>0?'<span class="flash">+1</span>':d<0?'&minus;1':'0')}return o.join(' ')}
  function mk(){H=[[6,5,4,3,2,1]];for(var i=0;i<K;i++){var x=H[i],d=descents(x),j=pick(d),y=x.slice();y[j]=x[j+1];y[j+1]=x[j];H.push(y)}k=0;show(la,H[0]);show(lb,comp(H[K]));ra.innerHTML='';rb.innerHTML='';say.textContent='Left, a line is reached by nine moves. Right, its mirror line waits.'}
  function tick(){k++;var R=H.slice().reverse().map(comp);if(k<=K){show(la,H[k]);ra.innerHTML='Mole&rsquo;s count changed by '+ch(H,k)}else if(k<=2*K){show(lb,R[k-K]);rb.innerHTML='Mole&rsquo;s count changed by '+ch(R,k-K);if(k===2*K)say.textContent='The same changes, in reverse order. Every history on the left has exactly one partner on the right.'}else if(k>2*K+4)mk()}
  mk();f.appendChild(runner(f,tick,800,mk))},

records:function(f){f.classList.add('bars');var data=[['The Eagle',1],['Longest run',161],['Tangled loops',293],['The Mole',5117],['Mole and loops together',26139],['All of them together',31398],['The line itself',292864]],bars=[];
  f.appendChild(el('p','say','Six marbles, starting fully reversed. Each bar shows how many of the 292,864 journeys that diary can tell apart.'));
  data.forEach(function(d){var r=el('div','row');r.appendChild(el('span','lab',d[0]));var b=el('span','bar'),i=el('i');b.appendChild(i);r.appendChild(b);var v=el('span','val','0');r.appendChild(v);f.appendChild(r);bars.push([i,v,d[1]])});
  var done=false;function show(){if(done)return;done=true;bars.forEach(function(b,k){setTimeout(function(){b[0].style.width=(100*b[2]/292864)+'%';var t0=performance.now(),dur=1500;(function up(now){var x=Math.min(1,(now-t0)/dur);b[1].textContent=Math.round(b[2]*x*x).toLocaleString('en-GB');if(x<1)requestAnimationFrame(up)})(t0)},k*350)})}
  new IntersectionObserver(function(es){if(es[0].isIntersecting)show()},{threshold:.4}).observe(f);
  var c=el('div','ctl'),b=el('button',null,'Show again');b.type='button';b.addEventListener('click',function(){bars.forEach(function(x){x[0].style.width='0';x[1].textContent='0'});done=false;setTimeout(show,300)});c.appendChild(b);f.appendChild(c)},

pooling:function(f){var NS='http://www.w3.org/2000/svg',A=[2,3,2,1,0],B=[2,1,2,1,0],M=[2,2,2,1,0];
  var s=document.createElementNS(NS,'svg');s.setAttribute('viewBox','0 0 400 170');s.style.width='100%';s.style.height='170px';f.appendChild(s);
  function pt(k,v){return (40+k*80)+','+(150-v*42)}
  for(var v=0;v<=3;v++){var g=document.createElementNS(NS,'line');g.setAttribute('x1',30);g.setAttribute('x2',370);g.setAttribute('y1',150-v*42);g.setAttribute('y2',150-v*42);g.setAttribute('stroke','currentColor');g.setAttribute('opacity','.15');s.appendChild(g)}
  function path(vals,col,w){var p=document.createElementNS(NS,'polyline');p.setAttribute('points',vals.map(function(v,k){return pt(k,v)}).join(' '));p.setAttribute('fill','none');p.setAttribute('stroke',col);p.setAttribute('stroke-width',w);p.setAttribute('stroke-linejoin','round');p.setAttribute('stroke-linecap','round');s.appendChild(p);var L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;p.style.transition='stroke-dashoffset 1.6s ease, opacity .8s';return {p:p,L:L}}
  var a=path(A,'var(--eagle)',3),b=path(B,'var(--mole)',3),m=path(M,'var(--goldc)',5);var say=el('p','say');f.appendChild(say);var phase=0;
  function set(o,on){o.p.style.strokeDashoffset=on?0:o.L}
  function tick(){phase=(phase+1)%5;if(phase===1){set(a,1);a.p.style.opacity=1;b.p.style.opacity=1;say.textContent='The first walker goes up, then down, down, down. It turned back once.'}
    else if(phase===2){set(b,1);say.textContent='The second goes down, up, down, down. It also turned back once.'}
    else if(phase===3){set(m,1);a.p.style.opacity=.3;b.p.style.opacity=.3;say.textContent='Their average stands still and then walks straight down. It never turns back.'}
    else if(phase===4){say.textContent='Two real detours, each of Surplus 2. An average with Surplus 0. Nobody walked the golden path.'}
    else{set(a,0);set(b,0);set(m,0);say.textContent=''}}
  f.appendChild(runner(f,tick,2600));tick()},

copies:function(f){var w=el('div','sites'),sa=el('div','site'),sb=el('div','site b');w.appendChild(sa);w.appendChild(sb);f.appendChild(w);
  var lab=el('div','row');lab.appendChild(el('span',null,'Chance of naming the hidden state'));f.appendChild(lab);var me=el('div','meter'),bar=el('i'),half=el('u');me.appendChild(bar);me.appendChild(half);f.appendChild(me);var say=el('p','say');f.appendChild(say);var k=0;
  function tick(){k++;if(k<=24){for(var j=0;j<5;j++)sa.appendChild(el('b'));bar.style.width=(50*(1-Math.exp(-k/6)))+'%';say.textContent=(k*5)+' copies at one site. More readings, the same blind spot. The chance creeps towards one half and never passes it.'}
    else if(k===27){sa.textContent='';sb.textContent='';sa.appendChild(el('b'));sb.appendChild(el('b'));bar.style.width='81%';say.textContent='Two observers at two different sites, one reading each. 81 per cent.'}
    else if(k>32){k=0;sa.textContent='';sb.textContent='';bar.style.width='0'}}
  f.appendChild(runner(f,tick,420))},

speed:function(f){var cv=el('canvas');f.appendChild(cv);var r=el('div','row');r.appendChild(el('span','lab','Revisions between each look at the world'));var sl=el('input');sl.type='range';sl.min=0;sl.max=40;sl.value=0;sl.setAttribute('aria-label','Revisions between readings');r.appendChild(sl);var sv=el('span','val','0');r.appendChild(sv);f.appendChild(r);var say=el('p','say');f.appendChild(say);
  var Q=.04,R=1,s2=.02,x=0,xh=0,hx=[],hh=[];function gauss(){var u=0;for(var i=0;i<6;i++)u+=Math.random();return (u-3)*1.414}
  function K(){var q=Q+sl.value*s2,rho=q/R;return 2/(1+Math.sqrt(1+4/rho))}
  function info(){var s=+sl.value,q=Q+s*s2,k=K(),E=((1-k)*(1-k)*q+k*k*R)/(k*(2-k)),k0=2/(1+Math.sqrt(1+4*R/Q)),E0=((1-k0)*(1-k0)*Q+k0*k0*R)/(k0*(2-k0));sv.textContent=s;
    say.textContent='Error is '+(E/E0).toFixed(1)+' times what it would be with no revisions. Weight on its own past is '+Math.round(100*(1-k))+' per cent.'}
  function draw(){var d=Math.min(devicePixelRatio||1,2),W=cv.clientWidth,H=150;if(cv.width!==W*d){cv.width=W*d;cv.height=H*d}var c=cv.getContext('2d');c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,W,H);var n=hx.length,mid=hx[n-1]||0,cs=getComputedStyle(f);
    function ln(h,col,w){c.beginPath();h.forEach(function(v,i){var X=W-(n-1-i)*3,Y=H/2-(v-mid)*20;i?c.lineTo(X,Y):c.moveTo(X,Y)});c.strokeStyle=col;c.lineWidth=w;c.stroke()}
    ln(hx,cs.getPropertyValue('--eagle'),2);ln(hh,cs.getPropertyValue('--mole'),2)}
  function tick(){var s=+sl.value,k=K();x+=Math.sqrt(Q)*gauss();xh+=Math.sqrt(s*s2)*gauss();xh+=k*(x+Math.sqrt(R)*gauss()-xh);hx.push(x);hh.push(xh);if(hx.length>260){hx.shift();hh.shift()}draw()}
  sl.addEventListener('input',info);info();var lg=el('div','row');lg.innerHTML='<span style="color:var(--eagle)">&#9473; the world</span><span style="color:var(--mole)">&#9473; the learner</span>';f.insertBefore(lg,r);
  for(var i=0;i<260;i++){x+=Math.sqrt(Q)*gauss();xh+=K()*(x-xh);hx.push(x);hh.push(xh)}
  f.appendChild(runner(f,tick,60));draw()},

band:function(f){var cv=el('canvas');f.appendChild(cv);var lg=el('div','row');lg.innerHTML='<span style="color:var(--mole)">&#9473; how much the tutor fails the learner</span><span style="color:var(--eagle)">&#9473; the learner\'s error</span>';f.appendChild(lg);
  var r=el('div','row');r.appendChild(el('span','lab','How much surprise the learner can bear'));var sl=el('input');sl.type='range';sl.min=5;sl.max=60;sl.value=30;sl.setAttribute('aria-label','Tolerance');r.appendChild(sl);f.appendChild(r);var say=el('p','say');f.appendChild(say);
  var Q=.04,R=1,T=70,eps,P,enter,shown=T,raf=0;
  function calc(){var tau=sl.value/100,p=24;eps=[];P=[];enter=-1;for(var t=0;t<T;t++){var best=(p+Q)/(p+Q+R),tol=tau/Math.sqrt(p+Q+R),g=Math.min(best,tol);if(enter<0&&best<=tol)enter=t;eps.push(g);p=(1-g)*(1-g)*(p+Q)+g*g*R;P.push(p)}
    say.textContent=enter<0?'This learner never reaches the band. It can bear less surprise than the world moves in one step, and it settles short of what it could have known.':'The tutor fails the learner a little more at each step. The band is reached after '+enter+' steps, and the learner goes on to the best it could know.'}
  function draw(){var d=Math.min(devicePixelRatio||1,2),W=cv.clientWidth,H=150;if(cv.width!==W*d){cv.width=W*d;cv.height=H*d}var c=cv.getContext('2d'),cs=getComputedStyle(f);c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,W,H);
    var best=(Math.sqrt(Q*Q+4*Q*R)-Q)/2;c.setLineDash([4,4]);c.strokeStyle=cs.getPropertyValue('--goldc');c.beginPath();var yb=H-8-(H-20)*best/24;c.moveTo(0,yb);c.lineTo(W,yb);c.stroke();c.setLineDash([]);
    if(enter>=0&&shown>enter){var X=8+enter*(W-16)/(T-1);c.fillStyle='rgba(184,146,58,.13)';c.fillRect(X,0,W-X,H)}
    function ln(h,col){c.beginPath();for(var i=0;i<Math.min(shown,T);i++){var X=8+i*(W-16)/(T-1),Y=H-8-(H-20)*Math.min(1,h[i]/(h===P?24:1));i?c.lineTo(X,Y):c.moveTo(X,Y)}c.strokeStyle=col;c.lineWidth=2.2;c.stroke()}
    ln(P,cs.getPropertyValue('--eagle'));ln(eps,cs.getPropertyValue('--mole'))}
  function play(){cancelAnimationFrame(raf);calc();shown=0;(function go(){shown+=1;draw();if(shown<T)raf=requestAnimationFrame(go)})()}
  sl.addEventListener('input',function(){calc();shown=T;draw()});sl.addEventListener('change',play);var seen=false;new IntersectionObserver(function(es){if(es[0].isIntersecting&&!seen){seen=true;play()}},{threshold:.4}).observe(f);
  var c=el('div','ctl'),b=el('button',null,'Play again');b.type='button';b.addEventListener('click',play);c.appendChild(b);f.appendChild(c);calc();draw();addEventListener('resize',draw)},

arrow:function(f){var cv=el('canvas');f.appendChild(cv);var r=el('div','row');r.appendChild(el('span','lab','Weight the learner gives to what is new'));var sl=el('input');sl.type='range';sl.min=0;sl.max=100;sl.value=50;sl.setAttribute('aria-label','Weight on what is new');r.appendChild(sl);var sv=el('span','val');r.appendChild(sv);f.appendChild(r);var say=el('p','say');f.appendChild(say);var ph=0,qr=.5;
  function sig(g){return g<=0?0:qr*(1-g)*(1-g)/g}
  function info(){var g=sl.value/100;sv.textContent=g.toFixed(2);say.textContent=g===0?'It takes nothing from the world. Run the film either way and it looks the same. No arrow.':g===1?'It keeps nothing of its past. Run the film either way and it looks the same. No arrow.':'Arrow of time '+sig(g).toFixed(2)+(Math.abs(g-.5)<.006?'. This is the learner that learns best here, and its arrow is one half times one half.':'. It remembers and it meets, so the film has a direction.')}
  function draw(){var d=Math.min(devicePixelRatio||1,2),W=cv.clientWidth,H=150;if(cv.width!==W*d){cv.width=W*d;cv.height=H*d}var c=cv.getContext('2d'),cs=getComputedStyle(f);c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,W,H);var top=1.5;
    function X(g){return 14+g*(W-28)}function Y(s){return H-14-(H-28)*Math.min(s,top)/top}
    c.strokeStyle=cs.getPropertyValue('--line')||'#ccc';c.beginPath();c.moveTo(X(0),Y(0));c.lineTo(X(1),Y(0));c.stroke();
    c.beginPath();for(var i=1;i<=200;i++){var g=i/200;i===1?c.moveTo(X(g),Y(sig(g))):c.lineTo(X(g),Y(sig(g)))}c.strokeStyle=cs.getPropertyValue('--goldc');c.lineWidth=2.4;c.stroke();
    c.fillStyle=cs.getPropertyValue('--goldc');c.beginPath();c.arc(X(0),Y(0),4,0,7);c.fill();c.beginPath();c.arc(X(1),Y(0),4,0,7);c.fill();
    var g0=sl.value/100,pulse=2*Math.sin(ph);c.fillStyle=cs.getPropertyValue('--mole');c.beginPath();c.arc(X(g0),Y(sig(g0)),7+pulse,0,7);c.fill();
    c.fillStyle=cs.getPropertyValue('--soft')||'#777';c.font='11px system-ui,sans-serif';c.fillText('all memory',X(0)+8,Y(0)-8);c.textAlign='right';c.fillText('no memory',X(1)-8,Y(0)-8);c.textAlign='left'}
  var dir=1;function tick(){ph+=.25;if(auto){var v=+sl.value+dir;if(v>=100||v<=0)dir=-dir;sl.value=v;info()}draw()}
  var auto=true;sl.addEventListener('input',function(){auto=false;info();draw()});info();f.appendChild(runner(f,tick,70));draw();addEventListener('resize',draw)},

openbox:function(f){var line=Line(f,{slots:12}),keys=[],ids=0,arr=0,mov=0;var r=el('div','row'),say=el('p','say');f.appendChild(r);f.appendChild(say);
  function col(k){return PAL[Math.min(PAL.length-1,Math.floor(k*PAL.length))]}
  function draw(){line.place(keys.map(function(k){return {id:k.id,col:col(k.v)}}),true);r.textContent='Arrivals so far '+arr+'. Moves so far '+mov+'. Pairs out of order '+inv(keys.map(function(k){return k.v}))+'.'}
  function tick(){var vals=keys.map(function(k){return k.v}),d=descents(vals);
    if(keys.length>=12&&!d.length){keys=[];arr=0;mov=0;say.textContent='In order, and still not finished. The box is open, so begin again.';draw();return}
    if(keys.length<12&&(!d.length||Math.random()<.22)){var before=inv(vals),p=Math.floor(Math.random()*(keys.length+1)),k={id:++ids,v:Math.random()};keys.splice(p,0,k);arr++;var cost=inv(keys.map(function(z){return z.v}))-before;draw();line.hot([k.id]);
      say.innerHTML='Something new arrives. '+(cost?'<span class="flash">It lands '+cost+(cost===1?' place':' places')+' out, and that is exactly what it costs.</span>':'It lands where it belongs, and costs nothing.');return}
    var i=pick(d),t=keys[i];keys[i]=keys[i+1];keys[i+1]=t;mov++;draw();line.hot([keys[i].id,keys[i+1].id]);say.textContent='The line tidies itself. Light to the left, dark to the right.'}
  f.appendChild(runner(f,tick,800,function(){keys=[];arr=0;mov=0;say.textContent='';draw()}));draw()},

yield:function(f){var line=Line(f,{slots:3,tall:true}),say=el('p','say');f.appendChild(say);var k=-1,ord=['1st','2nd','3rd'];
  var S=[{o:[2,3,1],r:{1:1,2:2,3:3},h:[3,1],t:'Under each marble is the rank the ruler gives it. The ruler wants 1, 2, 3. Marbles 3 and 1 stand the wrong way round for it.'},
    {o:[2,3,1],r:{1:3,2:2,3:1},h:[2,3],t:'The ruler gives way. It now ranks 3 first and 1 last. That one concession has turned 2 and 3 into a new disagreement.'},
    {o:[3,2,1],r:{1:3,2:2,3:1},h:[],t:'The line gives way in turn. Agreed, on 3, 2, 1. That is not where the line began and not what the ruler first wanted.'}];
  function tick(){k=(k+1)%S.length;var s=S[k];line.place(s.o.map(function(v){return {id:v,col:PAL[[0,1,4,8][v]],text:v,sub:ord[s.r[v]-1]}}));line.hot(s.h);say.textContent=s.t}
  line.box.style.maxWidth='15rem';f.appendChild(runner(f,tick,3600));tick()}
};
[].forEach.call(document.querySelectorAll('.demo[data-demo]'),function(f){var d=DEMOS[f.getAttribute('data-demo')];if(d){try{d(f)}catch(e){f.textContent='';console.error(e)}}});
addEventListener('load',function(){if(window.renderMathInElement)renderMathInElement(document.body,{delimiters:[{left:'\\[',right:'\\]',display:true},{left:'\\(',right:'\\)',display:false}],throwOnError:false})});
})();
