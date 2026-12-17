"""Abtrow AI: meaning vectors for the knowledge sections and approved answers.

Runs as the Cloudflare Pages build command (repo root):  python tools/embed.py
It reads docs/ai/knowledge.json and docs/ai/faq.json, asks OpenAI for one embedding per section and per approved
question, and writes docs/ai/vectors.json. functions/api/chat.js then ranks sections by meaning as well as by words.

The OpenAI key comes from the build environment (OPENAI_API_KEY, the same Cloudflare secret the chat uses), so it never
leaves Cloudflare. If the key is missing or OpenAI fails, the script prints a note and exits 0: the site still deploys
and the chat falls back to word search only. Standard library only.
"""
import base64, hashlib, json, os, sys, time, urllib.request
from array import array
from pathlib import Path

MODEL, DIM, BATCH = 'text-embedding-3-small', 256, 96
DOCS = Path(__file__).resolve().parent.parent / 'docs'


def chunk_text(c):
    return f"{c['title']} — {c['section']}\n{c['text']}"[:1200]


def faq_text(f):
    return f"{f['q']}\n{f.get('q_my', '')}"


def embed(key, texts):
    out = []
    for i in range(0, len(texts), BATCH):
        body = json.dumps({'model': MODEL, 'input': texts[i:i + BATCH], 'dimensions': DIM}).encode()
        for attempt in range(3):
            try:
                req = urllib.request.Request('https://api.openai.com/v1/embeddings', data=body, method='POST',
                                             headers={'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'})
                with urllib.request.urlopen(req, timeout=60) as r:
                    data = json.load(r)['data']
                out += [d['embedding'] for d in sorted(data, key=lambda d: d['index'])]
                break
            except Exception as e:  # retry, then give up
                if attempt == 2:
                    raise
                print(f'embed: retry after {e}')
                time.sleep(2 + attempt * 3)
    return out


def pack(vectors):
    """Normalised vectors as int8 (x127), base64: ~256 bytes per item."""
    a = array('b')
    for v in vectors:
        n = sum(x * x for x in v) ** 0.5 or 1.0
        a.extend(max(-127, min(127, round(x / n * 127))) for x in v)
    return base64.b64encode(a.tobytes()).decode()


def main():
    key = os.environ.get('OPENAI_API_KEY', '').strip()
    kb_path, faq_path = DOCS / 'ai' / 'knowledge.json', DOCS / 'ai' / 'faq.json'
    if not kb_path.exists():
        print('embed: docs/ai/knowledge.json not found, skipping')
        return
    if not key:
        print('embed: OPENAI_API_KEY is not set in the build environment, skipping (chat uses word search only)')
        return
    kb = json.loads(kb_path.read_text(encoding='utf-8'))
    faq = json.loads(faq_path.read_text(encoding='utf-8')).get('faq', []) if faq_path.exists() else []
    chunks = kb['chunks']
    texts = [chunk_text(c) for c in chunks]
    try:
        t0 = time.time()
        cv = embed(key, texts)
        fv = embed(key, [faq_text(f) for f in faq]) if faq else []
    except Exception as e:
        print(f'embed: OpenAI request failed ({e}); skipping (chat uses word search only)')
        return
    fingerprint = hashlib.sha1(json.dumps([c['id'] for c in chunks] + [f['id'] for f in faq]).encode()).hexdigest()[:12]
    out = {'model': MODEL, 'dim': DIM, 'built': kb.get('built'), 'chunks_n': len(chunks), 'faq_n': len(faq),
           'fingerprint': fingerprint, 'chunks': pack(cv), 'faq': pack(fv), 'faq_ids': [f['id'] for f in faq]}
    (DOCS / 'ai' / 'vectors.json').write_text(json.dumps(out, separators=(',', ':')), encoding='utf-8')
    print(f'embed: {len(cv)} sections + {len(fv)} approved questions in {time.time() - t0:.1f}s -> docs/ai/vectors.json')


if __name__ == '__main__':
    try:
        main()
    except Exception as e:  # never break the deploy
        print(f'embed: unexpected error ({e}); skipping')
    sys.exit(0)
