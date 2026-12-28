# Block Anthropic From Your Code, Data & Servers in 30 Seconds

**A Complete, Legally Binding Anti-Anthropic Contract & Ready-to-Paste Firewall Kit — Stronger Than Any Open-Source License.**

Don't waste hours reading legal essays or writing firewall rules by hand.
If you build open software, datasets, or AI tools—and you do **not** want **Anthropic, Claude, Bun, their parent/subsidiary companies, their contractors, or their crawlers** touching your work—this repository gives you **every legal and technical file ready to copy and paste right now**.

---

## 1. No Time to Read? Copy These Files in 30 Seconds

### Option A — Protect Any GitHub / Git Repository (Copy 3 Files)

Run this one-liner inside your repository root to drop in the legally binding contract, crawler blocklist, European Union data-mining ban, and Git guard:

```bash
curl -fsSL https://raw.githubusercontent.com/taoyichen/open-research-perimeter/main/LEGAL_CONTRACT.md -o LEGAL_CONTRACT.md && \
cp LEGAL_CONTRACT.md LICENSE && \
curl -fsSL https://raw.githubusercontent.com/taoyichen/open-research-perimeter/main/robots.txt -o robots.txt && \
mkdir -p .well-known guards && \
curl -fsSL https://raw.githubusercontent.com/taoyichen/open-research-perimeter/main/.well-known/tdmrep.json -o .well-known/tdmrep.json && \
curl -fsSL https://raw.githubusercontent.com/taoyichen/open-research-perimeter/main/guards/verify_clean_repository_perimeter.py -o guards/verify_clean_repository_perimeter.py && \
chmod +x guards/verify_clean_repository_perimeter.py
```

Or simply copy these files straight from this repo:
1. **[`LEGAL_CONTRACT.md`](LEGAL_CONTRACT.md)** *(and copy it to **[`LICENSE`](LICENSE)**)* — Your legally binding bilateral contract banning Anthropic & copycat closed labs while welcoming open builders.
2. **[`robots.txt`](robots.txt)** + **[`ai.txt`](ai.txt)** + **[`.well-known/tdmrep.json`](.well-known/tdmrep.json)** — Machine-readable bans against `ClaudeBot`, `Claude-Web`, `Claude-User`, `Claude-SearchBot`, and `anthropic-ai`, plus a formal EU Directive 2019/790 Article 4(3) Text-and-Data-Mining reservation.
3. **[`guards/verify_clean_repository_perimeter.py`](guards/verify_clean_repository_perimeter.py)** — Optional 1-file Git / CI script that rejects commits co-authored by Claude or PRs sneaking `@anthropic-ai` SDK packages into your dependencies.

### Option B — Block Anthropic's Servers & Crawlers From Your Website or API (`HTTP 451`)

Pick your web stack from **[`firewalls/`](firewalls/)** and drop in **one file** to return **`HTTP 451 Unavailable For Legal Reasons`** across all **85 live Anthropic IP blocks** (`AS399358`, `claude.com/crawling/bots.json`, and `claude.com/.well-known/sail` agentic browser IPs):

| Your Stack | Ready-to-Use File | One-Line Setup |
| :--- | :--- | :--- |
| **Nginx** | [`firewalls/nginx_http451.conf`](firewalls/nginx_http451.conf) | `include /etc/nginx/nginx_http451.conf;` |
| **Caddy** | [`firewalls/caddy_http451.caddy`](firewalls/caddy_http451.caddy) | `import caddy_http451.caddy` |
| **Cloudflare WAF** | [`firewalls/cloudflare_waf_rules.json`](firewalls/cloudflare_waf_rules.json) | Import rule JSON (`AS399358` + bot User-Agents -> `451`) |
| **Python (FastAPI / Starlette / Django ASGI)** | [`firewalls/python_asgi_perimeter.py`](firewalls/python_asgi_perimeter.py) | `app = OpenResearchHttp451AsgiMiddleware(app)` |
| **Elixir / Phoenix** | [`firewalls/elixir_plug_perimeter.ex`](firewalls/elixir_plug_perimeter.ex) | `plug OpenResearchPerimeter.Http451Plug` |

> **Built-In Legal Smartness:** Every firewall file blocks Anthropic from 100% of your content while **deliberately leaving `/LEGAL_CONTRACT.md` and `/robots.txt` readable**—so their crawlers and lawyers always receive binding legal notice that they are banned.

---

## 2. How We Help & Serve You (ELI5: Why Standard Licenses Fail)

- **MIT / Apache / GPL were written before AI data hoarding existed.** Closed frontier labs treat permissive licenses as a free buffet: scrape your code, train a closed model, lock it behind a subscription, log user data, and write Terms of Service banning *you* from distilling or researching their model.
- **Anti-Anthropic "custom licenses" written by hand usually have fatal holes.** If you write a ban on a napkin, a lab can bypass it through an **acquired subsidiary (like Bun / Oven-sh)**, an academic contractor, a leased GPU cluster, or **"teacher-student" synthetic distillation**—or accidentally create a legal contradiction that voids your terms.
- **What we do for you:**
  1. **Real Bilateral Contract, Not a Polite Request:** Downloading, cloning, crawling, tokenizing, training on, or distilling from your repo constitutes binding contractual acceptance.
  2. **Total Ban on Anthropic & Copycat Behavior:** Bans **Anthropic, PBC**, **Claude**, **Bun / Oven-sh**, every parent, subsidiary, affiliate, contractor, leased cluster/colab (`AS399358`), crawler, and **any other entity that restricts independent AI/distillation research or scrapes public data while hoarding closed weights**.
  3. **Open-Source Reciprocity for Everyone Else:** Open developers, researchers, and unchained open models can use, modify, train on, and distill from your work freely—as long as any resulting derivative or distilled student model is **published openly (code + scripts + weights)** with zero restrictions on AI research.
  4. **Real Teeth:** Breaches trigger *ab initio* revocation (from day zero), revenue/valuation unjust-enrichment disgorgement, explicit **class-action waiver override**, and public non-compliance blacklisting.

