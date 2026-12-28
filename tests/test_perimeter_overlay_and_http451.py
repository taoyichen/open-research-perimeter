"""End-to-end Deontic Z3 verification, adopter customization, and HTTP 451 safe-harbor runtime tests."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import pytest

from open_contract_verifier import (
    ClosedContractViolationError,
    verify_and_compile_deontic_legal_perimeter,
)


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
CORE_CONTRACT_PATH = REPOSITORY_ROOT / "contracts" / "core-contract.smt2"
OVERLAY_PATH = REPOSITORY_ROOT / "contracts" / "banned-entities-overlay.xml"


def _load_compiled_asgi_module():
    module_path = REPOSITORY_ROOT / "firewalls" / "python_asgi_perimeter.py"
    spec = importlib.util.spec_from_file_location("python_asgi_perimeter", module_path)
    assert spec is not None and spec.loader is not None
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


def test_committed_perimeter_passes_z3_and_zero_drift_check() -> None:
    report = verify_and_compile_deontic_legal_perimeter(
        CORE_CONTRACT_PATH,
        OVERLAY_PATH,
        output_directory=REPOSITORY_ROOT,
        check_existing_outputs=True,
    )
    assert report["L0_open_researcher_safe_harbor_witness"] == "SAT"
    assert all(status == "PROVEN_UNSAT" for status in report["proven_deontic_theorems"].values())
    assert all(report["L7_clause_necessity_zero_dead_clauses"].values())
    assert "Anthropic_PBC" in report["L6_verified_disqualified_overlay_entities"]
    assert "Bun_OvenSh" in report["L6_verified_disqualified_overlay_entities"]


def test_http_451_firewall_blocks_as399358_and_bots_json_while_preserving_notice_safe_harbor() -> None:
    asgi_perimeter = _load_compiled_asgi_module()

    # 1. Substantive paths return HTTP 451 (`True`) for AS399358, bots.json CIDRs, and banned crawler User-Agents
    assert asgi_perimeter.is_request_blocked_http_451("/api/repositories", "160.79.104.25", "Mozilla/5.0") is True
    assert asgi_perimeter.is_request_blocked_http_451("/src/main.py", "216.73.216.42", "Mozilla/5.0") is True
    assert asgi_perimeter.is_request_blocked_http_451("/", "198.51.100.10", "Mozilla/5.0 (compatible; ClaudeBot/1.0)") is True

    # 2. Section 2 Legal Notice Safe Harbor (`[CLAUSE_1]`): even banned ASNs/crawlers CAN read notice files!
    for notice_path in ("/LEGAL_CONTRACT.md", "/LEGAL_CONTRACT.txt", "/robots.txt", "/ai.txt", "/.well-known/tdmrep.json"):
        assert (
            asgi_perimeter.is_request_blocked_http_451(
                notice_path,
                "160.79.104.25",
                "Mozilla/5.0 (compatible; ClaudeBot/1.0)",
            )
            is False
        )

    # 3. Open human researchers and open self-hosted models pass freely on all paths
    assert (
        asgi_perimeter.is_request_blocked_http_451(
            "/src/main.py",
            "198.51.100.77",
            "Gemma4-SelfHosted-OpenResearch-Agent/1.0",
        )
        is False
    )


def test_adopter_three_line_subsidiary_extension_and_contradiction_guard(tmp_path: Path) -> None:
    base_xml = OVERLAY_PATH.read_text(encoding="utf-8")

    # Adopter adds a newly acquired subsidiary + an additional closed lab -> passes Z3 cleanly
    extended_xml = base_xml.replace(
        "</BannedPrimaryEntity>",
        '  <AcquiredOrAffiliatedEntity entityIdentifier="AcquiredCompilerSub_2027" '
        'legalDisplayName="Acquired Compiler Subsidiary 2027" '
        'relationshipKind="acquired_subsidiary"/>\n  </BannedPrimaryEntity>',
    )
    extended_path = tmp_path / "extended.xml"
    extended_path.write_text(extended_xml, encoding="utf-8")
    out_dir = tmp_path / "out"
    result = verify_and_compile_deontic_legal_perimeter(CORE_CONTRACT_PATH, extended_path, output_directory=out_dir)
    assert "AcquiredCompilerSub_2027" in result["L6_verified_disqualified_overlay_entities"]

    # Adopter accidentally introduces a contradictory partner exemption -> Z3 halts compilation immediately!
    broken_xml = base_xml.replace(
        "</BannedEntitiesOverlay>",
        '  <CustomDeonticSmtlib2Assertion assertionIdentifier="ContradictoryExemption">'
        "(assert (deontic_permitted Bun_OvenSh ConductExecuteOrModify))"
        "</CustomDeonticSmtlib2Assertion>\n</BannedEntitiesOverlay>",
    )
    broken_path = tmp_path / "broken.xml"
    broken_path.write_text(broken_xml, encoding="utf-8")
    with pytest.raises(ClosedContractViolationError):
        verify_and_compile_deontic_legal_perimeter(CORE_CONTRACT_PATH, broken_path)
