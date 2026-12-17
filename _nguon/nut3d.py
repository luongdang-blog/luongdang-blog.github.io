#!/usr/bin/env python3
"""Gắn khối CSS "nut3d" làm MỌI nút trên blog thành nút nổi 3D có đổ bóng (Luong chốt 17/12/2026).
Nút đã 3D sẵn (menu Sách/Nhạc, VỀ ĐẦU TRANG, HOME, nút chọn tầng .btn3d, ✎ SỬA) giữ nguyên.
Nút được làm 3D: TRỞ VỀ TỦ SÁCH (#ldback), MỤC LỤC (.toc-btn, #fab-toc), Tiếng Việt/English (.langsw a),
thanh chọn tầng (nav.tiernav a), nút tên sách trên kệ (.bk .go).
Màu từng nút giữ nguyên; chỉ thêm lớp bóng sáng phía trên, cạnh dày phía dưới và bóng đổ. Bấm thì nút lún xuống.
Cách dùng: python3 nut3d.py trang1.html ...  (chạy lại an toàn: thay khối cũ)"""
import re,sys
CSS='''<style id="nut3d">
#ldback,.toc-btn,#fab-toc,.langsw a{background-image:linear-gradient(180deg,rgba(255,255,255,.32) 0%,rgba(255,255,255,.07) 48%,rgba(0,0,0,.12) 100%)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.5),inset 0 -2px 0 rgba(0,0,0,.2),0 5px 0 rgba(0,0,0,.34),0 10px 18px -4px rgba(0,0,0,.4)!important;text-shadow:0 1px 1px rgba(0,0,0,.35);transition:transform .08s,box-shadow .08s,filter .15s}
#ldback:hover,.toc-btn:hover,#fab-toc:hover,.langsw a:hover{filter:brightness(1.1)}
#ldback:active,.toc-btn:active,#fab-toc:active,.langsw a:active{transform:translateY(4px);box-shadow:inset 0 1px 0 rgba(255,255,255,.4),0 1px 0 rgba(0,0,0,.34),0 3px 6px -2px rgba(0,0,0,.35)!important}
nav.tiernav a{background-image:linear-gradient(180deg,rgba(255,255,255,.22) 0%,rgba(255,255,255,.04) 50%,rgba(0,0,0,.14) 100%)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 3px 0 rgba(0,0,0,.4),0 6px 10px -3px rgba(0,0,0,.4)!important;transition:transform .08s,box-shadow .08s,filter .15s}
nav.tiernav a:hover{filter:brightness(1.12)}
nav.tiernav a:active{transform:translateY(3px);box-shadow:inset 0 1px 0 rgba(255,255,255,.3),0 0 0 rgba(0,0,0,.4)!important}
.bk .go{background-image:linear-gradient(180deg,#fff7f4 0%,#f9e6e2 52%,#efcfc7 100%)!important;box-shadow:inset 0 1px 0 #fff,inset 0 -2px 0 rgba(160,80,70,.12),0 5px 0 #d6a398,0 11px 18px -6px rgba(120,60,50,.45)!important;transition:transform .08s,box-shadow .08s,filter .15s}
.bk .go:hover{filter:brightness(1.03)}
.bk .go:active{transform:translateY(4px);box-shadow:inset 0 1px 0 #fff,0 1px 0 #d6a398,0 3px 6px -2px rgba(120,60,50,.4)!important}
</style>'''
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    s=re.sub(r'<style id="nut3d">.*?</style>\s*','',s,flags=re.S)
    i=s.rfind('</head>')
    s=s[:i]+CSS+'\n'+s[i:] if i>=0 else CSS+s
    open(f,'w',encoding='utf-8').write(s)
print('nut3d:',len(sys.argv)-1,'trang')
