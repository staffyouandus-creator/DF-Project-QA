import fs from 'node:fs';
import crypto from 'node:crypto';
const slugs=['offerte-lampo','offerte-top','coupon','prime-stellari','sotto-20','sotto-50','sotto-100','minimo-365','oltre-30','bellezza-30','casa-25','tecnologia-25','giocattoli-30','cura-persona-25','regali-30','top-informatica','top-bellezza','top-casa','top-giocattoli','top-smartphone','top-cura-persona','top-moda','top-sport','top-tecnologia','top-videogiochi','top-fai-da-te','top-homecinema','top-minimo-365'];
const variants=['it-it','de-de','fr-fr','es-es','en-gb','nl-nl','pl-pl'];
const node=(tag,attrs={},children=[])=>({tag,attrs,children});
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
function styleText(style){return Object.entries(style).map(([k,v])=>[k.replace(/[A-Z]/g,m=>'-'+m.toLowerCase()),String(v)]).sort((a,b)=>a[0].localeCompare(b[0])).map(([k,v])=>k+':'+v).join(';');}
function serialize(n){
 if(typeof n==='string')return esc(n);
 const attrs=Object.entries(n.attrs).map(([k,v])=>[k==='class'?'class':k,k==='style'?styleText(v):String(v)]).sort((a,b)=>a[0].localeCompare(b[0])).map(([k,v])=>' '+k+'="'+esc(v)+'"').join('');
 const start='<'+n.tag+attrs+'>';
 if(['img','br'].includes(n.tag))return start;
 return start+n.children.map(serialize).join('')+'</'+n.tag+'>';
}
function stable(v){if(Array.isArray(v))return '['+v.map(stable).join(',')+']';if(v&&typeof v==='object')return '{'+Object.keys(v).sort().map(k=>JSON.stringify(k)+':'+stable(v[k])).join(',')+'}';return JSON.stringify(v);}
const rows=[];
for(const variant of variants)for(const slug of slugs){
 const title=slug==='coupon'?'Coupon':slug.replaceAll('-',' ').replace(/\b\w/g,m=>m.toUpperCase());
 const hrefHome='/?ui_lang='+variant.slice(0,2)+'&market='+variant.slice(3).toUpperCase();
 const hrefIndex='/collezioni/?ui_lang='+variant.slice(0,2)+'&market='+variant.slice(3).toUpperCase();
 const hero=node('section',{class:'df-catalog-hero df-catalog-hero--art df-hero-theme--mint','aria-labelledby':'catalog-collection-title',style:{backgroundImage:'url(/assets/img/portal/hero-art/collection-coupon.webp)'}},[
  node('div',{class:'df-catalog-hero-copy'},[
   node('div',{class:'df-catalog-hero-breadcrumb'},[
    node('nav',{class:'df-catalog-breadcrumb','aria-label':'Breadcrumb'},[
     node('a',{href:hrefHome},['Home']),node('a',{href:hrefIndex},['Collezioni']),node('span',{},[title])
    ])
   ]),
   node('h1',{id:'catalog-collection-title'},[title]),
   node('p',{class:'df-catalog-hero-description'},['Verifica prezzi, condizioni e disponibilità prima di acquistare.'])
  ])
 ]);
 const relatedMarker=node('template',{id:'df-next-v3736-related'},[]);
 const editorial=variant==='de-de'
  ? node('section',{class:'df-shopping-guide df-shopping-guide--editorial','aria-labelledby':'df-shopping-guide-title'},[
     node('h2',{id:'df-shopping-guide-title'},['So wählst du aus: '+title]),
     node('ul',{},[node('li',{},['Prüfe Aktionsfrist, Bestand sowie mögliche Couponbedingungen.']),node('li',{},['Vergleiche den Endpreis beim Bezahlen mit ähnlichen Produkten.'])]),
     node('p',{},['Prüfe vor dem Kauf die aktuellen Produkt- und Verkäuferbedingungen.'])
    ])
  : node('section',{class:'df-shopping-guide df-shopping-guide--editorial','aria-labelledby':'df-shopping-guide-title'},[
     node('h2',{id:'df-shopping-guide-title'},[title+': come scegliere la selezione più utile']),
     node('p',{class:'df-shopping-guide-intro'},['Controlla prezzo finale, variante e disponibilità prima dell’acquisto.']),
     node('div',{class:'df-shopping-guide-columns'},[
      node('div',{class:'df-shopping-guide-topic'},[node('h3',{},['Come scegliere il prodotto']),node('p',{},['Confronta caratteristiche, utilizzo e condizioni.'])]),
      node('div',{class:'df-shopping-guide-topic'},[node('h3',{},['Marchi e riferimenti da confrontare']),node('p',{},['Confronta prodotti equivalenti a parità di modello.'])]),
      node('div',{class:'df-shopping-guide-topic'},[node('h3',{},['Come valutare la convenienza']),node('p',{},['Verifica il prezzo complessivo e le condizioni del venditore.'])])
     ]),
     node('p',{class:'df-shopping-guide-disclaimer'},['Le informazioni sono indicative; verifica sempre sul negozio.'])
    ]);
 const bottom=node('div',{class:'df-catalog-bottom-links'},[
  node('a',{href:hrefIndex},['Tutte le collezioni']),
  node('a',{href:'/offerte/?ui_lang='+variant.slice(0,2)+'&market='+variant.slice(3).toUpperCase()},['Top offerte'])
 ]);
 const model=node('div',{class:'df-shell'},[hero,relatedMarker,editorial,bottom]);
 const referenceHtml=serialize(model);
 const key=crypto.createHash('sha256').update(stable({variant,slug,model})).digest('hex');
 rows.push({variant,slug,key,model,referenceHtml});
}
fs.writeFileSync('models-collection-details.json',JSON.stringify(rows));
console.log('Synthetic fixtures:',rows.length,'routes');
