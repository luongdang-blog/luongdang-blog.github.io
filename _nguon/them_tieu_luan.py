#!/usr/bin/env python3
"""Đăng một bài tiểu luận SONG NGỮ lên GÓC SUY NIỆM (Luong chốt 18/12/2026, song ngữ từ phiên bản 2).
Tạo trang suy-niem/<dir>/index.html (chữ thân bài 24px, nút TRỞ VỀ GÓC SUY NIỆM, nút 3D, VỀ ĐẦU TRANG)
+ bản Anh suy-niem/<dir>/en-index.html (nút Tiếng Việt/English nối hai trang)
và chèn bài LÊN ĐẦU danh sách ESSAYS trong suy-niem/index.html. Chạy lại cùng <dir> = cập nhật bài.

Cách dùng:
  python3 _nguon/them_tieu_luan.py --dir ten-bai-khong-dau --title "Tên bài" --date "18/12/2026" \
      --summary "Một hai câu giới thiệu" --file bai.md \
      --en-title "English title" --en-summary "One-line intro" --en-file bai-en.md
Tệp bài (.md hoặc .txt): đoạn văn cách nhau bằng một dòng trống;
  "## Tiêu đề mục" = tiêu đề phụ; "> câu" = câu trích dẫn; "* * *" = dấu ngắt đoạn; **đậm**, *nghiêng*."""
import argparse,html,json,os,re,subprocess,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap=argparse.ArgumentParser()
for k in('dir','title','file'): ap.add_argument('--'+k,required=True)
ap.add_argument('--date',default=''); ap.add_argument('--summary',default='')
ap.add_argument('--en-title',default=''); ap.add_argument('--en-summary',default=''); ap.add_argument('--en-file',default='')
a=ap.parse_args()
if not re.fullmatch(r'[a-z0-9-]+',a.dir): sys.exit('--dir chỉ gồm chữ thường không dấu, số và dấu gạch ngang')
def inline(t):
    t=html.escape(t,quote=False)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    return re.sub(r'(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)',r'<em>\1</em>',t)
def conv(path):
  body=[]
  for blk in re.split(r'\n\s*\n',open(path,encoding='utf-8').read().replace('\r','').strip()):
      b=blk.strip()
      if not b: continue
      if b.startswith('## '): body.append('<h2>'+inline(b[3:].strip())+'</h2>')
      elif re.fullmatch(r'[*\s]{3,}|-{3,}',b): body.append('<p class="sep">✦ ✦ ✦</p>')
      elif b.startswith('>'): body.append('<blockquote>'+inline(re.sub(r'^>\s?','',b,flags=re.M).replace('\n',' '))+'</blockquote>')
      else: body.append('<p>'+inline(b.replace('\n',' '))+'</p>')
  return body
E=html.escape
HAS_EN=bool(a.en_file and a.en_title)
LAB={'vi':dict(lang='vi',site='Luong Dang Blog – Góc Suy Niệm',sec='Góc Suy Niệm',brand='Nhạc và Sách',nav=('Suy Niệm','Sách','Nhạc'),
               back='← TRỞ VỀ GÓC SUY NIỆM',foot='© 2026 Luong Dang · Tiểu luận cá nhân.',me='Luong Dang',back_href='../index.html'),
     'en':dict(lang='en',site='Luong Dang Blog – Reflections',sec='Reflections',brand='Music & Books',nav=('Reflections','Books','Music'),
               back='← BACK TO REFLECTIONS',foot='© 2026 Luong Dang · Personal essays.',me='Luong Dang',back_href='../index.html#en')}
