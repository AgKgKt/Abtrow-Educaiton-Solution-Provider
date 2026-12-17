# Abtrow Education | GitHub Pages deployment

This export includes the English and Myanmar site, university and course finders, comparison tools, study cost calculator, visa links, preparation checklists and Google Form links. It runs as static HTML, CSS and JavaScript. No build, API keys, hosting account from the previous provider or server runtime is required to serve the included pages.

## Deploy with GitHub Desktop

1. Extract the ZIP. Locate the folder with this README, docs, source, generate.py and verify.py.
2. Sign in to GitHub Desktop. Create a new repository named abtrow-education with the default branch main. Open its folder from the Repository menu.
3. For the simplest public deployment, copy only the entire docs folder into that repository. Keep docs/index.html and docs/.nojekyll in place. Keep the rest of this ZIP as your private editable backup. If you upload the complete project to a public repository, everyone can read the generator and data files too.
4. Commit the files, select Publish repository and choose visibility. GitHub Free supports Pages from public repositories. Use a qualifying plan for a private repository. Treat the website itself as public. Never add student records, form responses, credentials or private documents to docs.
5. On GitHub open the repository, then Settings → Pages → Build and deployment. Choose Deploy from a branch, select main and /docs, and save.
6. Check the Pages deployment in Actions. When complete, use Visit site under Settings → Pages. For a project called abtrow-education, the usual address is https://USERNAME.github.io/abtrow-education/ with your GitHub username in place of USERNAME.
7. Test the English and Myanmar homepages, a university profile, comparison, cost planner, preparation stories and the enquiry form. Check the form title without submitting test data. Keep the old site available until you are happy with the new one.

If using Git instead, create an empty remote repository and run the following in the extracted project folder. Replace USERNAME first. These commands publish only docs. Authenticate through GitHub’s normal sign-in flow.

```sh
git init -b main
git add docs
git commit -m "Add Abtrow website"
git remote add origin https://github.com/USERNAME/abtrow-education.git
git push -u origin main
```

## Preview and update

Use Python 3.10 or later. On Windows replace python3 with py -3 if needed. Run from the folder containing this README.

```sh
python3 verify.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open http://127.0.0.1:8000/ and press Ctrl+C to stop. Use HTTP because folder links need index.html handling.

- docs/ contains the ready-to-serve site. All internal paths support a repository subfolder or domain root.
- source/assets/ contains all scripts, stylesheets, photographs and logos.
- source/ contains the original Python generators, structured university data, preparation stories and visa resources. Start with build.py for shared templates, finder.py for the build sequence, planner.py and assets/costs.js for the calculator, visa.json for official links, and journeys.txt and stories.py for the stories and Google Form destination.
- functions/ and tools/ contain the optional Cloudflare chatbot and its build/link-check utilities. See ABTROW-AI-SETUP.md for setup; this export does not include a scheduled link-check workflow.
- generate.py runs the generators in a temporary folder, adapts paths, validates the result and replaces docs. It preserves docs/CNAME. Back up any manual edits first. Always edit source files for lasting changes.
- verify.py checks local HTML references, fragments and CSS asset paths. It does not contact external sites.

## Set the final URL for Google indexing

The included build works before you choose a domain. It uses relative canonical and language links and omits the sitemap until you specify a public address. Once you know your exact live URL, run this command with your own URL including the repository path.

```sh
python3 generate.py --url https://USERNAME.github.io/abtrow-education/
python3 verify.py
```

This creates docs/sitemap.xml, sets the sitemap address in robots.txt and writes absolute canonical and alternate links. Use the same command for future updates. Running without --url restores the portable version. Replace the repository’s docs folder with the newly generated one, commit and push. Submit the live sitemap URL in Google Search Console after verifying ownership. Project-level robots.txt only applies if served at the domain root.

For a custom domain, set it under Settings → Pages, follow GitHub’s DNS and domain verification instructions, preserve CNAME and enable HTTPS when available. Rebuild with the full public URL, for example https://www.example.org/ without the repository name. Update links in marketing materials separately.

## Privacy and continuity

The public business phone number, office address, email, Facebook page and Google Form respondent link remain visible. Google still hosts the form and its responses. Keep the form open to your intended audience. External resources and email links require their respective services. No form submissions, account credentials, Git history or hosting configuration are included. Checklist ticks stay in browser storage and will start fresh at a different domain. Review visa rules, budgets and time-sensitive information before launch.

## GitHub references

- [Publishing source and branch settings](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
- [Custom domain setup](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)
