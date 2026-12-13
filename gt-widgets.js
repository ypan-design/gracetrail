/* Grace's Trail — social + language widgets (shared by every page) */
(function(){
if(window.__gtw)return;window.__gtw=1;
var IG='https://www.instagram.com/gracestrail/';
var LANGS=[['en','English'],['es','Español'],['zh-CN','中文 (简体)'],['zh-TW','中文 (繁體)'],['ko','한국어'],['tl','Tagalog'],['vi','Tiếng Việt'],['hy','Հայերեն'],['ja','日本語'],['fr','Français'],['de','Deutsch'],['hi','हिन्दी'],['ar','العربية'],['ru','Русский']];
var ICON={
 ig:'<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1.1" fill="currentColor" stroke="none"/></svg>',
 share:'<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 15V3.5"/><path d="M7.5 8 12 3.5 16.5 8"/><path d="M5 12.5V19a1.5 1.5 0 0 0 1.5 1.5h11A1.5 1.5 0 0 0 19 19v-6.5"/></svg>',
 globe:'<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.9 5.6 3.9 9s-1.3 6.4-3.9 9c-2.6-2.6-3.9-5.6-3.9-9S9.4 5.6 12 3z"/></svg>',
 more:'<svg viewBox="0 0 24 24" width="17" height="17" fill="currentColor"><circle cx="5.5" cy="12" r="1.8"/><circle cx="12" cy="12" r="1.8"/><circle cx="18.5" cy="12" r="1.8"/></svg>',
 fb:'<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M13.5 21v-7.6h2.6l.4-3h-3V8.5c0-.9.3-1.5 1.5-1.5h1.6V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21h3.1z"/></svg>',
 x:'<svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor"><path d="M17.8 3h3l-6.6 7.6L22 21h-6.1l-4.8-6.2L5.6 21h-3l7.1-8.1L2.2 3h6.2l4.3 5.7L17.8 3zm-1 16.2h1.7L7.3 4.7H5.5l11.3 14.5z"/></svg>',
 pin:'<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M12 2.5a9.5 9.5 0 0 0-3.5 18.3c-.1-.8-.2-2 0-2.9l1.2-5s-.3-.6-.3-1.5c0-1.4.8-2.5 1.8-2.5.9 0 1.3.7 1.3 1.5 0 .9-.6 2.2-.9 3.4-.2 1 .5 1.9 1.5 1.9 1.9 0 3.3-2 3.3-4.8 0-2.5-1.8-4.3-4.4-4.3-3 0-4.8 2.3-4.8 4.6 0 .9.3 1.9.8 2.4.1.1.1.2.1.3l-.3 1.2c0 .2-.2.2-.4.1-1.4-.6-2.2-2.6-2.2-4.2 0-3.4 2.5-6.6 7.2-6.6 3.8 0 6.7 2.7 6.7 6.3 0 3.8-2.4 6.8-5.7 6.8-1.1 0-2.2-.6-2.5-1.3l-.7 2.6c-.2 1-.9 2.2-1.4 2.9A9.5 9.5 0 1 0 12 2.5z"/></svg>',
 mail:'<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6 8.5 7 8.5-7"/></svg>',
 link:'<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M10 14a4.5 4.5 0 0 0 6.4 0l3-3a4.5 4.5 0 0 0-6.4-6.4l-1 1"/><path d="M14 10a4.5 4.5 0 0 0-6.4 0l-3 3a4.5 4.5 0 0 0 6.4 6.4l1-1"/></svg>'
};
var css='\
.gtw{display:flex;align-items:center;gap:1px;margin-left:2px;padding-left:4px;border-left:1px solid rgba(29,43,38,.12)}\
.gtw button,.gtw>a{all:unset;box-sizing:border-box;display:flex!important;align-items:center;justify-content:center;gap:5px;min-width:36px;height:36px;padding:0 8px!important;border-radius:14px;cursor:pointer;color:var(--ink,#1D2B26);font:500 10px var(--mono,ui-monospace,monospace)!important;letter-spacing:.06em!important;text-transform:uppercase;transition:background .25s}\
.gtw button:hover,.gtw>a:hover,.gtw button[aria-expanded="true"]{background:rgba(207,230,218,.7)}\
.gtw button:focus-visible,.gtw>a:focus-visible,.gtw-pop a:focus-visible,.gtw-pop button:focus-visible{outline:3px solid #E39A21;outline-offset:2px}\
.gtw .gtw-more{display:none!important}\
.gtw-pop{position:fixed;z-index:9999;min-width:210px;max-height:min(70vh,520px);overflow:auto;padding:6px;border-radius:18px;background:linear-gradient(160deg,rgba(255,255,255,.94),rgba(244,250,247,.86));border:1px solid rgba(255,255,255,.95);box-shadow:0 1px 0 rgba(255,255,255,.95) inset,0 22px 48px -12px rgba(29,43,38,.3);-webkit-backdrop-filter:blur(18px) saturate(1.7);backdrop-filter:blur(18px) saturate(1.7);font-family:var(--body,system-ui,sans-serif);color:var(--ink,#1D2B26)}\
.gtw-pop[hidden]{display:none}\
.gtw-pop h3{margin:6px 10px 4px;font:500 9.5px var(--mono,ui-monospace,monospace);letter-spacing:.09em;text-transform:uppercase;color:var(--muted,#5F6F69)}\
.gtw-pop a,.gtw-pop button{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:10px;width:100%;padding:9px 10px;border-radius:12px;cursor:pointer;font:500 14px var(--body,system-ui,sans-serif);color:inherit}\
.gtw-pop a:hover,.gtw-pop button:hover{background:rgba(207,230,218,.7)}\
.gtw-pop .on{background:var(--ink,#1D2B26);color:#fff}\
.gtw-pop .on:hover{background:var(--ink,#1D2B26)}\
.gtw-pop .ic{display:flex;width:18px;justify-content:center;flex:none}\
.gtw-pop hr{border:0;border-top:1px solid rgba(29,43,38,.1);margin:6px 4px}\
.gtw-pop .note{padding:4px 10px 6px;font-size:11px;line-height:1.4;color:var(--muted,#5F6F69)}\
.gtw-toast{position:fixed;left:50%;bottom:28px;transform:translateX(-50%);z-index:10000;padding:10px 16px;border-radius:14px;background:var(--ink,#1D2B26);color:#fff;font:500 13px var(--body,system-ui,sans-serif);box-shadow:0 12px 30px rgba(29,43,38,.3)}\
.sitemenu.gtw-tight a:not(.logo){padding:0 7px!important}.sitemenu.gtw-tight a.logo{padding:0 8px 0 8px!important}.sitemenu.gtw-tight .gtw{padding-left:0;border-left:0}.gtw.compact .gtw-wide{display:none!important}.gtw.compact .gtw-more{display:flex!important}.gtw.compact{margin-left:0;padding-left:2px}.gtw.float{position:absolute;z-index:31;margin:0;padding:3px;border:1px solid rgba(255,255,255,.95);border-radius:16px;background:linear-gradient(160deg,rgba(255,255,255,.9),rgba(255,255,255,.6));box-shadow:0 1px 0 rgba(255,255,255,.95) inset,0 10px 26px rgba(29,43,38,.14);-webkit-backdrop-filter:blur(14px) saturate(1.7);backdrop-filter:blur(14px) saturate(1.7)}\
iframe.skiptranslate,.goog-te-banner-frame,#goog-gt-tt,.goog-te-balloon-frame,.VIpgJd-ZVi9od-ORHb-OEVmcd,.VIpgJd-ZVi9od-aZ2wEe-wOHMyf,#gtw-ge{display:none!important}\
body{top:0!important;position:static}\
font font,.goog-text-highlight{background:none!important;box-shadow:none!important}';

function ck(n){var m=document.cookie.match('(?:^|; )'+n+'=([^;]*)');return m?decodeURIComponent(m[1]):'';}
function cur(){var g=ck('googtrans');var m=g.match(/^\/[^\/]+\/(.+)$/);return m&&m[1]!=='en'?m[1]:'en';}
function setLang(code){
  var host=location.hostname,base=host.replace(/^www\./,'');
  var exp='; max-age=31536000';
  var v='/en/'+code;
  ['',host,'.'+base].forEach(function(d){document.cookie='googtrans='+v+exp+'; path=/'+(d?'; domain='+d:'');});
  try{localStorage.setItem('gt-lang',code)}catch(e){}
  location.reload();
}
function loadTranslate(){
  if(document.getElementById('gtw-ge'))return;
  var d=document.createElement('div');d.id='gtw-ge';document.body.appendChild(d);
  window.gtwInit=function(){try{new google.translate.TranslateElement({pageLanguage:'en',autoDisplay:false},'gtw-ge');}catch(e){}};
  var s=document.createElement('script');s.src='https://translate.google.com/translate_a/element.js?cb=gtwInit';s.async=true;document.body.appendChild(s);
}
function toast(t){var el=document.createElement('div');el.className='gtw-toast';el.textContent=t;document.body.appendChild(el);setTimeout(function(){el.remove()},2200);}

var pop=null,owner=null;
function closePop(){if(pop){pop.hidden=true;}if(owner){owner.setAttribute('aria-expanded','false');owner=null;}}
function openPop(btn,html){
  if(owner===btn){closePop();return;}
  closePop();
  if(!pop){pop=document.createElement('div');pop.className='gtw-pop notranslate';pop.setAttribute('role','menu');document.body.appendChild(pop);
    document.addEventListener('click',function(e){if(pop&&!pop.hidden&&!pop.contains(e.target)&&!(owner&&owner.contains(e.target)))closePop();});
    document.addEventListener('keydown',function(e){if(e.key==='Escape')closePop();});
    var lw=window.innerWidth;window.addEventListener('resize',function(){if(window.innerWidth!==lw){lw=window.innerWidth;closePop();}});}
  pop.innerHTML=html;pop.hidden=false;owner=btn;btn.setAttribute('aria-expanded','true');
  var r=btn.getBoundingClientRect(),w=pop.offsetWidth,vw=window.innerWidth;
  var left=Math.min(Math.max(8,r.left),vw-w-8);
  pop.style.left=left+'px';pop.style.top=(r.bottom+8)+'px';
  wire(pop);
  var f=pop.querySelector('a,button');if(f)f.focus({preventScroll:true});
}
function pageInfo(){
  var url=location.href.split('#')[0].replace(/\?.*$/,'');
  var t=(document.querySelector('meta[property="og:title"]')||{}).content||document.title||"Grace's Trail";
  var img=(document.querySelector('meta[property="og:image"]')||{}).content||(location.origin+'/kitten.jpg');
  return {url:url,title:t.replace(/&#x27;/g,"'"),img:img};
}
function shareHtml(){
  var p=pageInfo(),u=encodeURIComponent(p.url),t=encodeURIComponent(p.title);
  return '<h3>Share this page</h3>'+
  '<button data-a="copy"><span class="ic">'+ICON.link+'</span>Copy link</button>'+
  '<a target="_blank" rel="noopener" href="https://www.facebook.com/sharer/sharer.php?u='+u+'"><span class="ic">'+ICON.fb+'</span>Facebook</a>'+
  '<a target="_blank" rel="noopener" href="https://twitter.com/intent/tweet?url='+u+'&text='+t+'"><span class="ic">'+ICON.x+'</span>X</a>'+
  '<a target="_blank" rel="noopener" href="https://pinterest.com/pin/create/button/?url='+u+'&media='+encodeURIComponent(p.img)+'&description='+t+'"><span class="ic">'+ICON.pin+'</span>Pinterest</a>'+
  '<a href="mailto:?subject='+t+'&body='+t+'%0A'+u+'"><span class="ic">'+ICON.mail+'</span>Email</a>';
}
function langHtml(){
  var c=cur();
  return '<h3>Language</h3>'+LANGS.map(function(l){return '<button data-lang="'+l[0]+'" lang="'+l[0]+'"'+(l[0]===c?' class="on" aria-current="true"':'')+'>'+l[1]+'</button>';}).join('')+
  '<div class="note">Translated by Google. Trail names may stay in English.</div>';
}
function moreHtml(){
  return '<a target="_blank" rel="noopener" href="'+IG+'"><span class="ic">'+ICON.ig+'</span>Instagram @gracestrail</a><hr>'+shareHtml()+'<hr>'+langHtml();
}
function wire(root){
  [].forEach.call(root.querySelectorAll('[data-lang]'),function(b){b.addEventListener('click',function(){var c=b.getAttribute('data-lang');if(c===cur()){closePop();return;}setLang(c);});});
  [].forEach.call(root.querySelectorAll('[data-a="copy"]'),function(b){b.addEventListener('click',function(){var u=pageInfo().url;
    (navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(function(){toast('Link copied')},function(){prompt('Copy this link',u)});closePop();});});
  [].forEach.call(root.querySelectorAll('a'),function(a){a.addEventListener('click',function(){setTimeout(closePop,50)});});
}
function codeLabel(c){return c==='en'?'EN':c.split('-')[0].toUpperCase();}

function init(){
  var st=document.createElement('style');st.id='gtw-css';st.textContent=css;document.head.appendChild(st);
  var c=cur();
  document.documentElement.setAttribute('data-gt-lang',c);
  if(c!=='en')loadTranslate();
  var navs=document.querySelectorAll('.sitemenu');
  [].forEach.call(navs,function(nav){
    var logo=nav.querySelector('.logo');if(logo)logo.classList.add('notranslate');
    var g=document.createElement('span');g.className='gtw notranslate';
    g.innerHTML=
      '<a class="gtw-wide" href="'+IG+'" target="_blank" rel="noopener" aria-label="Grace’s Trail on Instagram" title="Instagram @gracestrail">'+ICON.ig+'</a>'+
      '<button type="button" class="gtw-wide" data-w="share" aria-haspopup="menu" aria-expanded="false" aria-label="Share this page" title="Share">'+ICON.share+'</button>'+
      '<button type="button" class="gtw-wide" data-w="lang" aria-haspopup="menu" aria-expanded="false" aria-label="Change language" title="Language">'+ICON.globe+'<span>'+codeLabel(c)+'</span></button>'+
      '<button type="button" class="gtw-more" data-w="more" aria-haspopup="menu" aria-expanded="false" aria-label="Instagram, share and language">'+(c==='en'?ICON.more:ICON.globe+'<span>'+codeLabel(c)+'</span>')+'</button>';
    nav.appendChild(g);
    var over=function(){var r=g.getBoundingClientRect().right+2;if(nav.scrollWidth>nav.clientWidth+1||r>window.innerWidth-6)return true;
      for(var el=nav;el&&el!==document.body;el=el.parentElement){var cs=getComputedStyle(el);if(cs.overflowX!=='visible'||el===nav.parentElement){var pr=el.getBoundingClientRect().right-(el===nav?0:parseFloat(cs.paddingRight)||0);if(r>pr+1)return true;}}return false;};
    var unfloat=function(){if(g.parentNode!==nav){nav.appendChild(g);}g.classList.remove('float');g.style.left=g.style.top=g.style.position='';};
    var fit=function(){unfloat();g.classList.remove('compact');nav.classList.remove('gtw-tight');if(!over())return;g.classList.add('compact');if(!over())return;nav.classList.add('gtw-tight');if(!over())return;
      nav.classList.remove('gtw-tight');nav.parentNode.insertBefore(g,nav.nextSibling);g.classList.add('float');if(nav.scrollWidth>nav.clientWidth+1)nav.classList.add('gtw-tight');
      if(getComputedStyle(nav).position==='fixed'){var nr=nav.getBoundingClientRect();g.style.position='fixed';g.style.left=Math.min(nr.right+8,window.innerWidth-g.offsetWidth-8)+'px';g.style.top=(nr.right+8+g.offsetWidth>window.innerWidth-6?nr.bottom+8:nr.top+(nr.height-g.offsetHeight)/2)+'px';return;}
      g.style.position='';
      var l=nav.offsetLeft+nav.offsetWidth+8,t=nav.offsetTop+(nav.offsetHeight-g.offsetHeight)/2;
      g.style.left=l+'px';g.style.top=t+'px';
      if(g.getBoundingClientRect().right>window.innerWidth-6){g.style.left=(nav.offsetLeft+nav.offsetWidth-g.offsetWidth)+'px';g.style.top=(nav.offsetTop+nav.offsetHeight+8)+'px';}};
    fit();window.addEventListener('resize',fit);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);setTimeout(fit,600);
    g.addEventListener('click',function(e){var b=e.target.closest('button[data-w]');if(!b)return;e.preventDefault();e.stopPropagation();
      var w=b.getAttribute('data-w');
      if(w==='share'&&navigator.share&&matchMedia('(pointer:coarse)').matches){var p=pageInfo();navigator.share({title:p.title,url:p.url}).catch(function(){});return;}
      openPop(b,w==='share'?shareHtml():w==='lang'?langHtml():moreHtml());});
  });
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
