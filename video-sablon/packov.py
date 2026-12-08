from playwright.sync_api import sync_playwright
import os
A=lambda f:'file://'+os.path.abspath(f)
HEAD='<!DOCTYPE html><html><head><meta charset=utf-8><link rel=stylesheet href="node_modules/@fontsource/poppins/700.css"><link rel=stylesheet href="node_modules/@fontsource/poppins/800.css"><link rel=stylesheet href="node_modules/@fontsource/poppins/500.css"><style>*{margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;font-family:Poppins,sans-serif;background:transparent}.p{position:absolute;filter:drop-shadow(0 18px 24px rgba(0,0,0,.55))}.chip{position:absolute;background:#a8e07a;color:#134094;font-weight:800;font-size:26px;letter-spacing:2px;padding:8px 18px;border-radius:14px;box-shadow:0 6px 16px rgba(0,0,0,.35)}</style></head><body>'
def shot(name,body,bg=False):
    open('po.html','w').write(HEAD+body+'</body></html>')
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920})
        pg.goto(A('po.html'));pg.wait_for_timeout(600);pg.screenshot(path=name,omit_background=not bg);b.close()
shot('ovL.png',f'<img class=p src="{A("sol.png")}" style="left:36px;bottom:90px;width:300px"><div class=chip style="left:50px;bottom:440px">EKİM ÖNCESİ</div>')
shot('ovR.png',f'<img class=p src="{A("kon.png")}" style="right:56px;bottom:90px;height:390px"><div class=chip style="right:36px;bottom:500px">DİKİM SONRASI</div>')
