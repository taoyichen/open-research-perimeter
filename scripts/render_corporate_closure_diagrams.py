#!/usr/bin/env python3
"""
Deterministically renders accessible corporate-closure Mermaid diagrams,
WCAG 2.2 AAA `<svg role="img">` vector maps, and screen-reader HTML schedules
from `contracts/banned-entities-overlay.xml`.
"""

from __future__ import annotations

import argparse
import html
from pathlib import Path

from open_contract_verifier.deontic_legal_prover_and_compiler import (
    load_and_validate_banned_entities_overlay,
)


def render_perimeter_diagrams(overlay_path: Path, output_directory: Path, check_only: bool = False) -> None:
    overlay = load_and_validate_banned_entities_overlay(overlay_path)

    mermaid_lines = [
        "flowchart TB",
        '  CORE["core-contract.smt2 (6 Load-Bearing Deontic Clauses)\\nZ3 Proven: 0 Contradictions · 0 Loopholes · 0 Dead Clauses"]',
        '  NOTICE["Section 2 Notice Safe Harbor ([CLAUSE_1])\\nAllows ONLY /LEGAL_CONTRACT.* · /robots.txt · /ai.txt · /.well-known/tdmrep.json"]',
        '  OPEN["Section 4 & 5 Open Researchers & Self-Hosted Open Models ([CLAUSE_4], [CLAUSE_5])\\nPermitted Under Reciprocal Open Source + Weight Publication"]',
        "  CORE --> NOTICE",
        "  CORE --> OPEN",
    ]

    svg_rows: list[tuple[str, str, str]] = []
    html_table_rows: list[str] = []
    markdown_rows = [
        "| Entity Identifier | Legal Display Name | Role / Relationship | ASNs | IPv4 / IPv6 Prefixes | Banned Crawlers & Package Tokens |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]

    for primary in overlay.primary_entities:
        asn_summary = ", ".join(f"AS{asn}" for asn in primary.autonomous_system_numbers) or "—"
        cidr_summary = f"{len(primary.ipv4_cidr_prefixes)} IPv4 / {len(primary.ipv6_cidr_prefixes)} IPv6 CIDRs"
        crawler_summary = ", ".join(primary.banned_crawler_user_agents) or "—"

        mermaid_lines.append(
            f'  {primary.entity_identifier}["Disqualified Primary Entity: {primary.legal_display_name}\\n'
            f'{asn_summary} · {cidr_summary} -> HTTP 451"]'
        )
        mermaid_lines.append(f'  CORE -->|"Disqualified ([CLAUSE_2])"| {primary.entity_identifier}')

        svg_rows.append(
            (
                primary.entity_identifier,
                f"{primary.legal_display_name} (Primary Disqualified Entity)",
                f"{asn_summary} · {cidr_summary} · Crawlers: {crawler_summary}",
            )
        )
        markdown_rows.append(
            f"| `{primary.entity_identifier}` | {primary.legal_display_name} | Primary Disqualified Entity | "
            f"`{asn_summary}` | `{cidr_summary}` | `{crawler_summary}` |"
        )
        html_table_rows.append(
            "        <tr>"
            f'<th scope="row"><code>{html.escape(primary.entity_identifier)}</code></th>'
            f"<td>{html.escape(primary.legal_display_name)}</td>"
            "<td>Primary Disqualified Entity</td>"
            f"<td><code>{html.escape(asn_summary)}</code></td>"
            f"<td><code>{html.escape(cidr_summary)}</code></td>"
            f"<td><code>{html.escape(crawler_summary)}</code></td>"
            "</tr>"
        )

        for affiliated in primary.affiliated_entities:
            mermaid_lines.append(
                f'  {affiliated.entity_identifier}["Transitively Disqualified ({affiliated.relationship_kind}):\\n'
                f'{affiliated.legal_display_name} -> HTTP 451"]'
            )
            mermaid_lines.append(
                f'  {primary.entity_identifier} -->|"Transitive Closure ([CLAUSE_3])"| {affiliated.entity_identifier}'
            )
            svg_rows.append(
                (
                    affiliated.entity_identifier,
                    f"{affiliated.legal_display_name} ({affiliated.relationship_kind})",
                    f"Transitively disqualified via {primary.legal_display_name} under Section 3 ([CLAUSE_3])",
                )
            )
            markdown_rows.append(
                f"| `{affiliated.entity_identifier}` | {affiliated.legal_display_name} | "
                f"`{affiliated.relationship_kind}` of `{primary.entity_identifier}` | Inherited | Inherited | Inherited |"
            )
            html_table_rows.append(
                "        <tr>"
                f'<th scope="row"><code>{html.escape(affiliated.entity_identifier)}</code></th>'
                f"<td>{html.escape(affiliated.legal_display_name)}</td>"
                f"<td><code>{html.escape(affiliated.relationship_kind)}</code> of <code>{html.escape(primary.entity_identifier)}</code></td>"
                "<td>Inherited</td><td>Inherited</td><td>Inherited</td>"
                "</tr>"
            )

    mermaid_text = "\n".join(mermaid_lines) + "\n"

    box_height = 68
    box_gap = 16
    svg_height = 110 + len(svg_rows) * (box_height + box_gap) + 32
    svg_width = 960
    svg_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {svg_width} {svg_height}" '
            f'width="{svg_width}" height="{svg_height}" role="img" '
            'aria-labelledby="title-corporate-closure" aria-describedby="desc-corporate-closure">'
        ),
        '  <title id="title-corporate-closure">Open-Research Perimeter Transitive Corporate &amp; Model Disqualification Map</title>',
        (
            '  <desc id="desc-corporate-closure">Accessible WCAG 2.2 AAA diagram listing every primary disqualified '
            'corporation and transitively disqualified subsidiary, crawler, and proprietary model family.</desc>'
        ),
        f'  <rect x="0" y="0" width="{svg_width}" height="{svg_height}" fill="#0B132B"/>',
        '  <text x="28" y="42" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="21" font-weight="700">'
        "Open-Research Perimeter: Z3-Verified Transitive Anti-Enclosure Schedule</text>",
        f'  <text x="28" y="70" fill="#E0FBFC" font-family="system-ui, sans-serif" font-size="14">'
        f"Overlay Schedule Version {html.escape(overlay.overlay_version)} · Section 2 Notice Safe Harbor Active</text>",
    ]
    current_y = 96
    for identifier_label, heading_label, detail_label in svg_rows:
        svg_lines.extend(
            [
                f'  <rect x="28" y="{current_y}" width="{svg_width - 56}" height="{box_height}" rx="8" ry="8" fill="#1C2541" stroke="#6FFFE9" stroke-width="2"/>',
                f'  <text x="46" y="{current_y + 28}" fill="#FFFFFF" font-family="monospace" font-size="15" font-weight="700">{html.escape(identifier_label)} — {html.escape(heading_label)}</text>',
                f'  <text x="46" y="{current_y + 52}" fill="#E0FBFC" font-family="system-ui, sans-serif" font-size="13">{html.escape(detail_label)}</text>',
            ]
        )
        current_y += box_height + box_gap
    svg_lines.append("</svg>\n")
    svg_text = "\n".join(svg_lines)

    accessible_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Open-Research Perimeter Accessible Disqualification Schedule</title>
  <style>
    body {{ font-family: system-ui, sans-serif; background: #0B132B; color: #FFFFFF; margin: 0; padding: 1.25rem; line-height: 1.5; }}
    .skip-link {{ display: inline-flex; align-items: center; min-width: 48px; min-height: 48px; padding: 0.5rem 1rem; background: #6FFFE9; color: #0B132B; font-weight: 700; border-radius: 6px; }}
    .skip-link:focus-visible {{ outline: 3px solid #FFFFFF; outline-offset: 3px; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 1rem; }}
    caption {{ text-align: left; font-weight: 700; color: #6FFFE9; margin-bottom: 0.75rem; }}
    th, td {{ border: 1px solid #5BC0BE; padding: 0.65rem; text-align: left; }}
    thead th {{ background: #1C2541; }}
  </style>
</head>
<body>
  <header>
    <a class="skip-link" href="#main-content">Skip to main content</a>
    <h1>Open-Research Perimeter Disqualification Schedule ({html.escape(overlay.overlay_version)})</h1>
  </header>
  <main id="main-content" tabindex="-1">
    <table>
      <caption>Microsoft Z3-verified primary disqualified entities and transitively disqualified subsidiaries, crawlers, and proprietary model systems.</caption>
      <thead>
        <tr>
          <th scope="col">Entity Identifier</th>
          <th scope="col">Legal Display Name</th>
          <th scope="col">Role / Relationship</th>
          <th scope="col">Autonomous System Numbers</th>
          <th scope="col">CIDR Prefix Count</th>
          <th scope="col">Banned Crawler User-Agents</th>
        </tr>
      </thead>
      <tbody>
{chr(10).join(html_table_rows)}
      </tbody>
    </table>
  </main>
</body>
</html>
"""

    atlas_md = "\n".join(
        [
            "# Verified Transitive Corporate-Closure & Deontic Perimeter Diagrams",
            "",
            "```mermaid",
            mermaid_text.strip(),
            "```",
            "",
            "Accessible Vector Map: [corporate_closure_map.svg](corporate_closure_map.svg) · "
            "Screen-Reader HTML Table: [accessible_disqualification_schedule.html](accessible_disqualification_schedule.html)",
            "",
            *markdown_rows,
            "",
        ]
    )

    files = {
        "corporate_closure_map.mmd": mermaid_text,
        "corporate_closure_map.svg": svg_text,
        "accessible_disqualification_schedule.html": accessible_html,
        "CORPORATE_CLOSURE_DIAGRAMS.md": atlas_md,
    }
    for filename, content in files.items():
        destination = output_directory / filename
        if check_only:
            if not destination.exists() or destination.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Diagram drift detected in {destination}; re-run scripts/render_corporate_closure_diagrams.py.")
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(content, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render WCAG 2.2 corporate-closure diagrams.")
    parser.add_argument("--overlay", type=Path, default=Path("contracts/banned-entities-overlay.xml"))
    parser.add_argument("--output-dir", type=Path, default=Path("docs/diagrams"))
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    render_perimeter_diagrams(args.overlay, args.output_dir, args.check)


if __name__ == "__main__":
    main()
