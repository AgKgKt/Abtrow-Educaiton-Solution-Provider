"""Office address, map and directions, shared by every page (footer) and the home pages (#visit).

Landmarks, distances and bus routes come from OpenStreetMap around the office pin
(16.78336, 96.19902), checked December 2026. Distances are straight-line and rounded.
YBS changes routes from time to time: re-check before relying on them.
"""
LAT, LON = '16.78336', '96.19902'
ADDRESS = ('No. 207(A), Ground Floor, Aung Mingalar Street, 4/North Ward, Thaketa Township, Yangon 11231',
           'အမှတ် ၂၀၇(က)၊ မြေညီထပ်၊ အောင်မင်္ဂလာလမ်း၊ (၄/မြောက်) ရပ်ကွက်၊ သာကေတမြို့နယ်၊ ရန်ကုန်မြို့ ၁၁၂၃၁')
DIRECTIONS = f'https://www.google.com/maps/dir/?api=1&amp;destination={LAT}%2C{LON}'
PLACE = f'https://www.google.com/maps/search/?api=1&amp;query={LAT}%2C{LON}'
MAP = ('https://www.openstreetmap.org/export/embed.html?bbox=96.1935%2C16.7795%2C96.2045%2C16.7875'
       f'&amp;layer=mapnik&amp;marker={LAT}%2C{LON}')

LANDMARKS = [
    ('<strong>Khin Ma Ma Gyar bus stop</strong> (ခင်မမကြား) · about 80 m north-west, a 1-minute walk',
     '<strong>ခင်မမကြား ဘတ်စ်မှတ်တိုင်</strong> · အနောက်မြောက်ဘက် မီတာ ၈၀ ခန့်၊ လမ်းလျှောက် ၁ မိနစ်'),
    ('<strong>No. 3 Market</strong> (၃ ဈေး) · about 270 m south-west, the best-known landmark nearby',
     '<strong>၃ ဈေး</strong> · အနောက်တောင်ဘက် မီတာ ၂၇၀ ခန့်၊ အနီးနားမှာ လူသိအများဆုံးနေရာ'),
    ('<strong>Fuel station</strong> and Gas Station bus stop (ဆီဆိုင်) · about 330 m north',
     '<strong>ဓာတ်ဆီဆိုင်</strong> နဲ့ ဆီဆိုင် ဘတ်စ်မှတ်တိုင် · မြောက်ဘက် မီတာ ၃၃၀ ခန့်'),
    ('<strong>B.E.H.S (3) Thaketa</strong> · about 370 m west',
     '<strong>အ.ထ.က (၃) သာကေတ</strong> · အနောက်ဘက် မီတာ ၃၇၀ ခန့်'),
    ('<strong>Thaketa Police Station</strong> · about 580 m north-east',
     '<strong>သာကေတ ရဲစခန်း</strong> · အရှေ့မြောက်ဘက် မီတာ ၅၈၀ ခန့်'),
]
BUSES = [
    (('34', '70', '80'),
     ('Get off at <strong>Khin Ma Ma Gyar</strong> (ခင်မမကြား) or <strong>No. 3 Market</strong> (၃ ဈေး) stop.',
      '<strong>ခင်မမကြား</strong> (သို့) <strong>၃ ဈေး</strong> မှတ်တိုင်မှာ ဆင်းပါ။'),
     [('YBS 80 · Upper Pansodan (downtown) ↔ Thaketa', 'YBS 80 · အထက်ပန်းဆိုးတန်း ↔ သာကေတ'),
      ('YBS 70 · Maha Bandoola Bridge ↔ Thanlyin Technological University', 'YBS 70 · မဟာဗန္ဓုလတံတား ↔ သန်လျင်နည်းပညာတက္ကသိုလ်'),
      ('YBS 34 · Thein Phyu ↔ Khayan Thone Khwa', 'YBS 34 · သိမ်ဖြူ ↔ ခရမ်းသုံးခွ')]),
    (('5', '8'),
     ('Get off at <strong>Gas Station</strong> (ဆီဆိုင်) stop, then walk about 5 minutes south.',
      '<strong>ဆီဆိုင်</strong> မှတ်တိုင်မှာ ဆင်းပြီး တောင်ဘက်ကို ၅ မိနစ်ခန့် လမ်းလျှောက်ပါ။'),
     [('YBS 8 · Latha ↔ South Dagon', 'YBS 8 · လသာ ↔ တောင်ဒဂုံ'),
      ('YBS 5 · Yoma Yeiktha ↔ Bogyoke Aung San Road', 'YBS 5 · ရိုးမရိပ်သာ ↔ ဗိုလ်ချုပ်အောင်ဆန်းလမ်း')]),
]


def footer_address(m):
    """The address line in every page footer. m=0 English, m=1 Myanmar."""
    link = ('/#visit', 'Map &amp; bus directions →') if m == 0 else ('/my/#visit', 'မြေပုံနဲ့ ဘတ်စ်ကား လမ်းညွှန် →')
    return f'<p>{ADDRESS[m]}<br><a href="{link[0]}">{link[1]}</a></p>'


