#!/usr/bin/env python3
"""Gắn nút đỏ "↑ VỀ ĐẦU TRANG" (bản Anh "↑ BACK TO TOP") ở góc dưới bên phải.
Trang sách có nút HOME tròn ở góc phải thì nút này đứng ngay phía trên nút HOME.
Cách dùng: python3 totop.py trang1.html ...   (chạy lại an toàn: thay khối cũ)"""
import re,sys
def block(en, above_home):
    lab='↑ BACK TO TOP' if en else '↑ VỀ ĐẦU TRANG'
    b1,b2=('106px','88px') if above_home else ('22px','16px')
    r1,r2=('18px','12px')
    return ('<style id="totop-css">#totop{position:fixed;right:'+r1+';bottom:'+b1+';z-index:60;display:flex;align-items:center;gap:8px;padding:13px 22px;border:0;border-radius:999px;cursor:pointer;'
     'font:700 18px/1.2 "Be Vietnam Pro",Arial,system-ui,sans-serif;letter-spacing:.04em;color:#fff;'
     'background:linear-gradient(180deg,#ea5148 0%,#c9302c 55%,#b52323 100%);box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 5px 0 #8a1c1c,0 10px 18px -4px rgba(120,20,20,.45);'
     'text-shadow:0 1px 1px rgba(0,0,0,.3);opacity:0;visibility:hidden;transform:translateY(10px);transition:opacity .2s,transform .2s,visibility .2s}'
     '#totop.show{opacity:1;visibility:visible;transform:none}#totop:hover{filter:brightness(1.07)}#totop:active{transform:translateY(4px);box-shadow:inset 0 1px 0 rgba(255,255,255,.3),0 1px 0 #8a1c1c}'
     '@media(max-width:600px){#totop{font-size:15px;padding:10px 15px;right:'+r2+';bottom:'+b2+'}}@media print{#totop{display:none}}</style>'
     f'<button id="totop" type="button" aria-label="{lab[2:]}">{lab}</button>'
     '<script>(function(){var b=document.getElementById("totop");function f(){b.classList.toggle("show",window.scrollY>300)}'
     'window.addEventListener("scroll",f,{passive:true});f();b.addEventListener("click",function(){window.scrollTo({top:0,behavior:"smooth"})});})();</script>')
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    s=re.sub(r'<style id="totop-css">.*?</style>\s*<button id="totop".*?</button>\s*<script>\(function\(\)\{var b=document\.getElementById\("totop"\).*?</script>\s*','',s,flags=re.S)
    en=f.split('/')[-1].startswith('en-')
    home='class="home3d"' in s
    i=s.rindex('</body>'); s=s[:i]+block(en,home)+'\n'+s[i:]
    open(f,'w',encoding='utf-8').write(s); print('ok',f,'(trên nút HOME)' if home else '')