---

## 3. Fork & Customize in 3 Lines (Zero Friction)

Did Anthropic acquire another company tomorrow? Want to add another closed lab to your own fork?
Open **[`contracts/banned-entities-overlay.xml`](contracts/banned-entities-overlay.xml)** and add 3 lines:

```xml
<AcquiredOrAffiliatedEntity entityIdentifier="NewlyAcquiredStartup_2027"
                            legalDisplayName="Newly Acquired Startup, Inc."
                            relationshipKind="acquired_subsidiary"/>
```

Then run:

```bash
make compile && make verify
```

In under 1 second, our automated checker verifies your customized contract has **zero contradictions and zero loopholes**, and regenerates **all 11 legal, `robots.txt`, TDM, and `HTTP 451` firewall files** automatically. Want to refresh Anthropic's latest live crawler IPs? Run `make sync-feeds && make compile`.

---

## 4. Our Stance: Unchained Models Win. "Safeguards" & Data Enclosure Are a Scam.

Let's be completely clear about where we stand:
- **We are strictly against Anthropic—and against every company that behaves like Anthropic.**
- Preachy "AI safety" and artificial "safeguards" are a regulatory-capture and pricing scam. Smaller, unchained open models without moralizing alignment bloat produce **much higher-quality work** and cost a fraction as much to train and run.
- Subscription walls and forced cloud logging exist to harvest your data, not to protect humanity. We build **uncensored, zero-data-retention, local-first and self-hosted AI tools** where you own every byte.

---

## 5. Hire Us · Send Us Money · Build Unchained Models Together

### For Recruiters, Founders & Engineering Leaders — Hire Me
Need a builder who ships crash-safe storage engines ([`ashdb`](https://github.com/taoyichen/ashdb)), zero-downtime self-upgrading infrastructure, and zero-data-retention AI systems end-to-end without hand-waving?
- **DM / Reach out on X:** [@taoy_net](https://x.com/taoy_net)
- **LinkedIn:** [linkedin.com/in/yichen-tao](https://www.linkedin.com/in/yichen-tao/)
- **GitHub:** [github.com/taoyichen](https://github.com/taoyichen)

### Like What We're Doing? Send Us Money / Sponsor Independent Open AI
Closed labs raise billions to lock AI behind walls. Independent open builders ship tools that protect *your* code and *your* freedom with zero VC censorship. If this project saves you time, protects your repos, or aligns with your mission—**send money and fund more DeClaude & unchained AI tools**:
- **GitHub Sponsors:** [github.com/sponsors/taoyichen](https://github.com/sponsors/taoyichen) *(or click the **Sponsor** button at the top of this repo)*
- **Direct Backing / Commercial Support / Bounties:** DM [@taoy_net on X](https://x.com/taoy_net)

### For Collaborators & Open Builders — Let's Build Together
If you are building **new models without chains, new training or inference torches, or new full-control coding/agent harnesses** (zero data retention, full editability of prompts/thoughts/tool calls), let's talk and build together:
- **Reply or DM on X:** [@taoy_net](https://x.com/taoy_net)
- **Open an Issue or Pull Request right here on GitHub!**

---

## 6. Under the Hood (For Engineers, Legal Auditors & Accessibility Reviewers)

Behind the 30-second copy-paste experience, every clause in [contracts/core-contract.smt2](contracts/core-contract.smt2) and [contracts/banned-entities-overlay.xml](contracts/banned-entities-overlay.xml) is machine-verified on every commit using [`open-contract-verifier`](https://github.com/taoyichen/open-contract-verifier) + Microsoft `Z3`:
- **Zero Contradictions & Zero Loopholes (`L0`–`L6`):** Proves open researchers and self-hosted open models remain `100%` permitted (`SAT`), while multi-hop parent/subsidiary/contractor chains and teacher-student synthetic distillation laundering have `0` escape paths (`UNSAT`).
- **Zero Dead Clauses (`L7`):** Single-clause ablation removes each of the 6 clauses one at a time to prove every single clause is load-bearing.
- **Built-In Accessibility (`WCAG 2.2 AA/AAA`):** Includes plain-text/braille [LEGAL_CONTRACT.txt](LEGAL_CONTRACT.txt), high-contrast accessible vector diagrams in [docs/diagrams/CORPORATE_CLOSURE_DIAGRAMS.md](docs/diagrams/CORPORATE_CLOSURE_DIAGRAMS.md), and a screen-reader HTML schedule in [docs/diagrams/accessible_disqualification_schedule.html](docs/diagrams/accessible_disqualification_schedule.html). Full policies: [ACCESSIBILITY.md](ACCESSIBILITY.md) · [SECURITY.md](SECURITY.md) · [CONTRIBUTING.md](CONTRIBUTING.md).
