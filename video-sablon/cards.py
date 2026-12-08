from playwright.sync_api import sync_playwright
import os
FONT=os.path.abspath('node_modules/@fontsource/poppins/files')
css=f"""<link rel="stylesheet" href="node_modules/@fontsource/poppins/500.css"><link rel="stylesheet" href="node_modules/@fontsource/poppins/800.css"><style>
body{{margin:0;width:1080px;height:1920px;font-family:Poppins,sans-serif;color:#fff;overflow:hidden}}
.bg{{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#134094 0%,#134094 55%,#0f3683 100%)}}
.card{{position:absolute;left:50%;top:640px;transform:translateX(-50%);background:#fff;border-radius:44px;padding:50px 70px;box-shadow:0 30px 80px rgba(0,0,0,.35)}}
.card img{{width:560px;display:block}}
.t{{position:absolute;left:0;right:0;text-align:center}}
.line{{position:absolute;left:50%;transform:translateX(-50%);width:120px;height:8px;border-radius:4px;background:#a8e07a}}
</style>"""
def render(name, body, transparent=False):
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
        open('c.html','w').write('<html><head><meta charset=utf-8>'+css+'</head><body>'+body+'</body></html>'); pg.goto('file://'+os.path.abspath('c.html')); pg.wait_for_timeout(500)
        pg.screenshot(path=name, omit_background=transparent); b.close()
render('intro.png','<div class="bg"></div><div class="card"><img src="file://'+os.path.abspath('leaf.png')+'"></div><div class="line" style="top:1040px"></div><div class="t" style="top:1090px;font-size:88px;font-weight:800;letter-spacing:4px">ARAZİDE</div><div class="t" style="top:1210px;font-size:38px;font-weight:500;opacity:.85">Sahadan gerçek uygulamalar</div>')
render('outro.png','<div class="bg"></div><div class="card" style="top:600px"><img src="file://'+os.path.abspath('leaf.png')+'"></div><div class="line" style="top:1000px"></div><div class="t" style="top:1050px;font-size:56px;font-weight:800">Programınızı birlikte kuralım</div><div class="t" style="top:1150px;font-size:44px;font-weight:500">WhatsApp: 0542 804 03 30</div><div class="t" style="top:1225px;font-size:40px;font-weight:500;opacity:.85">nbtagro.com</div>')
render('wm.png','<div style="position:absolute;right:40px;top:50px;background:#fff;border-radius:22px;padding:16px 24px"><img src="file://'+os.path.abspath('leaf.png')+'" style="width:190px;display:block"></div>',transparent=True)
