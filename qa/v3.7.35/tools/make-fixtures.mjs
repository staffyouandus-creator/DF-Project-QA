import fs from 'node:fs';
import crypto from 'node:crypto';
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const markets=['IT','DE','FR','ES','UK','NL','PL'];const rows=[];
for(const market of markets){
 const model=[];
 for(let gi=0;gi<4;gi++){
  const links=[];
  for(let li=0;li<7;li++){
   const slug=market.toLowerCase()+'-g'+gi+'-c'+li;
   links.push({href:'/collezioni/'+slug+'/',image:'/assets/img/'+slug+'.webp',label:'Collection '+market+' '+slug,description:'Description '+market+' '+slug});
  }
  model.push({label:'Group '+market+' '+gi,intro:'Intro '+market+' '+gi,links});
 }
 let legacy='<div class="df-collection-index">';
 for(const group of model){
  legacy+='<section class="df-collection-index-group"><header class="section-header df-portal-section-header df-catalog-group-heading motion-item is-visible"><span class="section-kicker">COLLEZIONI</span><h2>'+esc(group.label)+'</h2><span class="colored-line" aria-hidden="true"></span><p class="section-description">'+esc(group.intro)+'</p></header><div class="df-collection-index-links">';
  for(const link of group.links)legacy+='<a class="df-collection-photo-card" href="'+esc(link.href)+'"><img class="df-collection-thumb" src="'+esc(link.image)+'" alt="" loading="lazy" decoding="async"><span class="df-collection-photo-copy"><strong>'+esc(link.label)+'</strong><small>'+esc(link.description)+'</small></span></a>';
  legacy+='</div></section>';
 }
 legacy+='</div>';
 const key=crypto.createHash('sha256').update(JSON.stringify(model)).digest('hex');
 rows.push({key,model,legacyHtml:legacy});
}
fs.writeFileSync('models-collections.json',JSON.stringify(rows));
