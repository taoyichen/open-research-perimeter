# Contributing & Customizing `open-research-perimeter`

Open researchers, maintainers, and legal engineers are welcome to contribute under [LEGAL_CONTRACT.md](LEGAL_CONTRACT.md).

## Adding a Newly Acquired Subsidiary or Additional Disqualified Lab

1. Edit [contracts/banned-entities-overlay.xml](contracts/banned-entities-overlay.xml) to add an `<AcquiredOrAffiliatedEntity .../>` or `<BannedPrimaryEntity .../>` entry (or run `make sync-feeds` to pull newly published `bots.json` / `.well-known/sail` CIDR blocks).
2. Recompile and formally verify all `Z3` Deontic theorems (`L0`–`L8`), prose files, `HTTP 451` firewalls, and accessible diagrams:
   ```bash
   make compile
   make verify
   ```
3. Every pull request must pass `Z3` consistency, transitive closure, clause-necessity ablation (`0` dead clauses), `pytest`, `check-publish-readiness`, and `gitleaks`.
