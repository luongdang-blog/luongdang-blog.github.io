#!/usr/bin/env python3
"""Đăng một bài tiểu luận lên GÓC SUY NIỆM (Luong chốt 18/12/2026).
Tạo trang suy-niem/<dir>/index.html (chữ thân bài 24px, nút TRỞ VỀ GÓC SUY NIỆM, nút 3D, VỀ ĐẦU TRANG)
và chèn bài LÊN ĐẦU danh sách ESSAYS trong suy-niem/index.html. Chạy lại cùng <dir> = cập nhật bài.

Cách dùng:
  python3 _nguon/them_tieu_luan.py --dir ten-bai-khong-dau --title "Tên bài" --date "18/12/2026" \
      --summary "Một hai câu giới thiệu" --file bai.md
Tệp bài (.md hoặc .txt): đoạn văn cách nhau bằng một dòng trống;
  "## Tiêu đề mục" = tiêu đề phụ; "> câu" = câu trích dẫn; "* * *" = dấu ngắt đoạn; **đậm**, *nghiêng*."""
import argparse,html,json,os,re,subprocess,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap=argparse.ArgumentParser()
for k in('dir','title','file'): ap.add_argument('--'+k,required=True)
ap.add_argument('--date',default=''); ap.add_argument('--summary',default='')
a=ap.parse_args()
if not re.fullmatch(r'[a-z0-9-]+',a.dir): sys.exit('--dir chỉ gồm chữ thường không dấu, số và dấu gạch ngang')
def inline(t):
    t=html.escape(t,quote=False)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    return re.sub(r'(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)',r'<em>\1</em>',t)
body=[]
for blk in re.split(r'\n\s*\n',open(a.file,encoding='utf-8').read().replace('\r','').strip()):
    b=blk.strip()
    if not b: continue
    if b.startswith('## '): body.append('<h2>'+inline(b[3:].strip())+'</h2>')
    elif re.fullmatch(r'[*\s]{3,}|-{3,}',b): body.append('<p class="sep">✦ ✦ ✦</p>')
    elif b.startswith('>'): body.append('<blockquote>'+inline(re.sub(r'^>\s?','',b,flags=re.M).replace('\n',' '))+'</blockquote>')
    else: body.append('<p>'+inline(b.replace('\n',' '))+'</p>')
E=html.escape
page=f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="form-github" content="24px">
<meta name="description" content="{E(a.summary or a.title)}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Luong Dang Blog – Góc Suy Niệm">
<meta property="og:title" content="{E(a.title)}">
<meta property="og:description" content="{E(a.summary)}">
<meta property="og:url" content="https://luongdang-blog.github.io/suy-niem/{a.dir}/">
<meta property="og:image" content="https://luongdang-blog.github.io/og-blog.jpg?v=1">
<title>{E(a.title)} – Góc Suy Niệm · Luong Dang Blog</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500&family=Be+Vietnam+Pro:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../assets/site.css?v=20261218">
<style>
#ldback{{display:inline-block;margin:18px 0 6px;padding:12px 22px;border-radius:10px;background:#7a8a05;color:#fff!important;text-decoration:none;font:700 18px/1.2 "Be Vietnam Pro",Arial,sans-serif;letter-spacing:.03em}}
#ldback:hover{{background:#8fa10a}}
.essay{{max-width:860px;margin:10px auto 40px;background:#fffdf7;border:1px solid #ead9b8;border-radius:22px;padding:44px clamp(20px,5vw,60px) 50px}}
.essay h1{{margin:0 0 8px;font:700 clamp(34px,5vw,48px)/1.2 "Playfair Display",Georgia,serif;color:#2b1d14}}
.essay .meta{{font-size:17px;color:#7a1414;font-weight:600;margin-bottom:26px}}
.essay .body{{font-size:24px;line-height:1.75;color:#2a221c}}
.essay .body p{{margin:0 0 1em;text-align:justify}}
.essay .body h2{{font:700 28px/1.3 "Playfair Display",Georgia,serif;color:#1f3a34;margin:1.4em 0 .6em}}
.essay .body blockquote{{margin:1.2em 0;padding:6px 0 6px 22px;border-left:4px solid #8e1f1f;font-style:italic;color:#4a3a2e}}
.essay .body .sep{{text-align:center;color:#b08a4a;letter-spacing:.4em}}
@media(max-width:600px){{.essay{{padding:28px 18px 34px;border-radius:16px}}#ldback{{font-size:16px;padding:10px 16px}}}}
</style>
</head>
<body>
<div class="wrap">
  <nav class="nav">
    <a class="brand" href="../../index.html"><b>L</b><span class="bt">Luong Dang Blog<small>Nhạc và Sách</small></span></a>
    <ul>
      <li><a href="../index.html" aria-current="page">Suy Niệm</a></li>
      <li><a href="../../sach/index.html">Sách</a></li>
      <li><a href="../../nhac/index.html">Nhạc</a></li>
    </ul>
  </nav>
  <a id="ldback" href="../index.html">← TRỞ VỀ GÓC SUY NIỆM</a>
  <article class="essay">
    <h1>{E(a.title)}</h1>
    {f'<div class="meta">Luong Dang · {E(a.date)}</div>' if a.date else '<div class="meta">Luong Dang</div>'}
    <div class="body">
{chr(10).join(body)}
    </div>
  </article>
  <footer class="foot"><span>© 2026 Luong Dang · Tiểu luận cá nhân.</span><span class="orn">✦ ✦ ✦</span></footer>
</div>
</body>
</html>
'''
d=os.path.join(ROOT,'suy-niem',a.dir); os.makedirs(d,exist_ok=True)
out=os.path.join(d,'index.html'); open(out,'w',encoding='utf-8').write(page)
# chèn / cập nhật dòng trong danh sách
lp=os.path.join(ROOT,'suy-niem','index.html'); s=open(lp,encoding='utf-8').read()
line='  '+json.dumps({'dir':a.dir,'title':a.title,'date':a.date,'summary':a.summary},ensure_ascii=False)
s=re.sub(r'\n  \{"dir": "'+re.escape(a.dir)+r'".*?\},?(?=\n)','',s)
m=re.search(r'const ESSAYS = \[\n',s); rest=s[m.end():]
sep=',' if rest.lstrip().startswith('{') else ''
s=s[:m.end()]+line+sep+'\n'+rest
open(lp,'w',encoding='utf-8').write(s)
n=os.path.join(ROOT,'_nguon')
subprocess.run([sys.executable,os.path.join(n,'totop.py'),out],check=True)
subprocess.run([sys.executable,os.path.join(n,'nut3d.py'),out],check=True)
print('Đã đăng:',out)
