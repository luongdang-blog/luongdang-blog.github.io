"""Thanh chuyển tầng (nav.tiernav) của sách 3 TẦNG TIỂU LUẬN: nút nổi 3D vàng, tầng đang đọc màu đỏ;
bỏ nhãn vàng 'ĐỌC TRONG … PHÚT · TẦNG x / 3' (Luong chốt 01/01/2027). Chạy lại an toàn.
Dùng: python3 _nguon/tiernav3d.py sach/<thư-mục>/*.html"""
import sys,re
CSS='''<style id="tiernav-3d">
html body nav.tiernav{gap:12px!important;padding:10px 10px 16px!important;align-items:center}
html body nav.tiernav a{display:inline-block;font-weight:700;color:#3b2400!important;text-decoration:none;padding:7px 16px 8px!important;border-radius:12px!important;border:1px solid #a87408!important;background:linear-gradient(180deg,#ffe98f 0%,#f7cf3c 45%,#e0a91c 100%)!important;box-shadow:0 5px 0 #8a5d05,0 9px 14px rgba(0,0,0,.4),inset 0 2px 0 rgba(255,255,255,.7),inset 0 -3px 6px rgba(120,70,0,.25)!important;text-shadow:0 1px 0 rgba(255,255,255,.45);transition:transform .08s,box-shadow .08s,filter .15s}
html body nav.tiernav a:hover{filter:brightness(1.06)}
html body nav.tiernav a.on{color:#fff!important;border-color:#7a1515!important;background:linear-gradient(180deg,#f0675d 0%,#c9302c 55%,#a11f1f 100%)!important;box-shadow:0 5px 0 #6e1212,0 9px 14px rgba(0,0,0,.45),inset 0 2px 0 rgba(255,255,255,.4),inset 0 -3px 6px rgba(60,0,0,.3)!important;text-shadow:0 1px 1px rgba(0,0,0,.35)}
html body nav.tiernav a:active{transform:translateY(4px);box-shadow:0 1px 0 #8a5d05,0 3px 6px rgba(0,0,0,.35)!important}
html body nav.tiernav a:focus-visible{outline:3px solid #fff;outline-offset:3px}
@media (max-width:640px){html body nav.tiernav{gap:9px!important;padding:8px 6px 14px!important}html body nav.tiernav a{padding:6px 10px 7px!important}}
</style>'''
for p in sys.argv[1:]:
    s=open(p,encoding='utf-8').read()
    o=s
    s=re.sub(r'<div class="k">\s*<span class="kbadge">[^<]*</span>\s*</div>\s*','',s)
    s=re.sub(r'<(span|div) class="kbadge">[^<]*</\1>\s*','',s)
    s=re.sub(r'(<div class="hdmain">\s*)<div class="tag">[^<]*</div>\s*',r'\1',s)
    if 'class="tiernav"' not in s:
        if s!=o: open(p,'w',encoding='utf-8').write(s); print('ok',p)
        continue
    s=re.sub(r'<style id="tiernav-3d">.*?</style>','',s,flags=re.S)
    i=s.rfind('</head>'); assert i>0,p
    s=s[:i]+CSS+s[i:]
    open(p,'w',encoding='utf-8').write(s); print('ok',p)
