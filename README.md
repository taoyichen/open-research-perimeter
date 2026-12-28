# `open-research-perimeter`

**Microsoft `Z3`-Verified Open-Research Reciprocity & Anti-Enclosure Bilateral Legal Contract, Extensible Corporate/Subsidiary Schedule, W3C/EU TDM Reservation, and Multi-Stack `HTTP 451` Firewalls**

Standard permissive and copyleft licenses predate large-scale asymmetric AI scraping, synthetic teacher-student distillation laundering, and Terms-of-Service bans against independent AI distillation research. Hand-editing custom legal clauses risks hidden Deontic contradictions (`permitted AND prohibited`), multi-hop subsidiary or contractor loopholes, or blocking your own legal notice from being delivered.

`open-research-perimeter` solves this with **computational law** verified by [`open-contract-verifier`](https://github.com/taoyichen/open-contract-verifier):
1. **Bilateral Reciprocity for Open Humans & Open Models (`[CLAUSE_4]`, `[CLAUSE_5]`):** Any human or AI model that does **not** restrict independent AI/distillation research may freely use, modify, train upon, and distill from Covered Works, provided any causal derivative or **downstream student model distilled from synthetic outputs** publishes its complete source code, training/distillation scripts, and model weights for unrestricted open download.
2. **Total Transitive Anti-Enclosure Disqualification (`[CLAUSE_2]`, `[CLAUSE_3]`):** Any entity that restricts AI/distillation research or scrapes asymmetrically without publishing open weights (seeded in [contracts/banned-entities-overlay.xml](contracts/banned-entities-overlay.xml) with **Anthropic, PBC**)—together with its entire transitive graph of parents, acquired subsidiaries (**Bun / Oven-sh**), affiliates, collaborators, leased compute clusters/colabs (`AS399358`), crawlers (`ClaudeBot`, `Claude-Web`, `Claude-User`, `Claude-SearchBot`, `anthropic-ai`), SDKs, and proprietary models (**Claude**)—is unconditionally prohibited from touching any byte of the repository.
3. **Notice Safe Harbor (`[CLAUSE_1]`) & Mandatory Remedies (`[CLAUSE_6]`):** Every compiled firewall (`HTTP 451 Unavailable For Legal Reasons`) explicitly permits `/LEGAL_CONTRACT.md`, `/LEGAL_CONTRACT.txt`, `/robots.txt`, `/ai.txt`, and `/.well-known/tdmrep.json` so binding legal notice and EU Directive 2019/790 Art. 4(3) TDM reservation are always delivered, while attaching *ab initio* termination, unjust-enrichment disgorgement, class-action waiver override, and public blacklist publication upon breach.

---

## Three-Line Customization for Any Public Adopter (With `Z3` Safety Net)

Want to add a newly acquired subsidiary or another closed lab for your own repositories? Edit [contracts/banned-entities-overlay.xml](contracts/banned-entities-overlay.xml):

```xml
<AcquiredOrAffiliatedEntity entityIdentifier="NewlyAcquiredSubsidiary_2027"
                            legalDisplayName="Newly Acquired Subsidiary, Inc."
                            relationshipKind="acquired_subsidiary"/>
```

Then run one command:

```bash
make compile && make verify
```

In under 1 second, Microsoft `Z3` proves:
- **`L0` (`SAT`):** Open human developers and open self-hosted models (e.g., Gemma 4, Llama, Qwen, DeepSeek) remain permitted and unencumbered.
- **`L1`–`L6` (`UNSAT`):** `0` Deontic contradictions, `0` N-hop subsidiary/contractor/colab escapes, `0` synthetic-distillation laundering escapes, `0` conduct gaps, and `100%` disqualification of every entity in your overlay (automatically catching any conflicting custom exemption you accidentally introduce!).
- **`L7` (`6/6` Clause Necessity):** Single-clause ablation proves **zero dead or redundant clauses**.
- **`L8` (Deterministic Compilation):** Automatically regenerates:
  - [LEGAL_CONTRACT.md](LEGAL_CONTRACT.md) (`LICENSE`) & [LEGAL_CONTRACT.txt](LEGAL_CONTRACT.txt)
  - [robots.txt](robots.txt), [ai.txt](ai.txt), and [.well-known/tdmrep.json](.well-known/tdmrep.json)
  - [firewalls/nginx_http451.conf](firewalls/nginx_http451.conf), [firewalls/caddy_http451.caddy](firewalls/caddy_http451.caddy), [firewalls/cloudflare_waf_rules.json](firewalls/cloudflare_waf_rules.json), [firewalls/elixir_plug_perimeter.ex](firewalls/elixir_plug_perimeter.ex), and [firewalls/python_asgi_perimeter.py](firewalls/python_asgi_perimeter.py)
  - [guards/verify_clean_repository_perimeter.py](guards/verify_clean_repository_perimeter.py) (Git `pre-commit` & CI commit/dependency guard)

To pull the latest upstream crawler and agentic-browser CIDR blocks (`https://claude.com/crawling/bots.json` + `https://claude.com/.well-known/sail` TOML + `AS399358`):

```bash
make sync-feeds && make compile && make verify
```

---

## Drop-In Integration Into Your Repositories & Web Servers

- **Git Repository Protection:** Copy `LEGAL_CONTRACT.md` (as `LICENSE` and `LEGAL_CONTRACT.md`), `robots.txt`, `.well-known/tdmrep.json`, and `guards/verify_clean_repository_perimeter.py` into your repository, or reference `.pre-commit-config.yaml`.
- **Nginx:** `include /etc/nginx/open-research-perimeter/nginx_http451.conf;`
- **Caddy:** `import caddy_http451.caddy`
- **Elixir / Phoenix (`Endpoint`):** `plug OpenResearchPerimeter.Http451Plug`
- **Python ASGI (FastAPI / Starlette / Django ASGI):** `app = OpenResearchHttp451AsgiMiddleware(app)`

---

## Verified Corporate-Closure Diagrams & Accessible Schedule

See [docs/diagrams/CORPORATE_CLOSURE_DIAGRAMS.md](docs/diagrams/CORPORATE_CLOSURE_DIAGRAMS.md), the WCAG 2.2 AAA vector map [docs/diagrams/corporate_closure_map.svg](docs/diagrams/corporate_closure_map.svg), and the screen-reader HTML schedule [docs/diagrams/accessible_disqualification_schedule.html](docs/diagrams/accessible_disqualification_schedule.html).
