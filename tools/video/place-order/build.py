import json, os, glob, base64
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

D = os.path.dirname(os.path.abspath(__file__))
FM = D + '/node_modules/@fontsource'
def b64(p): return 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def ff(name, w, fam):
    return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f'{FM}/{name}/files/{name}-latin-{w}-normal.woff2','rb').read()).decode()})}}"
FONTS = ''.join([ff('lilita-one', 400, 'Lilita One'), ff('nunito', 700, 'Nunito'), ff('nunito', 800, 'Nunito'), ff('nunito', 900, 'Nunito'),
                 ff('space-mono', 400, 'Space Mono'), ff('space-mono', 700, 'Space Mono')])
ST = {k: b64(f'{D}/st/{k}_st.png') for k in ['mm_bows', 'mm_face', 'mm_sit', 'mm_stand', 'mm_wave', 'n17', 'n5', 'n2']}
AV, QR = b64(D + '/avatar.png'), b64(D + '/qr.png')
PINK, INK = '#e0457b', '#3a2f36'
SX, SY, SW, SH = 180, 500, 720, 1280   # phone screen rect

CSS = FONTS + f"""
*{{box-sizing:border-box;margin:0}} body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Nunito;color:{INK}}}
.bg{{position:absolute;inset:0;background:#fbe4eb;background-image:radial-gradient(#f3bfd0 3px,transparent 3.5px);background-size:44px 44px}}
.phone{{position:absolute;left:{SX-26}px;top:{SY-26}px;width:{SW+52}px;height:{SH+52}px;background:#2b2228;border-radius:70px;box-shadow:0 30px 60px rgba(90,30,50,.28)}}
.phone:after{{content:'';position:absolute;left:{26}px;top:{26}px;width:{SW}px;height:{SH}px;background:#fff;border-radius:44px}}
.foot{{position:absolute;left:40px;right:40px;bottom:22px;height:92px;background:#fff;border-radius:26px;display:flex;align-items:center;gap:16px;padding:0 18px;box-shadow:0 6px 18px rgba(150,60,90,.12)}}
.foot img.av{{width:62px;height:62px;border-radius:50%}} .foot .n{{font:400 32px 'Lilita One';color:{PINK};line-height:1}} .foot .s{{font:800 19px Nunito;color:#7a5f6c}}
.foot img.qr{{width:72px;height:72px;margin-left:auto}}
.chip{{position:absolute;left:50%;transform:translateX(-50%);top:56px;background:#dff3e6;color:#2f7a52;font:900 26px Nunito;letter-spacing:3px;padding:10px 26px;border-radius:999px;white-space:nowrap}}
.ban{{position:absolute;left:50%;top:122px;transform:translateX(-50%) rotate(-3deg);background:{PINK};color:#fff;font:400 92px/1 'Lilita One';padding:22px 40px 18px;border-radius:30px;white-space:nowrap;box-shadow:0 10px 0 #b8305f}}
.ban .num{{display:inline-grid;place-items:center;width:96px;height:96px;border-radius:50%;background:#fff;color:{PINK};font-size:66px;margin-right:22px;vertical-align:middle;transform:translateY(-6px)}}
.sub{{position:absolute;left:40px;right:40px;top:322px;text-align:center;font:900 42px/1.2 Nunito;color:#a82f5d}} .sub b{{color:{PINK}}}
.st{{position:absolute;filter:drop-shadow(0 10px 14px rgba(80,30,40,.25))}}
.rc{{position:absolute;left:150px;right:150px;background:#fffaf2;font-family:'Space Mono';color:{INK};padding:40px 44px;border-radius:10px;box-shadow:0 14px 30px rgba(90,30,50,.18);transform:rotate(1.5deg)}}
.rc h3{{text-align:center;font:700 34px 'Space Mono';letter-spacing:2px;margin-bottom:22px}} .rc p{{font-size:1em;margin:18px 0}} .rc{{font-size:31px}} .rc hr{{border:0;border-top:4px dashed #d9c7cc;margin:24px 0}}
.rc .ty{{display:flex;justify-content:space-between;font-size:26px;font-weight:700}}
"""
FOOT = f"""<div class="foot"><img class="av" src="{AV}"><div><div class="n">Casimir Pasa"buy"</div><div class="s">cathlauron.github.io/casimir-pasabuy · IG/TikTok @csmrzrzr</div></div><img class="qr" src="{QR}"></div>"""

