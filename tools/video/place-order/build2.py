# Style 2: orange "Shop Guide" look — black tilted labels (Anton), handwritten notes (Caveat), taped phone, doodles. No MuvMuv.
import os, base64
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); FM = D + '/node_modules/@fontsource'; OUT = D + '/layers2'
def b64(p, mime='image/png'): return f'data:{mime};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def ff(name, w, fam): return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url({b64(f'{FM}/{name}/files/{name}-latin-{w}-normal.woff2','font/woff2')})}}"
FONTS = ''.join([ff('anton', 400, 'Anton'), ff('caveat', 700, 'Caveat'), ff('nunito', 800, 'Nunito'), ff('nunito', 900, 'Nunito')])
AV, QR = b64(D + '/avatar.png'), b64(D + '/qr.png')
SX, SY, SW, SH = 180, 500, 720, 1280
CSS = FONTS + f"""
*{{box-sizing:border-box;margin:0}} body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Nunito;color:#1d1a18}}
.bg{{position:absolute;inset:0;background:radial-gradient(circle at 30% 20%,#f9a23c,#ee8516 55%,#e2760c);}}
.bg:after{{content:'';position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.10) 1.5px,transparent 2px);background-size:18px 18px}}
.phone{{position:absolute;left:{SX-22}px;top:{SY-22}px;width:{SW+44}px;height:{SH+44}px;background:#fff8ec;border-radius:60px;box-shadow:0 26px 50px rgba(90,40,0,.35)}}
.tape{{position:absolute;width:190px;height:58px;background:rgba(255,240,205,.82);box-shadow:0 2px 6px rgba(0,0,0,.12)}}
.lab{{position:absolute;left:60px;top:118px;background:#1d1a18;color:#fff;font:400 112px/1 Anton;padding:20px 34px 16px;transform:rotate(-2.5deg);white-space:nowrap;letter-spacing:1px;box-shadow:8px 8px 0 rgba(0,0,0,.18)}}
.step{{position:absolute;left:66px;top:44px;font:700 58px Caveat;color:#fff3dc;transform:rotate(-3deg)}}
.tag{{position:absolute;left:70px;top:296px;background:#fff3dc;color:#1d1a18;font:900 36px Nunito;padding:14px 26px;transform:rotate(1.5deg);box-shadow:4px 4px 0 rgba(0,0,0,.15);max-width:940px}}
.tag b{{color:#e2760c}}
.foot{{position:absolute;left:40px;right:40px;bottom:26px;height:90px;display:flex;align-items:center;gap:16px;color:#fff3dc}}
.foot img.av{{width:66px;height:66px;border-radius:50%;border:3px solid #fff3dc}} .foot .t{{font:900 24px Nunito}} .foot .t span{{font:700 34px Caveat;display:block;line-height:1}}
.foot img.qr{{width:84px;height:84px;margin-left:auto;background:#fff;padding:4px;border-radius:8px}}
.chip{{display:inline-block;color:#fff;font:400 40px Anton;letter-spacing:1px;padding:10px 22px;margin:10px 12px 0 0;border-radius:6px}}
.doodle{{position:absolute}}
"""
FOOT = f"""<div class="foot"><img class="av" src="{AV}"><div class="t"><span>Casimir Pasa"buy"</span>IG/TikTok @csmrzrzr · X @casimirpasabuy</div><img class="qr" src="{QR}"></div>"""
def page(body, bg=True): return f"<html><head><style>{CSS}</style></head><body style='background:{'' if bg else 'transparent'}'>{body}</body></html>"
STAR = lambda x, y, s, r=0, c='#fff3dc': f'<svg class="doodle" style="left:{x}px;top:{y}px;transform:rotate({r}deg)" width="{s}" height="{s}" viewBox="0 0 40 40"><path d="M20 2 L24 16 L38 20 L24 24 L20 38 L16 24 L2 20 L16 16 Z" fill="{c}"/></svg>'
ARROW = lambda x, y, w, r=0, flip=1: f'<svg class="doodle" style="left:{x}px;top:{y}px;transform:rotate({r}deg) scaleX({flip})" width="{w}" height="{w*0.7:.0f}" viewBox="0 0 100 70"><path d="M5 10 C 40 0, 75 15, 82 52" stroke="#1d1a18" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M68 44 L83 58 L92 38" stroke="#1d1a18" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
NOTE = lambda x, y, txt, r=-4, size=60: f'<div class="doodle" style="left:{x}px;top:{y}px;transform:rotate({r}deg);font:700 {size}px/1 Caveat;color:#1d1a18;white-space:nowrap">{txt}</div>'
TAPES = '<div class="tape" style="left:130px;top:458px;transform:rotate(-14deg)"></div><div class="tape" style="left:760px;top:458px;transform:rotate(12deg)"></div>'

