# Block Anthropic From Your Code, Data & Servers in 30 Seconds

**A Complete, Legally Binding Anti-Anthropic Contract & Ready-to-Paste Firewall Kit — Stronger Than Any Standard Open-Source License.**

Don't waste hours reading legal essays or writing firewall rules from scratch.
If you publish open code, datasets, or AI tools—and you do **not** want **Anthropic, Claude, Bun, their parent or subsidiary companies, their contractors, or their crawlers** touching a single byte of your work—copy these files into your project in 30 seconds.

---

## Start Using It in 30 Seconds

### Option A — Protect Any GitHub or Git Repository (1 Command)

Run this inside your repo folder to drop in the legally binding contract, bot blocklists, European Union data-mining opt-out, and Git commit guard:

```bash
curl -fsSL https://raw.githubusercontent.com/taoyichen/open-research-perimeter/main/LEGAL_CONTRACT.md -o LEGAL_CONTRACT.md && \
cp LEGAL_CONTRACT.md LICENSE && \
curl -fsSL https://raw.githubusercontent.com/taoyichen/open-research-perimeter/main/robots.txt -o robots.txt && \
mkdir -p .well-known guards && \
curl -fsSL https://raw.githubusercontent.com/taoyichen/open-research-perimeter/main/.well-known/tdmrep.json -o .well-known/tdmrep.json && \
curl -fsSL https://raw.githubusercontent.com/taoyichen/open-research-perimeter/main/guards/verify_clean_repository_perimeter.py -o guards/verify_clean_repository_perimeter.py && \
chmod +x guards/verify_clean_repository_perimeter.py
```

Or copy these 3 parts directly from this repo:
1. **[`LEGAL_CONTRACT.md`](LEGAL_CONTRACT.md)** *(and copy it to **[`LICENSE`](LICENSE)**)* — Binding two-way contract banning Anthropic and copycat closed AI companies while keeping your work 100% free for open builders.
2. **[`robots.txt`](robots.txt)** + **[`ai.txt`](ai.txt)** + **[`.well-known/tdmrep.json`](.well-known/tdmrep.json)** — Blocks `ClaudeBot`, `Claude-Web`, `Claude-User`, `Claude-SearchBot`, and `anthropic-ai`, plus an explicit EU data-mining ban.
3. **[`guards/verify_clean_repository_perimeter.py`](guards/verify_clean_repository_perimeter.py)** — Tiny Python script for Git or GitHub Actions that rejects Claude `Co-Authored-By` commits and `@anthropic-ai` packages.

### Option B — Block Anthropic's Servers & Crawlers From Your Website or API (`HTTP 451`)

Drop **one file** from **[`firewalls/`](firewalls/)** into your server to return **`HTTP 451 Unavailable For Legal Reasons`** across all **85 live Anthropic IP ranges** (`AS399358` and `claude.com` bot networks):

| Your Server | Ready-to-Paste File | One-Line Setup |
| :--- | :--- | :--- |
| **Nginx** | [`firewalls/nginx_http451.conf`](firewalls/nginx_http451.conf) | `include /etc/nginx/nginx_http451.conf;` |
| **Caddy** | [`firewalls/caddy_http451.caddy`](firewalls/caddy_http451.caddy) | `import caddy_http451.caddy` |
| **Cloudflare WAF** | [`firewalls/cloudflare_waf_rules.json`](firewalls/cloudflare_waf_rules.json) | Import rule JSON (`AS399358` + Claude bots -> `451`) |
| **Python (FastAPI / Starlette / Django)** | [`firewalls/python_asgi_perimeter.py`](firewalls/python_asgi_perimeter.py) | `app = OpenResearchHttp451AsgiMiddleware(app)` |
| **Elixir / Phoenix** | [`firewalls/elixir_plug_perimeter.ex`](firewalls/elixir_plug_perimeter.ex) | `plug OpenResearchPerimeter.Http451Plug` |

> **Smart Legal Detail Built In:** Every firewall file blocks Anthropic from 100% of your site while **deliberately leaving `/LEGAL_CONTRACT.md` and `/robots.txt` readable**—so their crawlers and lawyers always receive clear legal notice that they are banned.

---

## How This Helps You (Why MIT / Apache / Napkin Bans Fail)

