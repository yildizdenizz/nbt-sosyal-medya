from playwright.sync_api import sync_playwright
import os
L='file://'+os.path.abspath('leaf.png')
html=f"""<!DOCTYPE html><html><head><meta charset=utf-8>
<link rel=stylesheet href="node_modules/@fontsource/poppins/500.css"><link rel=stylesheet href="node_modules/@fontsource/poppins/600.css"><link rel=stylesheet href="node_modules/@fontsource/poppins/800.css">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:Poppins,sans-serif;color:#fff;background:#134094}}
.bg{{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#134094 0%,#134094 55%,#0f3683 100%);opacity:0;animation:bg 1.4s ease-out forwards}}
@keyframes bg{{from{{opacity:0;transform:scale(1.15)}}to{{opacity:1;transform:scale(1)}}}}
.ray{{position:absolute;left:-40%;top:0;width:60%;height:100%;background:linear-gradient(100deg,transparent 0%,rgba(255,255,255,.18) 50%,transparent 100%);transform:skewX(-15deg);opacity:0;animation:ray 1.1s 1.25s ease-in-out forwards}}
@keyframes ray{{0%{{left:-60%;opacity:1}}100%{{left:120%;opacity:1}}}}
.ring{{position:absolute;left:50%;top:760px;width:300px;height:300px;margin:-150px 0 0 -150px;border:6px solid #a8e07a;border-radius:50%;opacity:0;animation:ring .9s 1.2s ease-out forwards}}
@keyframes ring{{0%{{opacity:.9;transform:scale(.4)}}100%{{opacity:0;transform:scale(3.2)}}}}
.card{{position:absolute;left:50%;top:760px;transform:translate(-50%,-50%) scale(.6);background:#fff;border-radius:44px;padding:50px 70px;box-shadow:0 30px 90px rgba(0,0,0,.45);opacity:0;animation:card .55s 1.2s cubic-bezier(.2,1.4,.4,1) forwards}}
@keyframes card{{to{{opacity:1;transform:translate(-50%,-50%) scale(1)}}}}
.card img{{width:560px;display:block}}
.line{{position:absolute;left:50%;top:1010px;height:8px;border-radius:4px;background:#a8e07a;width:0;transform:translateX(-50%);animation:line .6s 2.1s ease-out forwards}}
@keyframes line{{to{{width:160px}}}}
.title{{position:absolute;left:0;right:0;top:1050px;text-align:center;font-size:96px;font-weight:800;letter-spacing:10px;opacity:0;transform:translateY(40px);animation:up .6s 2.2s ease-out forwards}}
.sub{{position:absolute;left:0;right:0;top:1180px;text-align:center;font-size:38px;font-weight:500;opacity:0;transform:translateY(30px);animation:up .6s 2.5s ease-out forwards}}
@keyframes up{{to{{opacity:.95;transform:none}}}}
.ep{{position:absolute;left:90px;right:90px;top:1340px;background:rgba(255,255,255,.1);border:2px solid rgba(168,224,122,.6);border-radius:28px;padding:34px 40px;opacity:0;transform:translateY(40px);animation:up .7s 3.2s ease-out forwards}}
.ep .k{{font-size:30px;font-weight:600;color:#a8e07a;letter-spacing:3px}}
.ep .r{{font-size:44px;font-weight:800;line-height:1.25;margin-top:10px}}
.ep .r span{{color:#a8e07a}}
</style></head><body><div class=bg></div><div class=ray></div><div class=ring></div>
<div class=card><img src="{L}"></div><div class=line></div>
<div class=title>ARAZİDE</div><div class=sub>Sahadan gerçek uygulamalar</div>
<div class=ep><div class=k>BU BÖLÜMDE</div><div class=r>Ekim öncesi <span>Solarite</span><br>Dikim sonrası <span>Konsorta Root</span></div></div>
</body></html>"""
open('intro2.html','w').write(html)
os.makedirs('if',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.goto('file://'+os.path.abspath('intro2.html'));pg.wait_for_timeout(800)
    for i in range(225):
        t=i/30*1000
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={t}}})")
        pg.screenshot(path=f'if/{i:04d}.png')
    b.close()
