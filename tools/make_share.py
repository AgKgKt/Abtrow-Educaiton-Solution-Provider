"""Make the 1200x630 link-preview images (source/assets/share/<key>-<lang>.jpg). Needs Playwright + Chrome.

    python tools/make_share.py
"""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'source' / 'assets'
OUT = A / 'share'
OUT.mkdir(exist_ok=True)
CARDS = [
    ('home', 'student.webp', ('Study abroad from Myanmar', 'နိုင်ငံခြားမှာ ပညာသင်ချင်လား'),
     ('Compare 9 countries, plan your costs and talk to our Yangon team', 'နိုင်ငံ ၉ ခု နှိုင်းယှဉ်ပါ၊ စရိတ်တွက်ပါ၊ ရန်ကုန်ရုံးနဲ့ ဆွေးနွေးပါ')),
    ('stories', 'student.webp', ('Student preparation stories', 'နိုင်ငံခြားပညာသင်ဖို့ ပြင်ဆင်ပုံများ'),
     ('Step-by-step journeys and document checklists', 'အဆင့်လိုက် လမ်းညွှန်နဲ့ စာရွက်စာတမ်းစာရင်း')),
]
COUNTRIES = [('united-kingdom', 0, 'the United Kingdom', 'ယူကေ'), ('germany', 1, 'Germany', 'ဂျာမနီ'), ('hungary', 2, 'Hungary', 'ဟန်ဂေရီ'),
             ('thailand', 3, 'Thailand', 'ထိုင်း'), ('singapore', 4, 'Singapore', 'စင်ကာပူ'), ('vietnam', 5, 'Vietnam', 'ဗီယက်နမ်'),
             ('new-zealand', 6, 'New Zealand', 'နယူးဇီလန်'), ('malaysia', 7, 'Malaysia', 'မလေးရှား'), ('canada', 8, 'Canada', 'ကနေဒါ')]
for key, i, en, my in COUNTRIES:
    CARDS.append((key, f'{i}.webp', (f'Study in {en}', f'{my}မှာ ပညာသင်ကြမယ်'),
                  ('Universities, costs, visa steps and free advice', 'တက္ကသိုလ်၊ စရိတ်၊ ဗီဇာအဆင့်နဲ့ အခမဲ့အကြံဉာဏ်')))


def data_url(p):
    mime = 'image/jpeg' if p.suffix == '.jpg' else 'image/webp'
    return f'data:{mime};base64,' + base64.b64encode(p.read_bytes()).decode()


logo = data_url(A / 'logo.jpg')
with sync_playwright() as pw:
    br = pw.chromium.launch(channel='chrome')
    pg = br.new_page(viewport={'width': 1200, 'height': 630})
    for key, img, titles, subs in CARDS:
        bg = data_url(A / img)
        for m, lang in enumerate(['en', 'my']):
            font = "'Myanmar Text','Noto Sans Myanmar',sans-serif" if m else "Georgia,'Times New Roman',serif"
            pg.set_content(f'''<html><body style="margin:0;width:1200px;height:630px;overflow:hidden;font-family:Arial,sans-serif">
<div style="position:absolute;inset:0;background:url({bg}) right center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,#021438 0%,#021438f0 42%,#02143840 75%,#02143810)"></div>
<div style="position:absolute;left:70px;top:64px;display:flex;align-items:center;gap:18px">
 <img src="{logo}" style="width:86px;height:86px;border-radius:50%;background:#fff;object-fit:contain">
 <span style="color:#ffd77a;font-size:26px;letter-spacing:.14em;font-weight:700">ABTROW EDUCATION</span></div>
<div style="position:absolute;left:70px;top:{220 if not m else 205}px;width:640px;color:#fff;font-family:{font};font-size:{66 if not m else 54}px;line-height:{1.12 if not m else 1.6}">{titles[m]}</div>
<div style="position:absolute;left:70px;bottom:118px;width:620px;color:#d9e2f0;font-size:{28 if not m else 25}px;line-height:1.5;font-family:{"Arial" if not m else font}">{subs[m]}</div>
<div style="position:absolute;left:70px;bottom:52px;background:#f2b928;color:#021438;font-weight:700;font-size:24px;padding:10px 22px;border-radius:30px">abtrow.pages.dev · +95 9 891 118 887</div>
</body></html>''')
            pg.wait_for_timeout(150)
            tmp = OUT / f'{key}-{lang}.png'
            pg.screenshot(path=str(tmp))
            Image.open(tmp).convert('RGB').save(OUT / f'{key}-{lang}.jpg', 'JPEG', quality=84, optimize=True)
            tmp.unlink()
    br.close()
print(len(list(OUT.glob('*.jpg'))), 'share images')
