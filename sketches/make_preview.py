# Draws the picture people see when the link is shared: sketches/preview.png (1200x630)
import base64,subprocess,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
CSS=''.join(f"@font-face{{font-family:Barlow;font-weight:{w};src:url(data:font/woff2;base64,{b64(f'fonts/barlow-{w}.woff2')}) format('woff2')}}" for w in(600,700))
# link preview, 1200x630, on a 30px grid
D={0:'011101000110001100011000101110',2:'111100000100010001000100011111',6:'011101000011110100011000101110'}
U=30;box=lambda x,y,w=1,h=1,st='':f'<i style="left:{x*U}px;top:{y*U}px;width:{w*U+1}px;height:{h*U+1}px;{st}"></i>'
g=''.join(box(2+k*6+i%5,2+i//5,st='background:var(--i)') for k,c in enumerate([2,0,2,6]) for i,b in enumerate(D[c]) if b=='1')
kinds={'r':'background:var(--i)','p':'background:linear-gradient(135deg,var(--i) 50%,var(--p) 50%);box-shadow:inset 0 0 0 1px var(--i)','w':'background:linear-gradient(45deg,transparent 46%,var(--i) 46% 54%,transparent 54%),linear-gradient(-45deg,transparent 46%,var(--i) 46% 54%,transparent 54%),var(--p);box-shadow:inset 0 0 0 2px var(--i)'}
marks=''.join(box(28+(i%5)*2,2+(i//5)*2,2,2,kinds[c]+';border:3px solid var(--p);box-sizing:border-box;background-origin:border-box;outline:1px solid var(--i);outline-offset:-3px') for i,c in enumerate('rprwrwrrpwpwrrw'))
page=f'''<!doctype html><style>{CSS}:root{{--i:#1d2f9c;--p:#f2d64b}}body{{margin:0;width:1200px;height:630px;overflow:hidden;position:relative;color:var(--i);font-family:Barlow;background:linear-gradient(var(--i) 1px,transparent 1px) 0 0/{U}px {U}px,linear-gradient(90deg,var(--i) 1px,transparent 1px) 0 0/{U}px {U}px,var(--p)}}i{{position:absolute}}div{{position:absolute;background:var(--p);box-sizing:border-box;border:1px solid var(--i);display:flex;align-items:center}}</style>{g}{marks}<div style="left:60px;top:300px;width:1081px;height:151px;font-size:118px;font-weight:700;padding:0 22px;letter-spacing:-2px">Who got it right?</div><div style="left:60px;top:480px;width:721px;height:91px;font-size:31px;font-weight:600;padding:0 24px;white-space:nowrap">Predictions from investors and writers, scored.</div><div style="left:840px;top:480px;width:301px;height:91px;font-size:35px;font-weight:700;padding:0;justify-content:center;background:var(--i);color:var(--p)">itagedwell.com</div>'''
open('/tmp/og.html','w').write(page)
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars','--user-data-dir=/tmp/chr-og','--window-size=1200,630','--screenshot='+os.path.abspath('sketches/preview.png'),'file:///tmp/og.html'],check=True,capture_output=True)