def page(lang,title,summary,body):
    L=LAB[lang]; fn='index.html' if lang=='vi' else 'en-index.html'
    sw=''
    if HAS_EN:
        sw=('<div class="langsw" role="group" aria-label="Ngôn ngữ / Language">'
            f'<a href="index.html" data-lang="vi"{" class=\"on\"" if lang=="vi" else ""}>Tiếng Việt</a>'
            f'<a href="en-index.html" data-lang="en"{" class=\"on\"" if lang=="en" else ""}>English</a></div>'
            '<script>document.querySelectorAll(".langsw a").forEach(function(a){a.addEventListener("click",function(){try{localStorage.setItem("ld-lang",a.dataset.lang)}catch(e){}})});'
            f'try{{localStorage.setItem("ld-lang","{lang}")}}catch(e){{}}</script>')
    meta=f'{L["me"]} · {E(a.date)}' if a.date else L['me']
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="form-github" content="24px">
<meta name="description" content="{E(summary or title)}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{L['site']}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(summary)}">
<meta property="og:url" content="https://luongdang-blog.github.io/suy-niem/{a.dir}/{'' if lang=='vi' else fn}">
<meta property="og:image" content="https://luongdang-blog.github.io/og-blog.jpg?v=1">
<title>{E(title)} – {L['sec']} · Luong Dang Blog</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500&family=Be+Vietnam+Pro:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../assets/site.css?v=20261218">
<style>
.topbar{{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin:18px 0 6px}}
#ldback{{display:inline-block;padding:12px 22px;border-radius:10px;background:#7a8a05;color:#fff!important;text-decoration:none;font:700 18px/1.2 "Be Vietnam Pro",Arial,sans-serif;letter-spacing:.03em}}
#ldback:hover{{background:#8fa10a}}
.langsw{{display:flex;gap:10px;align-items:center;flex-wrap:wrap}}
.langsw a{{display:inline-block;min-width:118px;text-align:center;padding:10px 18px;border-radius:10px;background:#111;color:#fff!important;border:2px solid #fff;font:700 21px/1.2 Arial,"Helvetica Neue",Helvetica,sans-serif;text-decoration:none;box-shadow:0 3px 8px rgba(0,0,0,.35)}}
.langsw a.on{{background:#d32f2f}}
.essay{{max-width:860px;margin:10px auto 40px;background:#fffdf7;border:1px solid #ead9b8;border-radius:22px;padding:44px clamp(20px,5vw,60px) 50px}}
.essay h1{{margin:0 0 8px;font:700 clamp(34px,5vw,48px)/1.2 "Playfair Display",Georgia,serif;color:#2b1d14}}
.essay .meta{{font-size:17px;color:#7a1414;font-weight:600;margin-bottom:26px}}
.essay .body{{font-size:24px;line-height:1.75;color:#2a221c}}
.essay .body p{{margin:0 0 1em;text-align:justify}}
.essay .body h2{{font:700 28px/1.3 "Playfair Display",Georgia,serif;color:#1f3a34;margin:1.4em 0 .6em}}
.essay .body blockquote{{margin:1.2em 0;padding:6px 0 6px 22px;border-left:4px solid #8e1f1f;font-style:italic;color:#4a3a2e}}
.essay .body .sep{{text-align:center;color:#b08a4a;letter-spacing:.4em}}
@media(max-width:600px){{.essay{{padding:28px 18px 34px;border-radius:16px}}#ldback{{font-size:16px;padding:10px 16px}}.langsw a{{min-width:96px;padding:8px 12px;font-size:17px}}}}
</style>
</head>
<body>
<div class="wrap">
  <nav class="nav">
    <a class="brand" href="../../index.html"><b>L</b><span class="bt">Luong Dang Blog<small>{L['brand']}</small></span></a>
    <ul>
      <li><a href="{L['back_href']}" aria-current="page">{L['nav'][0]}</a></li>
      <li><a href="../../sach/index.html{'#en' if lang=='en' else ''}">{L['nav'][1]}</a></li>
      <li><a href="../../nhac/index.html">{L['nav'][2]}</a></li>
    </ul>
  </nav>
  <div class="topbar"><a id="ldback" href="{L['back_href']}">{L['back']}</a>{sw}</div>
  <article class="essay">
    <h1>{E(title)}</h1>
    <div class="meta">{meta}</div>
    <div class="body">
{chr(10).join(body)}
    </div>
  </article>
  <footer class="foot"><span>{L['foot']}</span><span class="orn">✦ ✦ ✦</span></footer>
</div>
</body>
</html>
'''
d=os.path.join(ROOT,'suy-niem',a.dir); os.makedirs(d,exist_ok=True)
outs=[os.path.join(d,'index.html')]
open(outs[0],'w',encoding='utf-8').write(page('vi',a.title,a.summary,conv(a.file)))
enp=os.path.join(d,'en-index.html')
if HAS_EN:
    open(enp,'w',encoding='utf-8').write(page('en',a.en_title,a.en_summary,conv(a.en_file))); outs.append(enp)
elif os.path.exists(enp): os.remove(enp)
# chèn / cập nhật dòng trong danh sách
lp=os.path.join(ROOT,'suy-niem','index.html'); s=open(lp,encoding='utf-8').read()
row={'dir':a.dir,'title':a.title,'date':a.date,'summary':a.summary}
if HAS_EN: row.update(en=a.en_title,enSummary=a.en_summary)
line='  '+json.dumps(row,ensure_ascii=False)
s=re.sub(r'\n  \{"dir": "'+re.escape(a.dir)+r'".*?\},?(?=\n)','',s)
m=re.search(r'const ESSAYS = \[\n',s); rest=s[m.end():]
sep=',' if rest.lstrip().startswith('{') else ''
s=s[:m.end()]+line+sep+'\n'+rest
open(lp,'w',encoding='utf-8').write(s)
n=os.path.join(ROOT,'_nguon')
subprocess.run([sys.executable,os.path.join(n,'totop.py'),*outs],check=True)
subprocess.run([sys.executable,os.path.join(n,'nut3d.py'),*outs],check=True)
print('Đã đăng:',*outs)
if not HAS_EN: print('CHÚ Ý: chưa có bản tiếng Anh (--en-title, --en-file).')
