# Automation Tools — GitHub Pages + GitHub Actions

Personal social-media dashboard: multi-account list, content studio,
one post -> queue for all accounts, link manager, analytics, logs.
Premium light UI, mobile-first. Data stays in the browser (localStorage).

## Files
- `index.html` — the dashboard (GitHub Pages serves this)
- `queue.json` — pending scheduled posts for GitHub Actions
- `.github/workflows/deploy-pages.yml` — publishes the site to GitHub Pages
- `.github/workflows/scheduled-post.yml` — every 15 min, posts due queue items
- `scripts/post_queue.py` — posts via the official X API
- `requirements.txt` — Python packages for the script

## Setup (mobile browser diyei hobe)
1. GitHub-e ekta **public** repository banan (Free plan-e Pages shudhu public repo-te hoy).
2. Ei shob file repo-te upload korun — `.github` folder shoho.
3. Repo **Settings > Pages > Source: GitHub Actions** select korun.
4. Kichukkhon por site live hobe: `https://USERNAME.github.io/REPO-NAME/`

## Offline auto-post (official API)
Dashboard theke **queue.json Export** kore repo-r `queue.json` replace korun.
Tarpor **Settings > Secrets and variables > Actions**-e ekta secret banan:

- Name: `X_ACCOUNTS_JSON`
- Value: `{"@yourname": {"api_key":"...","api_secret":"...","access_token":"...","access_secret":"..."}}`

Credentials X Developer Portal theke nite hobe, prottek account-er malik-ke
app authorize korte hobe. **Password/cookie kokhono repo ba secret-e rakhben na.**

Sotto kotha: X API free na. Post proti credit kate, link shoho post-e beshi
kate. Credit shesh hole post bondho. Cron majhe majhe koyek minute deri korte pare.

## Bikri korle ja mante hobe
- "AlcashX" naam/logo use korben na — ota onner brand.
- Buyer-ke agei bolte hobe: auto-post-er jonno tar nijer X API credit lagbe,
  dashboard ekai auto-post kore na.
- Multi-account spam, cloaking link, fake like/comment — eigulo ei tool-e nei,
  ar buyer-ke diye korale tar account ban hote pare, dayitto apnar upor asbe.
