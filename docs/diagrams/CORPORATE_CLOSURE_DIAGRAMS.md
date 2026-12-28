# Verified Transitive Corporate-Closure & Deontic Perimeter Diagrams

```mermaid
flowchart TB
  CORE["core-contract.smt2 (6 Load-Bearing Deontic Clauses)\nZ3 Proven: 0 Contradictions · 0 Loopholes · 0 Dead Clauses"]
  NOTICE["Section 2 Notice Safe Harbor ([CLAUSE_1])\nAllows ONLY /LEGAL_CONTRACT.* · /robots.txt · /ai.txt · /.well-known/tdmrep.json"]
  OPEN["Section 4 & 5 Open Researchers & Self-Hosted Open Models ([CLAUSE_4], [CLAUSE_5])\nPermitted Under Reciprocal Open Source + Weight Publication"]
  CORE --> NOTICE
  CORE --> OPEN
  Anthropic_PBC["Disqualified Primary Entity: Anthropic, PBC\nAS399358 · 84 IPv4 / 1 IPv6 CIDRs -> HTTP 451"]
  CORE -->|"Disqualified ([CLAUSE_2])"| Anthropic_PBC
  Bun_OvenSh["Transitively Disqualified (acquired_subsidiary):\nBun / Oven-sh -> HTTP 451"]
  Anthropic_PBC -->|"Transitive Closure ([CLAUSE_3])"| Bun_OvenSh
  Claude_Model_Family["Transitively Disqualified (operated_ai_model_and_agent_system):\nClaude Proprietary Model & Agent Family -> HTTP 451"]
  Anthropic_PBC -->|"Transitive Closure ([CLAUSE_3])"| Claude_Model_Family
```

Accessible Vector Map: [corporate_closure_map.svg](corporate_closure_map.svg) · Screen-Reader HTML Table: [accessible_disqualification_schedule.html](accessible_disqualification_schedule.html)

| Entity Identifier | Legal Display Name | Role / Relationship | ASNs | IPv4 / IPv6 Prefixes | Banned Crawlers & Package Tokens |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Anthropic_PBC` | Anthropic, PBC | Primary Disqualified Entity | `AS399358` | `84 IPv4 / 1 IPv6 CIDRs` | `ClaudeBot, Claude-Web, Claude-User, Claude-SearchBot, anthropic-ai` |
| `Bun_OvenSh` | Bun / Oven-sh | `acquired_subsidiary` of `Anthropic_PBC` | Inherited | Inherited | Inherited |
| `Claude_Model_Family` | Claude Proprietary Model & Agent Family | `operated_ai_model_and_agent_system` of `Anthropic_PBC` | Inherited | Inherited | Inherited |
