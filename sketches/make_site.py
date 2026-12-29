# Builds the online version: web/public (not in git, because it contains the photos). Run after make_sketch_2.py and make_share_file.py.
import os,shutil
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
t='It Aged Well';d='Predictions from investors and writers, scored. See who got it right.';u='https://itagedwell.com/'
og=''.join(f'<meta property="og:{k}" content="{v}">' for k,v in(('title',t),('description',d),('type','website'),('url',u),('image',u+'preview.png'),('image:width','1200'),('image:height','630'),('image:alt','2026. Who got it right?')))+'<meta name="twitter:card" content="summary_large_image">'+f'<link rel="canonical" href="{u}">'
s=open('share/index.html',encoding='utf-8').read();assert s.count('<style>')==1
n='<meta name="robots" content="noindex,nofollow">';assert s.count(n)==1;s=s.replace(n,'')   # the Wi-Fi copy stays hidden; the online one is listed
va='<script>window.va=window.va||function(){(window.vaq=window.vaq||[]).push(arguments)}</script><script defer src="/_vercel/insights/script.js"></script>'   # visitor counts, online version only
os.makedirs('web/public',exist_ok=True)
open('web/public/index.html','w',encoding='utf-8').write(s.replace('<style>',og+va+'<style>'))
shutil.copy('sketches/preview.png','web/public/preview.png');print('web/public ready')

open('web/public/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {u}sitemap.xml\n')
open('web/public/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{u}</loc></url></urlset>')
