(function(){function rd(k){try{return JSON.parse(localStorage.getItem(k))||{}}catch(e){return{}}}
function wr(k,o){try{localStorage.setItem(k,JSON.stringify(o))}catch(e){}}
function show(){var el=document.getElementById('dc-best');if(!el)return;var d=rd(el.getAttribute('data-key'));
 if(el.getAttribute('data-type')==='gravity'){var ks=Object.keys(d.levels||{});el.textContent=ks.length?'Levels cleared: '+ks.length+' · Best moves: '+ks.map(function(l){return 'L'+(+l+1)+' = '+d.levels[l]}).join(', '):''}
 else el.textContent=d.best?'Your best: '+d.best+' · Plays: '+(d.plays||0):''}
window.dcSave=function(k,s){var d=rd(k);d.plays=(d.plays||0)+1;if(s>(d.best||0))d.best=s;wr(k,d);show()};
window.dcSaveMoves=function(k,lv,m){var d=rd(k);d.levels=d.levels||{};if(!d.levels[lv]||m<d.levels[lv])d.levels[lv]=m;d.plays=(d.plays||0)+1;wr(k,d);show()};
show()})();