STEPS = {
 'k1': ('step 1 of 6', 'PICK YOUR ITEMS', 'Tap <b>+</b> on what you want', STAR(930, 300, 70, 10) + STAR(40, 1500, 50, -10) + NOTE(800, 380, 'easy!', -8)),
 'k2': ('step 2 of 6', 'FILL IN DETAILS', 'Name, address &amp; <b>GCash name</b>', STAR(950, 1380, 60) + ARROW(20, 1420, 150, 0, 1) + NOTE(10, 1360, 'just once!', -6, 52)),
 'k3': ('step 3 of 6', 'TICK BOTH BOXES', 'then tap <b>Review &amp; send</b>', STAR(40, 1450, 60, 15) + ARROW(930, 1300, 140, 90, -1)),
 'k4': ('step 4 of 6', 'PLACE MY ORDER!', 'Tap it and it goes <b>straight to us</b> 🎉', STAR(930, 610, 80) + STAR(60, 640, 50, 20) + NOTE(780, 390, 'that\'s it!', -6)),
 'k5': ('step 5 of 6', 'SEND YOUR CODE', 'One tap copies it · <b>paste &amp; send</b> 📩', ARROW(20, 1320, 150, 0, 1) + NOTE(10, 1250, 'DM us', -6)),
 'k5b': ('step 5 of 6', 'SEND YOUR CODE', 'We confirm, then you <b>pay via GCash</b> 💸', STAR(940, 1450, 60) + NOTE(780, 392, 'no stress', -6, 52)),
 'k6': ('step 6 of 6', 'TRACK IT ANYTIME', '📦 <b>My order</b> tab · type your code', STAR(930, 300, 70) + ARROW(940, 900, 130, 100, -1)),
}
os.makedirs(OUT, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    def shot(html, out, transparent=False):
        pg.set_content(html); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300); pg.screenshot(path=out, omit_background=transparent)
    shot(page('<div class="bg"></div><div class="phone"></div>' + FOOT), OUT + '/bg.png')
    for k, (s, t, sub, d) in STEPS.items():
        shot(page(f'<div class="step">{s} ↓</div><div class="lab">{t}</div><div class="tag">{sub}</div>', False), f'{OUT}/title_{k}.png', True)
        shot(page(TAPES + d, False), f'{OUT}/front_{k}.png', True)
    intro = ('<div class="bg"></div>'
             '<div class="lab" style="top:150px;font-size:150px">CASIMIR</div>'
             '<div class="doodle" style="left:600px;top:170px;font:700 120px/1 Caveat;color:#1d1a18;transform:rotate(-6deg)">pasa"buy"</div>'
             '<div class="doodle" style="left:70px;top:400px;background:#fff3dc;padding:12px 26px;font:900 40px Nunito;transform:rotate(1.5deg)">WEBSITE UPDATE ✨</div>'
             '<div class="doodle" style="left:70px;top:560px;font:400 210px/0.95 Anton;color:#fff3dc;text-shadow:8px 8px 0 rgba(0,0,0,.18)">NEW WAY<br>TO ORDER</div>'
             '<div class="doodle" style="left:70px;top:1020px;width:950px">'
             '<span class="chip" style="background:#2f8a4e">✅ NO MORE COPY-PASTE</span><span class="chip" style="background:#1d1a18">⚡ SAVES TO US RIGHT AWAY</span>'
             '<span class="chip" style="background:#3c6fd6">💬 JUST DM YOUR CODE</span><span class="chip" style="background:#8b4fd6">📦 TRACK IT ANYTIME</span></div>'
             + NOTE(640, 1420, 'swipe up!', -6, 80) + ARROW(760, 1500, 170, 80, 1) + STAR(930, 70, 80) + STAR(80, 1500, 60, 20) + FOOT)
    shot(page(intro), OUT + '/intro.png')
    outro = ('<div class="bg"></div>'
             '<div class="lab" style="top:130px;font-size:150px">ORDER NOW</div>'
             '<div class="doodle" style="left:120px;top:330px;font:700 90px/1 Caveat;color:#1d1a18;transform:rotate(-4deg)">link in bio!</div>'
             f'<div class="doodle" style="left:190px;top:520px;width:700px;background:#fff8ec;padding:40px 40px 30px;transform:rotate(-2deg);box-shadow:0 26px 50px rgba(90,40,0,.35);text-align:center">'
             f'<img src="{QR}" style="width:620px;height:620px"><div style="font:400 64px Anton;margin-top:20px">SCAN TO ORDER</div>'
             '<div style="font:900 32px Nunito;color:#7a5a3a">cathlauron.github.io/casimir-pasabuy</div></div>'
             '<div class="tape" style="left:200px;top:490px;transform:rotate(-14deg)"></div><div class="tape" style="left:700px;top:490px;transform:rotate(12deg)"></div>'
             + STAR(930, 360, 80) + STAR(60, 1500, 60, 15) + NOTE(560, 1560, 'see you there ♡', -5, 70) + FOOT)
    shot(page(outro), OUT + '/outro.png')
    b.close()
print('layers2 ok')
