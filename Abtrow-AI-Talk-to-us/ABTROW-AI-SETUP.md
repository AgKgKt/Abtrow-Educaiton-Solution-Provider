# Abtrow AI + "Talk to us": setup

This adds a **Talk to us** button to every page of the Abtrow site, with two choices:

1. **Ask Abtrow AI**: answers general questions using only your own website content (English and Myanmar pages, plus the cost planner figures), with links to the pages it used.
2. **Talk to a counsellor**: phone, enquiry form, email and Facebook (Messenger, Viber and Telegram are optional).

If the AI isn't set up yet (for example on GitHub Pages), option 1 is greyed out and option 2 still works.

## Files: copy them into your GitHub repository, keeping the folders

```
functions/api/chat.js              ← the chatbot server (Cloudflare Pages Function, keeps your API key secret)
tools/abtrow_ai.py                 ← builds docs/ai/knowledge.json and adds the button to every page
tools/talk.js, tools/talk.css      ← the button and chat window
tools/check_links.py               ← weekly broken-link check
.github/workflows/check-links.yml  ← runs that check every Monday
```

## 1. Build and push

From the project folder (the one with `docs/`):

```sh
python3 generate.py --url https://www.abtrow.com/    # only when you changed source/
python3 tools/abtrow_ai.py                           # always run this after generate.py
git add . && git commit -m "Add Abtrow AI" && git push
```

`abtrow_ai.py` prints something like `knowledge: 547 sections …` and `widget: added to 168 pages`. It's safe to run more than once.

Run it every time you regenerate the site, so the bot knows your latest information.

## 2. Check the Cloudflare build settings

Cloudflare → Workers & Pages → **abtrow** → **Settings → Build**:

- **Root directory:** empty (the repository root), so Cloudflare can see the `functions/` folder.
- **Build output directory:** `docs`.
- **Build command:** you can leave it empty if you run `abtrow_ai.py` yourself before pushing. Or set it to `python3 tools/abtrow_ai.py` and Cloudflare will refresh the knowledge on every deploy.

## 3. Add your OpenAI key (keep it secret)

1. On platform.openai.com, create an API key, add a small amount of credit, and set a **monthly budget limit** (e.g. $10). Low-cost models usually cost well under 1 US cent per question.
2. Cloudflare → abtrow → **Settings → Variables and Secrets → Add**:
   - `OPENAI_API_KEY`: type **Secret**, value = your key
   - `OPENAI_MODEL` (optional): the current low-cost model name from OpenAI's pricing page. Without it, the code uses `gpt-4o-mini`.
3. **Deployments → Retry deployment** (or push again) so the secret takes effect.

Never put the key in any file in GitHub.

## 4. Test

- Open `https://www.abtrow.com/api/chat`. You should see `{"ok":true}`.
- Open the site, click **Talk to us → Ask Abtrow AI**, and try:
  *"How much does a year in Germany cost?"*, *"Can a Myanmar student get a UK student visa?"*, *"ဟန်ဂေရီမှာ ပညာသင်ဆု ရနိုင်လား"*.
- Click **Talk to a counsellor** and check that each contact works.

## Optional settings

- **Contacts:** edit the top of `tools/talk.js` (`messenger`, `viber`, `telegram`). Leave a value as `''` to hide its button.
- **Firmer abuse limit:** create a KV namespace, then bind it in Settings → Bindings as `RATE_LIMIT`. Without it, the limit is best-effort (30 questions per visitor per hour).
- **Other domains:** if you call the API from another site, add `ALLOWED_ORIGINS` (comma-separated). Requests from other websites are refused by default.
- **Open the panel from your own links:** add `data-talk="human"` or `data-talk="ai"` to any link.

## How the bot stays safe

- It only answers from your published pages. If something isn't there, it says so and suggests a counsellor.
- Visa questions get general information plus the official link, never a decision. For UK questions it always mentions the March 2026 restriction for Myanmar nationals.
- It never asks for passport, bank or ID details, and tells users not to share them.
- Personal questions (applications, payments, refused visas), or more than 5 questions, show a **Talk to a counsellor** button.
- Chats aren't stored anywhere; only the visitor's browser keeps the conversation until the tab closes.

## Weekly link check

After you push, GitHub runs `tools/check_links.py` every Monday (or on demand: **Actions → Weekly link check → Run workflow**). If a GOV.UK, embassy or university link breaks, the run fails and GitHub emails you the list.
