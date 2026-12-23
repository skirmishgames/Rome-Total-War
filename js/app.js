(function(){
'use strict';
var d=document,$=function(s,r){return(r||d).querySelector(s)},$$=function(s,r){return[].slice.call((r||d).querySelectorAll(s))};
var secs=$$('main>section'),nav=$('#nav'),menu=$('#menu');
function close(){nav.classList.remove('open');menu.setAttribute('aria-expanded','false')}
menu.onclick=function(){var o=nav.classList.toggle('open');menu.setAttribute('aria-expanded',o)};
$('#main').addEventListener('click',close);
$('#theme').onclick=function(){var r=d.documentElement,t=r.dataset.theme==='dark'?'light':'dark';r.dataset.theme=t;try{localStorage.setItem('theme',t)}catch(e){}};
function show(){
  var id=decodeURIComponent(location.hash.slice(1))||'start',el=d.getElementById(id),s=el&&el.closest('main>section');
  if(!s){s=secs[0];el=s}
  secs.forEach(function(x){x.classList.toggle('on',x===s)});
  $$('a',nav).forEach(function(a){var on=a.getAttribute('href')==='#'+s.id;a.classList.toggle('on',on);if(on)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
  d.title=s.dataset.t+' - Line of Battle';close();
  var i=secs.indexOf(s),h='';
  if(i>0)h+='<a href="#'+secs[i-1].id+'">&larr; '+secs[i-1].dataset.t+'</a>';
  if(i<secs.length-1)h+='<a href="#'+secs[i+1].id+'">'+secs[i+1].dataset.t+' &rarr;</a>';
  $('#pn').innerHTML=h;
  if(el===s)window.scrollTo(0,0);else el.scrollIntoView();
}
window.addEventListener('hashchange',show);
// walkthrough
var w=$('.walk');if(w){var st=$$('.ws',w),b=d.createElement('div'),cur=0;b.className='wb';
  st.forEach(function(s,i){var x=d.createElement('button');x.type='button';x.textContent=i+1;x.setAttribute('aria-label','Step '+(i+1));x.onclick=function(){go(i)};b.appendChild(x)});
  var n=d.createElement('button');n.type='button';n.className='nx';b.appendChild(n);n.onclick=function(){go((cur+1)%st.length)};
  w.parentNode.insertBefore(b,w);
  var go=function(i){cur=i;st.forEach(function(s,k){s.classList.toggle('on',k===i)});$$('button',b).forEach(function(x,k){if(k<st.length)x.classList.toggle('on',k===i)});n.textContent=i<st.length-1?'Next step':'Start again'};go(0)}
// search: one entry per heading
var idx=[];secs.forEach(function(s){var id=s.id,t=s.dataset.t,cur={h:t,t:t,id:id,x:''};idx.push(cur);
  $$('h2,h3,p,li,td,dt,dd,.a,.q',s).forEach(function(e,i){if(/^H[23]$/.test(e.tagName)){if(!e.id)e.id=id+'-'+i;cur={h:e.textContent.trim(),t:t,id:e.id,x:''};idx.push(cur)}else if(!e.closest('table.tr')&&!(e.tagName==='P'&&e.closest('li,td')))cur.x+=' '+e.textContent.replace(/\s+/g,' ')})});
var q=$('#q'),res=$('#res');
function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function find(){var v=q.value.trim().toLowerCase();if(v.length<2){res.hidden=true;return}
  var ws=v.split(/\s+/),r=idx.map(function(e){var h=e.h.toLowerCase(),x=(e.t+' '+e.x).toLowerCase(),s=0;for(var i=0;i<ws.length;i++){var k=ws[i].length>3?ws[i].replace(/(ies|es|s)$/,''):ws[i];if(h.indexOf(k)>=0)s+=10;else if(x.indexOf(k)>=0)s+=1+Math.min(3,x.split(k).length-1);else return null}return{e:e,s:s}}).filter(Boolean).sort(function(a,b){return b.s-a.s}).slice(0,9);
  res.innerHTML=r.length?r.map(function(o){var x=o.e.x.trim(),p=x.toLowerCase().indexOf(ws[0]);p=Math.max(0,p-30);return'<a role="option" href="#'+o.e.id+'"><b>'+esc(o.e.h)+'</b>'+(o.e.h!==o.e.t?' in '+esc(o.e.t):'')+'<span>'+esc((p?'...':'')+x.slice(p,p+110))+'</span></a>'}).join(''):'<p>Nothing found. Try one word, such as "siege".</p>';res.hidden=false}
q.oninput=find;q.onfocus=find;
q.onkeydown=function(e){var a=$$('a',res),i=a.findIndex(function(x){return x.classList.contains('on')});if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();if(!a.length)return;if(i>=0)a[i].classList.remove('on');i=(i+(e.key==='ArrowDown'?1:-1)+a.length)%a.length;a[i].classList.add('on')}else if(e.key==='Enter'&&a.length){a[Math.max(0,i)].click()}else if(e.key==='Escape'){res.hidden=true}};
d.addEventListener('click',function(e){if(!e.target.closest('.search'))res.hidden=true;else if(e.target.closest('#res a')){res.hidden=true;q.blur()}});
// troop finder
var tq=$('#tq'),tf=$('#tf');if(tq){var tr=$$('#tt tr[data-f]');var f=function(){var v=tq.value.trim().toLowerCase();tr.forEach(function(r){r.hidden=!!(tf.value&&r.dataset.f!==tf.value)||(v&&r.textContent.toLowerCase().indexOf(v)<0)})};tq.oninput=tf.onchange=f}
show();
})();
// leaving a page stops its video
addEventListener('hashchange',()=>document.querySelectorAll('video').forEach(v=>v.pause()));
