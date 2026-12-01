/* SAGES : événements anonymes, sans données personnelles ni termes recherchés.
 * Nécessite le script GoatCounter activé dans _config.yml.
 */
(function(){
  function track(name){
    if(!window.goatcounter || typeof window.goatcounter.count!=='function')return;
    window.goatcounter.count({path:'events/'+name,title:name,event:true});
  }
  document.addEventListener('click',function(e){
    var a=e.target.closest('a[href]');if(!a)return;
    var url;try{url=new URL(a.href,location.href);}catch(_){return;}
    if(url.hostname==='www.helloasso.com' && url.pathname.includes('/sages/'))track('adhesion-helloasso-click');
    else if(/\\.(pdf)(?:$|\\?)/i.test(url.pathname+url.search))track('document-pdf-click');
    else if(url.pathname.includes('/newsletter.html') && url.hash==='#archives')track('newsletter-archives-click');
  });
  document.addEventListener('submit',function(e){
    var form=e.target;
    if(form.matches('.nav-site-search, .site-search'))track('recherche-interne');
  });
  if(location.pathname.endsWith('/rechercher.html') && new URLSearchParams(location.search).get('q'))track('recherche-interne-page');
})();
