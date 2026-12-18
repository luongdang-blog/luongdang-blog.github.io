#!/usr/bin/env python3
"""Đặt menu trên cùng thành: Góc Suy Niệm · Sách · Nhạc (Luong chốt 18/12/2026).
Nút trang đang xem mang aria-current (màu đỏ sẫm). Chạy lại an toàn.
Cách dùng: python3 menu.py   (chạy trong thư mục gốc kho blog)"""
import re,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES={'index.html':'','sach/index.html':'sach','nhac/index.html':'nhac','_nguon/template.html':'nhac','suy-niem/index.html':'suy-niem'}
ITEMS=[('suy-niem','Suy Niệm','navReflect'),('sach','Sách','navBooks'),('nhac','Nhạc','navMusic')]
def ul(cur,pre,dt):
    out=[]
    for d,lab,key in ITEMS:
        href='index.html' if d==cur else pre+d+'/index.html'
        a=' aria-current="page"' if d==cur else ''
        t=f' data-t="{key}"' if dt else ''
        out.append(f'      <li><a href="{href}"{a}{t}>{lab}</a></li>')
    return '<ul>\n'+'\n'.join(out)+'\n    </ul>'
for p,cur in PAGES.items():
    f=os.path.join(ROOT,p)
    if not os.path.exists(f): continue
    s=open(f,encoding='utf-8').read()
    pre='' if cur=='' else '../'
    dt='data-t="navBooks"' in s
    s=re.sub(r'(<nav class="nav">.*?)<ul>.*?</ul>',lambda m:m.group(1)+ul(cur,pre,dt),s,count=1,flags=re.S)
    open(f,'w',encoding='utf-8').write(s); print('menu ok',p)
