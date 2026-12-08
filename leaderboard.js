(function(){var C=window.DC_CONFIG||{},U=(C.supabaseUrl||'').replace(/\/$/,''),on=!!(U&&C.anonKey);
function H(x){var h={apikey:C.anonKey,Authorization:'Bearer '+C.anonKey,'Content-Type':'application/json'};for(var k in x)h[k]=x[k];return h}
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){}return null}
function pid(){var p=ls('dc_pid');if(!p){p=(crypto.randomUUID?crypto.randomUUID():'00000000-0000-4000-8000-'+String(Date.now()).padStart(12,'0'));ls('dc_pid',p)}return p}
var OK=/^[A-Za-z0-9 _-]{3,16}$/;
window.DCBoard={enabled:on,validNick:function(n){return OK.test(n||'')},
 top:function(g,n){return fetch(U+'/rest/v1/scores?game=eq.'+encodeURIComponent(g)+'&select=nickname,score&order=score.desc,created_at.asc&limit='+(n||10),{headers:H()}).then(function(r){return r.ok?r.json():[]}).catch(function(){return[]})},
 submit:function(g,s){var n=ls('dc_nick');if(!on||!OK.test(n||'')||!(s>=1))return Promise.resolve(false);
  return fetch(U+'/rest/v1/scores',{method:'POST',headers:H({Prefer:'return=minimal'}),body:JSON.stringify({game:g,nickname:n,score:s,player_id:pid()})}).then(function(r){return r.ok}).catch(function(){return false})},
 mount:function(el,g){if(!on||!el)return;el.hidden=false;var i=el.querySelector('input'),b=el.querySelector('.save'),ol=el.querySelector('ol'),m=el.querySelector('.msg');i.value=ls('dc_nick')||'';
  function load(){DCBoard.top(g,10).then(function(rows){ol.textContent='';rows.forEach(function(r){var li=document.createElement('li');li.textContent=r.nickname+' — '+r.score;ol.appendChild(li)});if(!rows.length)ol.textContent='No scores yet. Be the first!'})}
  b.onclick=function(){var v=i.value.trim();if(!OK.test(v)){m.textContent='Nickname: 3-16 letters, numbers, spaces, _ or -.';return}ls('dc_nick',v);m.textContent='Saved. Your next score will be posted.'};
  el.addEventListener('refresh',load);load()}};
})();