def page(body, bg=True): return f"<html><head><style>{CSS}</style></head><body style='background:{'' if bg else 'transparent'}'>{body}</body></html>"
def sticker(k, x, y, w, rot=0): return f'<img class="st" src="{ST[k]}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)">'

STEPS = {
 'k1': ('1', 'PICK YOUR ITEMS', 'Tap <b>+</b> on what you want', sticker('mm_wave', 800, 1330, 300, 8)),
 'k2': ('2', 'FILL IN DETAILS', 'Name, address &amp; GCash name', sticker('mm_face', -20, 1400, 280, -10)),
 'k3': ('3', 'TICK BOTH BOXES', 'then tap <b>Review &amp; send</b>', sticker('mm_stand', 820, 1380, 270, 6)),
 'k4': ('4', 'PLACE MY ORDER', 'Tap it and it goes straight to us! 🎉', sticker('mm_bows', -40, 1360, 320, -8)),
 'k5': ('5', 'SEND YOUR CODE', 'One tap copies it · paste &amp; send 📩', sticker('n17', 830, 1420, 240, 6)),
 'k5b': ('5', 'SEND YOUR CODE', 'We confirm, then you pay via GCash 💸', sticker('mm_sit', -40, 1420, 330, -4)),
 'k6': ('6', 'TRACK IT ANYTIME', '📦 My order tab · type your code', sticker('n5', 830, 1420, 240, 8)),
}
os.makedirs(D + '/layers', exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    def shot(html, out, transparent=False):
        pg.set_content(html); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        pg.screenshot(path=out, omit_background=transparent)
    shot(page('<div class="bg"></div><div class="phone"></div><div class="chip">HOW TO ORDER</div>' + FOOT), D + '/layers/bg.png')
    for k, (n, t, s, st) in STEPS.items():
        shot(page(f'<div class="ban"><span class="num">{n}</span>{t}</div><div class="sub">{s}</div>', False), f'{D}/layers/title_{k}.png', True)
        shot(page(st, False), f'{D}/layers/front_{k}.png', True)
    intro = ('<div class="bg"></div><div class="chip">WEBSITE UPDATE</div>'
             '<div class="ban" style="font-size:150px;top:140px">NEW!</div>'
             '<div class="sub" style="top:380px;font-size:52px">Ordering just got <b>easier</b> 💌</div>'
             '<div class="rc" style="top:540px;font-size:38px;padding:50px 54px"><h3>★ WHAT\'S NEW ★</h3><hr>'
             '<p>✅ No more copy-paste</p><p>✅ Tap <b>Place my order</b></p><p>✅ It saves to us right away</p><p>✅ Just DM us your code</p><p>✅ Track it anytime</p>'
             '<hr><div class="ty"><span>THANK YOU FOR ORDERING</span><span>♡</span></div></div>'
             + sticker('mm_bows', -30, 1270, 380, -8) + sticker('mm_wave', 760, 1380, 300, 8) + FOOT)
    shot(page(intro), D + '/layers/intro.png')
    outro = ('<div class="bg"></div><div class="chip">TRY IT NOW</div>'
             '<div class="ban" style="font-size:130px;top:140px">ORDER NOW!</div>'
             '<div class="sub" style="top:370px;font-size:48px">Link in bio · <b>@csmrzrzr</b></div>'
             f'<div class="rc" style="top:520px;text-align:center;left:220px;right:220px"><h3>SCAN TO ORDER</h3><img src="{QR}" style="width:440px;height:440px"><p style="font-size:26px;font-weight:700">cathlauron.github.io/<br>casimir-pasabuy</p></div>'
             + sticker('mm_stand', 20, 1290, 330, -6) + sticker('n2', 760, 1330, 270, 8) + FOOT)
    shot(page(outro), D + '/layers/outro.png')
    b.close()
print('layers ok')