def visit_section(m):
    """The "Visit our office" section on the home page. m=0 English, m=1 Myanmar."""
    def t(a, b):
        return b if m else a
    h = (f'<div class="light"><section id="visit"><h2>{t("Visit our office", "ရုံးကို လာရောက်ရန်")}</h2><div class="visit">'
         f'<div class="visit-map" data-tip="{t("Tap the map to move or zoom", "မြေပုံကို ရွှေ့/ချဲ့ရန် နှိပ်ပါ")}" onclick="this.classList.add(\'on\')"><iframe title="{t("Map of the Abtrow office in Thaketa, Yangon", "သာကေတရှိ Abtrow ရုံး မြေပုံ")}" '
         f'loading="lazy" referrerpolicy="no-referrer" src="{MAP}"></iframe></div><div class="visit-info">'
         f'<p class="visit-addr"><strong>Abtrow Education</strong><br>{ADDRESS[m]}</p><div class="actions">'
         f'<a class="btn" href="{DIRECTIONS}" target="_blank" rel="noopener">{t("Get directions ↗", "လမ်းကြောင်းပြရန် ↗")}</a>'
         f'<a href="{PLACE}" target="_blank" rel="noopener">{t("Open in Google Maps ↗", "Google Maps မှာ ဖွင့်ရန် ↗")}</a>'
         f'<a href="tel:+959891118887">{t("Lost? Call us", "လမ်းပျောက်ရင် ဖုန်းဆက်ပါ")}</a></div>'
         f'<h3>{t("Landmarks nearby", "အနီးနားက မှတ်သားစရာ နေရာများ")}</h3><ul class="visit-list">')
    h += ''.join(f'<li>{x[m]}</li>' for x in LANDMARKS)
    h += f'</ul><h3>{t("By YBS bus", "YBS ဘတ်စ်ကားဖြင့်")}</h3><ul class="visit-bus">'
    for nums, how, lines in BUSES:
        h += ('<li><div class="bus-nums">' + ''.join(f'<span class="bus">{n}</span>' for n in nums) + '</div><div>'
              f'{how[m]}<small>' + '<br>'.join(x[m] for x in lines) + '</small></div></li>')
    h += (f'</ul><p class="visit-tip">{t("By taxi or Grab, say:", "တက္ကစီ / Grab ဖြင့်လာရင်:")} '
          f'<strong>“သာကေတ၊ ၃ ဈေးအနီး၊ အောင်မင်္ဂလာလမ်း”</strong></p>'
          f'<p class="visit-note">{t("Bus routes are from OpenStreetMap and YBS changes routes from time to time. Check the YBS app or call us before you travel.", "ဘတ်စ်လိုင်း အချက်အလက်တွေကို OpenStreetMap မှ ယူထားပါတယ်။ YBS လိုင်းတွေ ပြောင်းလဲတတ်လို့ မထွက်ခင် YBS app မှာ စစ်ပါ (သို့) ဖုန်းဆက်မေးပါ။")}</p>'
          '</div></div></section></div>')
    return h


CSS = """
#visit{scroll-margin-top:100px}
.visit{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(20px,3vw,40px);align-items:start}
.visit-map{border-radius:16px;overflow:hidden;border:1px solid #cbdcea;background:#e6edf5;aspect-ratio:4/3;position:sticky;top:20px}
.visit-map{cursor:pointer}
.visit-map iframe{position:absolute;inset:0;width:100%;height:100%;border:0;pointer-events:none}
.visit-map.on{cursor:auto}.visit-map.on iframe{pointer-events:auto}
.visit-map:not(.on):after{content:attr(data-tip);position:absolute;left:12px;top:12px;padding:5px 11px;border-radius:20px;background:#021438dd;color:white;font-size:.85rem}
.visit-info h3{font:normal 1.45rem/1.4 Georgia,serif;letter-spacing:normal;margin:26px 0 10px}
.visit-addr{font-size:1.1rem;margin:0 0 16px}
.visit-list,.visit-bus{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.visit-list li{padding:10px 14px;background:white;border:1px solid #cbdcea;border-radius:10px}
.visit-bus li{display:flex;gap:14px;align-items:flex-start;padding:12px 14px;background:white;border:1px solid #cbdcea;border-radius:10px}
.bus-nums{display:flex;gap:6px;flex-wrap:wrap;max-width:118px;flex:none}
.bus{display:inline-grid;place-items:center;min-width:34px;height:34px;padding:0 6px;border-radius:8px;background:#021438;color:#ffda83;font-weight:bold}
.visit-bus small{display:block;color:#3c5478;font-size:.9rem;margin-top:4px;line-height:1.7}
.visit-tip{margin:16px 0 0}
.visit-note{font-size:.88rem;color:#4a5f80;margin:10px 0 0}
@media(max-width:800px){.visit{grid-template-columns:1fr}.visit-map{position:relative;top:auto}}
"""
