# comparison-site-kit

A reproducible playbook + scaffold for building **GEO-optimized SaaS comparison sites** — the kind of static, AI-citable pricing/comparison page that ranks in both Google and AI answer engines (ChatGPT / Claude / Perplexity / AI Overviews).

Build one in a day, ~$10 domain cost, pure static HTML, zero framework, host free on Cloudflare. Pick a niche, drop in the pricing data, ship.

> This repo open-sources the **method and scaffold**. The valuable, non-copyable part — the actual up-to-date pricing data you gather and your execution — stays yours. Engine is open; the data moat is the operator's.

## Why comparison sites for GEO

Search is moving from result pages to AI answers. When someone asks an AI "which newsletter platform is cheapest for 10k subscribers?", the model doesn't invent the answer — it pulls from what's ranked and citable on the web. A well-structured comparison site with **complete, dated, sourced pricing data** is exactly what gets cited, because most content farms only publish entry-tier prices — a full price curve, integrated across competitors, is scarce and hard to copy.

**Fail-safe by design:** even if you earn zero affiliate revenue, the real pricing data + SEO pages remain an asset that keeps getting cited. Low downside, compounding upside.

## The model

One input file (`niche.yaml`) → a full site:

```yaml
niche: "newsletter platforms"
head_keyword: "newsletter platform pricing"
competitors:
  - name: ExampleCo
    pricing_url: "https://exampleco.com/pricing"
    pricing_model: "flat-tier | revenue-share | per-seat | usage"
    affiliate: { program_url: "https://...", rate: "30% recurring", cookie: "60d" }
  # 3–6 competitors, ordered by market share
domain: "your-niche-calc.com"   # include the head keyword
```

## Page matrix (intent funnel, not a flat pile)

| Layer | Page | URL | Intent |
|---|---|---|---|
| Awareness (head-term traffic) | Full pricing table (all competitors, **complete curves**) | `/pricing/` | "what exists, how much" — the data-moat flagship |
| Consideration | Interactive calculator (home) + comparison matrix (every 2-competitor combo) | `/`, `/compare/A-vs-B/` | "which one" |
| Action (high-convert) | Migration guides ("how to migrate A to B") | `/guides/migrate-A-to-B/` | "how to switch" — closest to the affiliate link |

- Comparison pages = C(competitors, 2); build the combos involving your highest-commission competitor first.
- Internal-link into a ring: the full table is the hub; awareness traffic flows down to the action-layer affiliate links.

## Iron rules (data = credibility; one wrong number and the site is worthless)

1. **Pricing data is always pulled live from the official source and timestamped.** No fabrication, no interpolation; mark undisclosed tiers honestly as "beyond published tiers." Scrape order to try: official slider/pricing page → data island (e.g. `__NEXT_DATA__`) → React fiber tree → network requests.
2. **Check the affiliate commission table before committing to a niche** — commission density decides the traffic threshold to break even.
3. Every table carries a `caption` with the source URL + fetch date.

## Tech stack (the default answer — don't overthink it)

- **Pure static HTML + vanilla JS** (the calculator is a few dozen lines). Zero framework, zero build.
- **Cloudflare Workers static hosting** — free, unlimited, and no ban on affiliate sites (some free tiers forbid them). `wrangler deploy`.
- **Analytics** = Cloudflare Web Analytics (free, cookieless, auto-injected from the dashboard).
- Skeleton files: `index.html` (calculator) / `pricing-data.js` (data; put source + date in the file header) / `calc.js` / `style.css` / `sitemap.xml` / `robots.txt` (AI-crawler allow-list) / `llms.txt` (citable facts) / `wrangler.jsonc`.

## GEO / AIO basics (the precondition to being cited by AI)

- **JSON-LD per page**: calculator = `WebApplication`+`FAQPage`; comparison = `Article`+`FAQPage`; migration = `HowTo`+`FAQPage`.
- **`robots.txt` explicit Allow**: `GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`, `CCBot`.
- **`llms.txt`**: pre-formatted citable facts, dated.
- **FAQ answers in complete sentences** (AI-excerpt friendly), not fragments.

### Six-dimension pre-launch self-check

Before shipping any page, tick all six:

1. **Site structure** — clear hierarchy, semantic URLs, navigable IA.
2. **Schema** — JSON-LD marks the entities (covered above).
3. **Meta** — unique, accurate title/description per page, containing the query term.
4. **Content readability** — one topic per screen, conclusion-first, FAQ in full sentences, cleanly excerptable.
5. **Citation signals** — `llms.txt` + internal links + external references.
6. **AI-search visibility (the north star)** — after launch, actually ask ChatGPT/Perplexity a category question and check: do you appear? are you cited?

Dimensions 1–5 are the cause; **dimension 6 is the effect**. Don't mistake finishing 1–5 for finishing GEO.

## Anti-footprint rule (if you build several)

If you run a network of these, **every site must have its own visual language — never reuse one `style.css` across interlinked sites.** Same template + same design + cross-links = a PBN fingerprint Google penalizes. Keep the class names and CSS variable names stable (`--ink` / `--paper` / `--card` / `--accent` / `--line` / `--muted`) but swap the implementation per site: font family, light/dark, shadow style, corner radius, density. HTML stays unchanged; only the skin differs.

## Niche scanner

`niche-scanner.py` turns "which niche next" from a hunch into a scored ranking. The scoring philosophy: favor **high affiliate density + complex pricing (so a calculator is useful) + enough competitors to compare + low content saturation (nobody has aggregated the full curves yet)**. The most counter-intuitive and important lever is **low saturation** — VPN/hosting have the highest commissions but tens of thousands of comparison sites, so marginal ranking opportunity ≈ 0. Edit the `CANDIDATES` list with your own niches (the ones shipped are generic placeholders).

```bash
python3 niche-scanner.py          # ranked queue
python3 niche-scanner.py --json   # JSON
```

## Recording / indexing

1. **IndexNow** (no account, do first): generate a key → deploy the key file at the site root → POST all URLs to `api.indexnow.org`. Bing-family instant push (ChatGPT search indexes off Bing).
2. **Google Search Console**: add a URL-prefix property, verify by HTML file, submit the sitemap.

## License

MIT — see [LICENSE](LICENSE).

---

*This is a methodology + scaffold, not a guarantee of ranking or revenue. Pricing data must be gathered and kept current by you; do your own compliance check for affiliate programs and local law.*
