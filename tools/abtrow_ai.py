"""Abtrow AI: build the chatbot knowledge file and add the "Talk to us" widget to every page.

Run from the project folder (the one with docs/ and source/), AFTER generate.py:

    python3 tools/abtrow_ai.py

What it does
  1. Reads every page in docs/ (English and Myanmar) and splits the visible text into
     small sections, removing duplicates.
  2. Reads the cost planner figures from docs/costs.js.
  3. Writes docs/ai/knowledge.json, which functions/api/chat.js searches for each question.
  4. Copies talk.js / talk.css into docs/ and links them from every page (safe to run twice).

Python 3.10+, no extra packages.
"""
from __future__ import annotations

import ast
import hashlib
import json
import re
import shutil
import sys
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path.cwd()
DOCS = ROOT / "docs"
HERE = Path(__file__).resolve().parent
MAX_CHUNK = 1400          # characters per knowledge section
SKIP_TAGS = {"script", "style", "header", "nav", "select", "button", "svg", "noscript"}
BLOCK_TAGS = {"p", "li", "tr", "div", "section", "article", "aside", "footer", "table",
              "ul", "ol", "dl", "dt", "dd", "br", "label", "summary", "details", "template"}
HEADINGS = {"h1", "h2", "h3", "h4"}


# ---------------------------------------------------------------- page text
class PageText(HTMLParser):
    """Collects visible text as (heading, paragraph) blocks."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.in_heading = None
        self.heading_buf: list[str] = []
        self.buf: list[str] = []
        self.blocks: list[tuple[str, str]] = []   # ("h"|"p", text)
        self.title = ""
        self.in_title = False

    def flush(self):
        text = re.sub(r"\s+", " ", "".join(self.buf)).strip()
        if text:
            self.blocks.append(("p", text))
        self.buf = []

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.in_title = True
        if tag in SKIP_TAGS:
            self.skip += 1
            return
        if self.skip:
            return
        if tag in HEADINGS:
            self.flush()
            self.in_heading = tag
            self.heading_buf = []
        elif tag in BLOCK_TAGS:
            self.flush()
        elif tag in ("td", "th"):
            self.buf.append(" | ")

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag in SKIP_TAGS:
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag in HEADINGS and self.in_heading:
            text = re.sub(r"\s+", " ", "".join(self.heading_buf)).strip()
            if text:
                self.blocks.append(("h", text))
            self.in_heading = None
        elif tag in BLOCK_TAGS:
            self.flush()

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.skip:
            return
        (self.heading_buf if self.in_heading else self.buf).append(data)


BOILERPLATE = re.compile(
    r"^(Enquire|Find a course|Talk to a counsellor|Destinations|Our services|Cost planner|"
    r"Confirm tuition|Ask for latest rate|Compare universities|မြန်မာ|English)$", re.I)


def page_url(path: Path) -> str:
    rel = path.parent.relative_to(DOCS).as_posix()
    return "/" if rel == "." else f"/{rel}/"


def chunk_page(path: Path) -> list[dict]:
    p = PageText()
    p.feed(path.read_text(encoding="utf-8"))
    p.flush()
    title = re.sub(r"\s*\|\s*Abtrow.*$", "", p.title.strip())
    url = page_url(path)
    lang = "my" if url.startswith("/my/") or url == "/my/" else "en"
    chunks, heading, parts = [], title, []

    def emit():
        body = " ".join(parts).strip()
        if len(body) >= 40:
            # long sections are split on sentence boundaries
            while body:
                piece = body[:MAX_CHUNK]
                if len(body) > MAX_CHUNK:
                    cut = max(piece.rfind(". "), piece.rfind("။"), piece.rfind(" · "))
                    piece = body[: cut + 1] if cut > MAX_CHUNK // 2 else piece
                chunks.append({"title": title, "section": heading, "url": url,
                               "lang": lang, "text": piece.strip()})
                body = body[len(piece):].strip()

    for kind, text in p.blocks:
        if kind == "h":
            emit()
            heading, parts = text, []
        elif not BOILERPLATE.match(text):
            parts.append(text)
    emit()
    return merge_small(chunks)


def merge_small(chunks: list[dict], target: int = 900) -> list[dict]:
    """Join neighbouring short sections (e.g. single course cards) so each keeps its context."""
    merged: list[dict] = []
    for c in chunks:
        prev = merged[-1] if merged else None
        if prev and len(prev["text"]) + len(c["text"]) < target:
            if c["section"] != prev["section"]:
                prev["text"] += f" — {c['section']}: {c['text']}"
                if " / " not in prev["section"] and len(prev["section"]) < 80:
                    prev["section"] = f"{prev['section']} / {c['section']}"
            else:
                prev["text"] += " " + c["text"]
        else:
            merged.append(dict(c))
    return merged


# ---------------------------------------------------------------- cost planner
STR = r"'((?:[^'\\]|\\.)*)'"


def cost_chunks() -> list[dict]:
    path = DOCS / "costs.js"
    if not path.exists():
        print("note: docs/costs.js not found, skipping cost planner figures")
        return []
    s = path.read_text(encoding="utf-8")
    try:
        start = s.index("const plans=") + len("const plans=")
        end = s.index("\nconst by=", start)
        links = json.loads(re.search(r"const links=(\{.*?\})\n", s).group(1))
        rates: dict[str, float] = {}
        for part in re.search(r"const (rate[^\n]*)", s).group(1).split(","):
            k, v = part.split("=", 1)
            rates[k.strip()] = eval(v, {"__builtins__": {}}, rates)   # plain arithmetic from costs.js
        js = s[start:end].strip().rstrip(";")
        out = []
        for lang, pick in (("en", 1), ("my", 2)):
            body = re.sub(r"t\(" + STR + "," + STR + r"\)", lambda m: "'" + m.group(pick) + "'", js)
            body = re.sub(r"([{,])\s*([A-Za-z_]\w*)\s*:", r"\1'\2':", body)
            for k, v in rates.items():
                body = re.sub(rf"\b{k}\b", repr(v), body)
            body = body.replace("\\'", "’")
            plans = ast.literal_eval(body)
            for pl in plans:
                pid, name, cur, course, tuition, rng, extras, note, proof, refs = pl[:10]
                tc = pl[10] if len(pl) > 10 else cur
                lc = pl[11] if len(pl) > 11 else cur
                fees = "; ".join(f"{e[0]}: {e[2] if len(e) > 2 else cur} {e[1]:,}" for e in extras)
                srcs = "; ".join(f"{label} ({links.get(str(i), '')})" for i, label in refs)
                if lang == "en":
                    text = (f"First-year cost example for {name}: {course}. Tuition {tc} {tuition:,}. "
                            f"Living costs per month: low {lc} {rng[0]:,}, middle {lc} {rng[1]:,}, high {lc} {rng[2]:,}. "
                            f"Fees: {fees}. {note} {proof} Sources: {srcs}. "
                            "These are planning estimates; use the cost planner (Costs page) with your own offer.")
                    section = f"Cost planner · {name}"
                else:
                    text = (f"{name} ပထမနှစ်စရိတ် နမူနာ: {course}။ ကျောင်းလခ {tc} {tuition:,}။ "
                            f"လစဉ်နေထိုင်စရိတ်: {lc} {rng[0]:,} / {rng[1]:,} / {rng[2]:,}။ "
                            f"အခကြေးငွေ: {fees}။ {note} {proof}")
                    section = f"ကုန်ကျစရိတ် · {name}"
                out.append({"title": (f"First-year cost planner · {name}" if lang == "en"
                                      else f"ပထမနှစ် ကုန်ကျစရိတ် · {name}"),
                            "section": section,
                            "url": f"/costs/?country={pid}" if lang == "en" else f"/my/costs/?country={pid}",
                            "lang": lang, "text": text})
        return out
    except Exception as err:  # the planner format changed: keep going without it
        print(f"warning: could not read cost planner figures ({err}); skipping them")
        return []


def institution_chunks() -> list[dict]:
    """University search data (docs/data/institutions.json): one section per country and subject, EN and MY."""
    path = DOCS / "data" / "institutions.json"
    if not path.exists():
        print("note: docs/data/institutions.json not found, skipping university data")
        return []
    d = json.loads(path.read_text(encoding="utf-8"))
    C = {c["key"]: c for c in d["countries"]}
    L = {x["key"]: x for x in d["levels"]}
    S = {x["key"]: x for x in d["subjects"]}
    out = []
    for ck, c in C.items():
        rows = [u for u in d["institutions"] if u["country"] == ck]
        if not rows:
            continue
        groups = [(sk, [u for u in rows if sk in u["subjects"]]) for sk in S] + [("", [u for u in rows if not u["subjects"]])]
        for sk, us in groups:
            if not us:
                continue
            for lang in ("en", "my"):
                lab = (lambda x: x["en"]) if lang == "en" else (lambda x: x["my"])
                subj = lab(S[sk]) if sk else ("Foundation and general programmes" if lang == "en" else "ဖောင်ဒေးရှင်းနှင့် အထွေထွေ")
                lines = [f"{u['name']} ({u['city']}): " + ", ".join(lab(L[l]) for l in u["levels"])
                         + (f"; programmes: {' · '.join(u['programmes'][:5])}" if u["programmes"] else "")
                         + (f" [profile: /{'my/' if lang == 'my' else ''}{u['profile']}]") for u in us]
                head = (f"Universities and colleges in {c['en']} for {subj} listed on the Abtrow website "
                        f"({len(us)} of {len(rows)} in {c['en']}). Levels and example programmes; confirm current intakes, fees and entry rules with the institution or an Abtrow counsellor:"
                        if lang == "en" else
                        f"Abtrow ဝက်ဘ်ဆိုက်ပါ {c['my']}ရှိ {subj} ဘာသာရပ်အတွက် တက္ကသိုလ်နဲ့ ကောလိပ်များ ({len(rows)} ခုအနက် {len(us)} ခု)။ ဝင်ခွင့်၊ ကြေးနဲ့ စည်းကမ်းကို ကျောင်း (သို့) Abtrow အတိုင်ပင်ခံနဲ့ အတည်ပြုပါ:")
                part, n = [], 1
                def emit(part, n):
                    url = ("/universities/" if lang == "en" else "/my/universities/") + f"?country={ck}" + (f"&subject={sk}" if sk else "")
                    out.append({"title": (f"University search · {c['en']} · {subj}" if lang == "en" else f"တက္ကသိုလ်ရှာဖွေရန် · {c['my']} · {subj}"),
                                "section": f"{c['en']} · {subj}" + (f" ({n})" if n > 1 else ""), "url": url, "lang": lang,
                                "text": head + " " + "; ".join(part)})
                for ln in lines:
                    if part and len(head) + len("; ".join(part + [ln])) > MAX_CHUNK:
                        emit(part, n); part, n = [], n + 1
                    part.append(ln)
                if part:
                    emit(part, n)
    return out


# ---------------------------------------------------------------- widget
def install_widget(pages: list[Path]) -> int:
    for name in ("talk.js", "talk.css"):
        shutil.copyfile(HERE / name, DOCS / name)
    changed = 0
    for path in pages:
        s = path.read_text(encoding="utf-8")
        if "talk.js" in s:
            continue
        depth = len(path.parent.relative_to(DOCS).parts)
        prefix = "../" * depth or "./"
        tag = (f'<link rel="stylesheet" href="{prefix}talk.css">'
               f'<script src="{prefix}talk.js" defer></script>')
        s = s.replace("</body>", tag + "</body>") if "</body>" in s else s + tag
        path.write_text(s, encoding="utf-8")
        changed += 1
    return changed


# ---------------------------------------------------------------- main
def main():
    if not (DOCS / "index.html").exists():
        sys.exit("Run this from the project folder that contains docs/index.html")
    pages = sorted(DOCS.rglob("index.html"))
    chunks, seen = [], set()
    private = ("portal", "staff")  # sign-in pages: no knowledge to learn from them
    for path in pages:
        if set(path.parent.relative_to(DOCS).parts) & set(private):
            continue
        for c in chunk_page(path):
            key = hashlib.sha1((c["section"] + "|" + c["text"]).encode()).hexdigest()
            if key in seen:
                continue
            seen.add(key)
            chunks.append(c)
    chunks += cost_chunks()
    chunks += institution_chunks()
    for i, c in enumerate(chunks):
        c["id"] = i
    (DOCS / "ai").mkdir(exist_ok=True)
    data = {"built": date.today().isoformat(), "chunks": chunks}
    out = DOCS / "ai" / "knowledge.json"
    out.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    added = install_widget([p for p in pages if "staff" not in p.parent.relative_to(DOCS).parts])
    en = sum(c["lang"] == "en" for c in chunks)
    print(f"knowledge: {len(chunks)} sections ({en} English, {len(chunks) - en} Myanmar), "
          f"{out.stat().st_size / 1024:.0f} KB -> {out.relative_to(ROOT)}")
    print(f"widget: added to {added} pages ({len(pages) - added} already had it)")


if __name__ == "__main__":
    main()
