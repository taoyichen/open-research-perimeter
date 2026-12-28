# Security & Perimeter Enforcement Policy

## 1. Defense-in-Depth Legal + Technical Perimeter

`open-research-perimeter` pairs a formally verified bilateral contract (`core-contract.smt2` -> [LEGAL_CONTRACT.md](LEGAL_CONTRACT.md)) with active technical enforcement across network edges and Git repositories:
1. **Formal `Z3` Deontic Verification (`L0`–`L8`):**
   - Guarantees `0` Deontic contradictions (`deontic_permitted AND deontic_prohibited`), `0` N-hop corporate/subsidiary/collaborator/machine/model loopholes, `0` fork/teacher/student synthetic-distillation laundering loopholes, `6/6` strictly load-bearing clauses (via single-clause ablation), and mandatory **Section 2 Legal Notice Safe Harbor** (`/LEGAL_CONTRACT.md`, `/LEGAL_CONTRACT.txt`, `/robots.txt`, `/ai.txt`, `/.well-known/tdmrep.json`).
2. **Multi-Layer `HTTP 451` Edge Enforcement:**
   - Deterministically compiles CIDR blocks (`AS399358` `160.79.104.0/21`, `2607:6bc0::/32`, `claude.com/crawling/bots.json`, and `claude.com/.well-known/sail`) and crawler User-Agents into ready-to-include Nginx, Caddy, Cloudflare WAF, Elixir Plug, and Python ASGI `HTTP 451 Unavailable For Legal Reasons` configs with `Link: </LEGAL_CONTRACT.md>; rel="blocked-by"` headers.
3. **Git & Supply-Chain Perimeter Guard (`guards/verify_clean_repository_perimeter.py`):**
   - Audits Git commit trailers and dependency manifests (`pyproject.toml`, `requirements.txt`, `package.json`, `mix.exs`, `Cargo.toml`) in `pre-commit` and CI.

## 2. Reporting Loopholes or New Acquisition Prefixes

If a disqualified entity acquires a new subsidiary, registers a new Autonomous System Number, or rotates crawler prefixes, submit a pull request updating `contracts/banned-entities-overlay.xml` (verified automatically by `Z3` in CI), or open a GitHub Security Advisory for sensitive disclosures.
