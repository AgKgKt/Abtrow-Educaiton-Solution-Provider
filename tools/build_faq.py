"""Build docs/ai/faq.json for Abtrow AI from the counselling workbook.

Usage (from the project folder, the one with docs/):
    python tools/build_faq.py "C:/path/to/ABTROW-Counselling.xlsx"

Only customer-facing text is exported: the student question, the English and
Myanmar replies and their links. Staff-only notes ("Staff check" column, fee and
deposit notes, internal counts, research) never leave the workbook.
Needs: pip install openpyxl
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent / "docs"
OLD_SITE = re.compile(r"https?://abtrow-education\.ab4trow\.chatgpt\.site")
URL = re.compile(r"https?://\S+")

# Topic labels shown to students (Myanmar), keyed by the workbook's English topic.
TOPIC_MY = {
    "Course & destination": "သင်တန်းနဲ့ နိုင်ငံရွေးချယ်ခြင်း",
    "Entry & transfer": "ဝင်ခွင့်နဲ့ ကျောင်းပြောင်းခြင်း",
    "Costs & budgeting": "စရိတ်နဲ့ ဘတ်ဂျက်",
    "Language tests": "အင်္ဂလိပ်စာစာမေးပွဲ",
    "Scholarships": "ပညာသင်ဆု",
    "Agency & process": "Abtrow ဝန်ဆောင်မှုနဲ့ လုပ်ငန်းစဉ်",
    "Visas & funding": "ဗီဇာနဲ့ ငွေကြေးအထောက်အထား",
    "Work & internships": "အလုပ်နဲ့ အလုပ်သင်",
}
# Myanmar wording of the student questions, used for the suggestion buttons on Myanmar pages.
# The workbook has the questions in English only; staff can correct these here.
Q_MY = {
    "Which country is best for me?": "ကျွန်တော့်/ကျွန်မအတွက် ဘယ်နိုင်ငံက အကောင်းဆုံးလဲ။",
    "I have already chosen a university. Can you apply?": "ကျောင်းရွေးပြီးသားပါ။ လျှောက်ပေးနိုင်မလား။",
    "Can I change subjects for my master’s?": "မဟာဘွဲ့မှာ ဘာသာရပ်ပြောင်းလို့ရမလား။",
    "Can I start a bachelor’s with Myanmar matriculation, GED or IGCSE?": "ဆယ်တန်း၊ GED ဒါမှမဟုတ် IGCSE နဲ့ ဘွဲ့ကြိုတက်လို့ရမလား။",
    "Does my HND mean I need only one more year?": "HND ရှိရင် တစ်နှစ်ပဲ ထပ်တက်ရမလား။",
    "Can I transfer from my current university?": "လက်ရှိကျောင်းကနေ ပြောင်းလို့ရမလား။",
    "Is my study gap too long?": "ကျောင်းနားထားတာ ကြာနေရင် ရပါသေးလား။",
    "How much will a year cost in Myanmar kyat?": "တစ်နှစ်ကို မြန်မာငွေ ဘယ်လောက်ကုန်မလဲ။",
    "Must I pay the whole tuition fee now?": "ကျောင်းလခ အကုန်လုံး အခုပေးရမလား။",
    "Do I need IELTS? Can I use PTE or Duolingo?": "IELTS လိုလား။ PTE ဒါမှမဟုတ် Duolingo သုံးလို့ရလား။",
    "What if my English score is too low?": "အင်္ဂလိပ်စာ အမှတ်မလောက်ရင် ဘာလုပ်ရမလဲ။",
    "Can I get a scholarship?": "ပညာသင်ဆု ရနိုင်မလား။",
    "Is there a fee for asking? What is the deposit?": "မေးမြန်းရင် ပိုက်ဆံပေးရလား။ စရံငွေ ဘယ်လောက်လဲ။",
    "What documents do you need now?": "အခု ဘာစာရွက်စာတမ်းတွေ လိုမလဲ။",
    "Is there still time for this intake?": "ဒီအကြိမ်ကျောင်းဝင်ဖို့ အချိန်မီပါသေးလား။",
    "Which country has the easiest visa?": "ဘယ်နိုင်ငံက ဗီဇာရလွယ်လဲ။",
    "How much bank balance must I show?": "ဘဏ်မှာ ငွေဘယ်လောက် ပြရမလဲ။",
    "Can part-time work cover my living expenses?": "အချိန်ပိုင်းအလုပ်နဲ့ နေစားစရိတ် လောက်မလား။",
    "Which destination costs least?": "ဘယ်နိုင်ငံက စရိတ်အသက်သာဆုံးလဲ။",
    "Which university is strongest in my subject?": "ကျွန်တော့်/ကျွန်မဘာသာရပ်အတွက် ဘယ်တက္ကသိုလ်က အကောင်းဆုံးလဲ။",
    "Public or private university?": "အစိုးရတက္ကသိုလ်လား၊ ပုဂ္ဂလိကလား။",
    "Can I apply if I left university early?": "တက္ကသိုလ်ကို တစ်ဝက်တစ်ပျက်နဲ့ ထွက်ခဲ့ရင် လျှောက်လို့ရမလား။",
    "Will a medium of instruction letter replace IELTS?": "အင်္ဂလိပ်လို သင်ကြားခဲ့ကြောင်း ထောက်ခံစာက IELTS အစားရမလား။",
    "Will my deposit be refunded if my visa is refused?": "ဗီဇာငြင်းခံရရင် စရံငွေ ပြန်ရမလား။",
    "Can I apply from a third country?": "တတိယနိုင်ငံကနေ လျှောက်လို့ရမလား။",
    "Can I reapply after a refusal?": "ဗီဇာငြင်းခံရပြီးရင် ပြန်လျှောက်လို့ရမလား။",
    "Can I stay and work after graduation?": "ဘွဲ့ရပြီး ဆက်နေပြီး အလုပ်လုပ်လို့ရမလား။",
    "Will my degree be recognised abroad?": "ကျွန်တော့်/ကျွန်မဘွဲ့ကို နိုင်ငံခြားမှာ အသိအမှတ်ပြုမလား။",
    "Why use Abtrow instead of applying directly?": "ကိုယ်တိုင်မလျှောက်ဘဲ Abtrow ကို ဘာလို့သုံးသင့်လဲ။",
    "Can I start with GED alone?": "GED တစ်ခုတည်းနဲ့ စတက်လို့ရမလား။",
    "Does IGCSE alone qualify me for a degree?": "IGCSE တစ်ခုတည်းနဲ့ ဘွဲ့တက်လို့ရမလား။",
    "Can I study with MMK 30 million?": "သိန်း ၃၀၀ နဲ့ ပညာသင်လို့ရမလား။",
}
COUNTRY_MY = {
    "UK": "ယူကေ", "Germany": "ဂျာမနီ", "Hungary": "ဟန်ဂေရီ", "Vietnam": "ဗီယက်နမ်",
    "Singapore": "စင်ကာပူ", "Thailand": "ထိုင်း", "New Zealand": "နယူးဇီလန်",
}


def rows(ws):
    """Data rows under the header row (the first row whose 2nd cell is a known header)."""
    out, header = [], None
    for r in ws.iter_rows(values_only=True):
        cells = ["" if c is None else str(c).strip() for c in r]
        if not any(cells):
            continue
        if header is None:
            if cells[1:2] and cells[1] in ("Topic", "Destination", "Main topic"):
                header = cells
            continue
        out.append(dict(zip(header, cells)))
    return out


def local(url, lang):
    """Old ChatGPT-site links -> the same page on this site (Myanmar pages live under /my/)."""
    if not OLD_SITE.match(url):
        return url
    path = OLD_SITE.sub("", url) or "/"
    if not path.startswith("/"):
        path = "/" + path
    if path.startswith("/#"):
        path = "/" + path[1:]
    return ("/my" + path) if lang == "my" else path


def fix_links(text, lang):
    return URL.sub(lambda m: local(m.group(0), lang), text).strip()


def main(xlsx):
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    # Only the topic counts; the notes under the table are staff-only.
    shares = {r["Main topic"]: round(float(r.get("Share") or 0), 3)
              for r in rows(wb["Enquiries"]) if r.get("Main topic") in TOPIC_MY}

    faq = []
    for i, r in enumerate(rows(wb["Replies"]), 1):
        q = r.get("Student question")
        if not q:
            continue
        link = r.get("Open link", "")
        faq.append({
            "id": f"r{i}",
            "kind": "reply",
            "topic": r.get("Topic", ""),
            "topic_my": TOPIC_MY.get(r.get("Topic", ""), ""),
            "q": q,
            "q_my": Q_MY.get(q, ""),
            "a_en": fix_links(r.get("English reply and link", ""), "en"),
            "a_my": fix_links(r.get("Myanmar reply and link", ""), "my"),
            "url_en": local(link, "en"),
            "url_my": local(link, "my"),
        })

    visas = {r["Destination"]: r for r in rows(wb["Visas"])}
    admissions = {r["Destination"]: r for r in rows(wb["Admissions"])}
    for i, r in enumerate(rows(wb["Country replies"]), 1):
        dest, inst = r.get("Destination", ""), r.get("Institution", "")
        if not dest:
            continue
        v, a = visas.get(dest, {}), admissions.get(dest, {})
        extra = []
        if a.get("Route"):
            extra.append(f"Example route: {a['Route']} at {inst}.")
        if v.get("Route"):
            extra.append(f"Student visa: {v['Route']}. Documents to prepare: {v.get('Documents to prepare', '')}")
        faq.append({
            "id": f"c{i}",
            "kind": "country",
            "topic": "Country guide",
            "topic_my": "နိုင်ငံအလိုက်လမ်းညွှန်",
            "country": dest,
            "country_my": COUNTRY_MY.get(dest, dest),
            "q": f"How do I apply to study in {dest}? What documents and visa do I need?",
            "q_my": f"{COUNTRY_MY.get(dest, dest)}မှာ ပညာသင်ဖို့ ဘယ်လိုလျှောက်ရမလဲ။ ဘာစာရွက်စာတမ်းနဲ့ ဗီဇာ လိုမလဲ။",
            "a_en": fix_links(r.get("English message", "") + ("\n\n" + " ".join(extra) if extra else ""), "en"),
            "a_my": fix_links(r.get("Myanmar message", ""), "my"),
            "url_en": r.get("Admissions", ""),
            "url_my": r.get("Admissions", ""),
            "visa_url": r.get("Visa guidance", ""),
        })

    out = {"built": date.today().isoformat(), "topics": shares, "faq": faq}
    target = DOCS / "ai" / "faq.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"faq: {len(faq)} entries ({sum(f['kind'] == 'reply' for f in faq)} replies, "
          f"{sum(f['kind'] == 'country' for f in faq)} country guides) -> {target}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