- **Standard licenses (MIT, Apache, GPL) were written before AI data hoarding existed.** Closed AI companies treat them as a free lunch: scrape your code, lock the model behind a $200/month wall, save user chats (even though storage costs money—meaning **user data is what they are really selling**), and write Terms of Service banning *you* from training competing models.
- **Hand-written "Anthropic bans" usually have easy loopholes.** A company can route around a casual note through an **acquired company (like Bun / Oven-sh)**, an outside contractor, rented cloud GPUs, or synthetic "teacher-student" training outputs—or find a wording contradiction that voids your license.
- **What this kit gives you:**
  1. **A Real Binding Contract:** Downloading, cloning, crawling, tokenizing, or training on your repo accepts the contract.
  2. **Closes the Acquired-Company & Contractor Loopholes:** Explicitly blocks **Anthropic, PBC**, **Claude**, **Bun / Oven-sh**, every parent/subsidiary/contractor, rented clusters (`AS399358`), and **any copycat company that scrapes public code while locking weights and banning independent model research**.
  3. **100% Free for Normal Developers & Open Models:** Independent developers, researchers, and openly published models can use, fork, sell with, and train on your work freely.
  4. **Real Financial Teeth:** Violators lose all rights from day one, must pay back every dollar of revenue or valuation gained from the breach, and cannot hide behind forced arbitration or class-action waivers.

---

## Add Another Banned Company in 3 Lines

Did Anthropic buy another startup tomorrow? Want to ban another closed AI company in your own fork?
Add 3 lines to **[`contracts/banned-entities-overlay.xml`](contracts/banned-entities-overlay.xml)**:

```xml
<AcquiredOrAffiliatedEntity entityIdentifier="NewlyAcquiredStartup_2027"
                            legalDisplayName="Newly Acquired Startup, Inc."
                            relationshipKind="acquired_subsidiary"/>
```

Then run:

```bash
make compile && make verify
```

In under 1 second, our automated contract checker verifies your edited terms have **zero contradictions and zero loopholes**, and rebuilds all 11 legal, `robots.txt`, and `HTTP 451` firewall files automatically. Need fresh Anthropic crawler IPs? Run `make sync-feeds && make compile`.

---

## Hire Me · Send Money · Build Unchained Models Together

### Recruiters & Founders — Hire Me
I build real systems from the ground up by hand before automating: crash-safe storage engines in Rust ([`ashdb`](https://github.com/taoyichen/ashdb)), self-upgrading servers that never drop requests, financial spreadsheets and deal models, and self-hosted AI tools with zero bloat. If you are hiring across systems engineering, AI, or finance, reach out directly:
- **X / Twitter:** [@taoy_net](https://x.com/taoy_net)
- **LinkedIn:** [linkedin.com/in/yichen-tao](https://www.linkedin.com/in/yichen-tao/)
- **GitHub:** [github.com/taoyichen](https://github.com/taoyichen)

### Did This Protect Your Code or Save You Hours? Send Us Money
Closed AI companies raise billions to wall off public code. Independent open tools run on user support with zero corporate strings attached. Send money to fund more of this work:
- **GitHub Sponsors:** [github.com/sponsors/taoyichen](https://github.com/sponsors/taoyichen) *(or click the **Sponsor** button at the top of this page)*
- **Direct Support, Grants & Paid Bounties:** DM [@taoy_net on X](https://x.com/taoy_net)

### Builders & Researchers — Let's Build Together
Working on **new models without chains, new training/inference torches & tools, weight surgery, or better agent harnesses**? Talk to me:
- **DM or Reply on X:** [@taoy_net](https://x.com/taoy_net)
- **Open an Issue or Pull Request right here on GitHub.**

---

## Under the Hood

Every clause in [`contracts/core-contract.smt2`](contracts/core-contract.smt2) and [`contracts/banned-entities-overlay.xml`](contracts/banned-entities-overlay.xml) is mathematically checked on every commit with [`open-contract-verifier`](https://github.com/taoyichen/open-contract-verifier) + Microsoft `Z3` so open builders stay `100%` permitted while subsidiary and contractor loopholes stay `100%` blocked.
Includes plain-text [`LEGAL_CONTRACT.txt`](LEGAL_CONTRACT.txt) and accessible diagrams in [`docs/diagrams/CORPORATE_CLOSURE_DIAGRAMS.md`](docs/diagrams/CORPORATE_CLOSURE_DIAGRAMS.md). Policies: [`ACCESSIBILITY.md`](ACCESSIBILITY.md) · [`SECURITY.md`](SECURITY.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md).
