/* MỤC LỤC — nút dải dấu trang xanh mực chữ vàng, mở bảng danh sách bài/sách.
   Dùng: <script src="../assets/mucluc.js?v=1" data-vi="MỤC LỤC BÀI VIẾT" data-en="CONTENTS" defer></script>
   Tự đọc các thẻ <article> trong #shelf, nên tự cập nhật khi thêm bài/sách. */
(function(){
  var me=document.currentScript;
  var LBL={vi:me.getAttribute('data-vi')||'MỤC LỤC',en:me.getAttribute('data-en')||'CONTENTS'};
  var TX={vi:{short:'MỤC LỤC',search:'Gõ vài chữ để tìm…',none:'Không tìm thấy.',close:'Đóng'},
          en:{short:'CONTENTS',search:'Type to search…',none:'Nothing found.',close:'Close'}};
  var css=document.createElement('style'); css.id='mucluc-css';
  css.textContent=
  '#mlbtn{position:fixed;top:96px;right:0;z-index:70;border:0;padding:0;background:none;cursor:pointer;'+
   'filter:drop-shadow(0 5px 0 #0c1f3d) drop-shadow(0 10px 12px rgba(10,25,50,.45));transition:transform .15s}'+
  '#mlbtn span{display:flex;align-items:center;gap:10px;padding:13px 34px 13px 20px;'+
   'clip-path:polygon(0 0,100% 0,calc(100% - 16px) 50%,100% 100%,0 100%);border-radius:10px 0 0 10px;'+
   'background:linear-gradient(180deg,#3b6cad 0%,#1f4479 52%,#15315c 100%);'+
   'box-shadow:inset 0 2px 0 rgba(255,255,255,.35),inset 0 -4px 0 rgba(0,0,0,.25);'+
   'color:#f8dc84;font:700 17px/1.2 "Be Vietnam Pro",Arial,system-ui,sans-serif;letter-spacing:.03em;'+
   'text-shadow:0 1px 1px rgba(0,0,0,.45);white-space:nowrap}'+
  '#mlbtn .ic{font-size:20px;line-height:1}'+
  '#mlbtn:hover{transform:translateX(-4px)}#mlbtn:active{transform:translate(-4px,3px)}'+
  '#mlbtn .s{display:none}'+
  '#mlpanel{position:fixed;top:150px;right:16px;z-index:80;width:min(440px,calc(100vw - 24px));max-height:calc(100vh - 175px);'+
   'display:none;flex-direction:column;background:#fbf8f1;border:2px solid #1f4479;border-radius:16px;overflow:hidden;'+
   'box-shadow:0 8px 0 #0c1f3d,0 22px 40px rgba(10,25,50,.45);font-family:"Be Vietnam Pro",Arial,system-ui,sans-serif}'+
  '#mlpanel.open{display:flex}'+
  '#mlpanel .hd{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 14px 12px 18px;'+
   'background:linear-gradient(180deg,#3b6cad,#1f4479 60%,#15315c);color:#f8dc84;font-weight:700;font-size:18px;letter-spacing:.03em}'+
  '#mlpanel .x{border:0;background:rgba(255,255,255,.15);color:#f8dc84;font-size:20px;width:36px;height:36px;border-radius:50%;cursor:pointer}'+
  '#mlpanel input{margin:12px 14px 6px;padding:11px 14px;font:400 17px "Be Vietnam Pro",Arial,sans-serif;border:1.5px solid #b9c6da;border-radius:10px;outline:none;background:#fff}'+
  '#mlpanel input:focus{border-color:#1f4479}'+
  '#mlpanel ol{list-style:none;margin:0;padding:4px 8px 12px;overflow:auto}'+
  '#mlpanel li a{display:flex;align-items:center;gap:12px;padding:10px 10px;border-radius:10px;text-decoration:none;color:#1c2430;border-bottom:1px solid #ece4d3}'+
  '#mlpanel li a:hover{background:#e7eef8}'+
  '#mlpanel li .n{flex:none;min-width:30px;font-weight:700;color:#1f4479;font-size:16px}'+
  '#mlpanel li img{flex:none;width:38px;height:56px;object-fit:cover;border-radius:4px;box-shadow:0 2px 5px rgba(0,0,0,.25)}'+
  '#mlpanel li .t{font-size:17px;line-height:1.35;font-weight:600}'+
  '#mlpanel li .d{display:block;font-size:14px;font-weight:400;color:#7a1414;margin-top:2px}'+
  '#mlpanel .none{padding:14px 18px;color:#6b5a4c}'+
  '.ml-flash{animation:mlflash 2.2s ease}'+
  '@keyframes mlflash{0%,60%{box-shadow:0 0 0 5px #3b6cad,0 0 26px 6px rgba(59,108,173,.6)}100%{}}'+
  '@media(max-width:600px){#mlbtn{top:auto;bottom:16px;right:auto;left:0}'+
   '#mlbtn span{font-size:15px;padding:10px 28px 10px 14px}#mlbtn .l{display:none}#mlbtn .s{display:inline}'+
   '#mlpanel{top:auto;bottom:80px;left:12px;right:12px;width:auto;max-height:calc(100vh - 110px)}}'+
  '@media print{#mlbtn,#mlpanel{display:none!important}}';
  document.head.appendChild(css);

  var btn=document.createElement('button'); btn.id='mlbtn'; btn.type='button';
  btn.innerHTML='<span><b class="ic">☰</b><b class="l"></b><b class="s"></b></span>';
  var pn=document.createElement('div'); pn.id='mlpanel'; pn.setAttribute('role','dialog');
  pn.innerHTML='<div class="hd"><span class="tt"></span><button class="x" type="button">✕</button></div><input type="search"><ol></ol>';
  document.body.appendChild(btn); document.body.appendChild(pn);
  var inp=pn.querySelector('input'), ol=pn.querySelector('ol');

  function lang(){return (document.documentElement.lang||'vi').slice(0,2)==='en'?'en':'vi';}
  function label(){var l=lang(); btn.querySelector('.l').textContent=LBL[l]; btn.querySelector('.s').textContent=TX[l].short;
    btn.setAttribute('aria-label',LBL[l]); pn.querySelector('.tt').textContent='☰ '+LBL[l];
    inp.placeholder=TX[l].search; pn.querySelector('.x').setAttribute('aria-label',TX[l].close);}
  function items(){return Array.prototype.slice.call(document.querySelectorAll('#shelf article')).map(function(a,i){
    var h=a.querySelector('h2'), go=a.querySelector('a.go'), m=a.querySelector('.meta'), im=a.querySelector('img');
    return {el:a,i:i+1,t:(h?h.textContent:go?go.textContent:'').trim(),d:m?m.textContent.trim():'',img:(!h&&im)?im.getAttribute('src'):''};});}
  function norm(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d');}
  function fill(){var q=norm(inp.value.trim()), all=items(), html='';
    all.forEach(function(it,k){ if(q&&norm(it.t).indexOf(q)<0) return;
      html+='<li><a href="#" data-k="'+k+'">'+(it.img?'<img src="'+it.img+'" alt="">':'<span class="n">'+it.i+'.</span>')+
        '<span class="t"></span></a></li>';});
    ol.innerHTML=html||'<li class="none">'+TX[lang()].none+'</li>';
    ol.querySelectorAll('a').forEach(function(a){var it=all[+a.dataset.k]; var t=a.querySelector('.t');
      t.textContent=it.t; if(it.d){var d=document.createElement('span'); d.className='d'; d.textContent=it.d; t.appendChild(d);}
      a.addEventListener('click',function(ev){ev.preventDefault(); close(); var el=it.el;
        var y=el.getBoundingClientRect().top+window.scrollY-20; window.scrollTo({top:y,behavior:'smooth'});
        el.classList.remove('ml-flash'); void el.offsetWidth; el.classList.add('ml-flash');});});}
  function open(){label(); inp.value=''; fill(); pn.classList.add('open'); if(window.innerWidth>600) inp.focus();}
  function close(){pn.classList.remove('open');}
  btn.addEventListener('click',function(e){e.stopPropagation(); pn.classList.contains('open')?close():open();});
  pn.querySelector('.x').addEventListener('click',close);
  pn.addEventListener('click',function(e){e.stopPropagation();});
  document.addEventListener('click',close);
  document.addEventListener('keydown',function(e){if(e.key==='Escape')close();});
  inp.addEventListener('input',fill);
  new MutationObserver(function(){label(); if(pn.classList.contains('open'))fill();}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
  label();
})();
