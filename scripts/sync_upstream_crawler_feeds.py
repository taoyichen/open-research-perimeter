#!/usr/bin/env python3
"""
Fetches live published crawler and agentic-browser CIDR feeds (`bots.json` and `.well-known/sail` TOML),
normalizes all IPv4/IPv6 CIDR blocks via Python stdlib `ipaddress`, and updates `contracts/banned-entities-overlay.xml`.
"""

from __future__ import annotations

import argparse
import ipaddress
import json
from pathlib import Path
import subprocess
import tomllib

import lxml.etree as xml_element_tree


OVERLAY_NAMESPACE = "urn:open-research-perimeter:banned-entities-overlay:1.0"
DEFAULT_BOTS_JSON_URL = "https://claude.com/crawling/bots.json"
DEFAULT_SAIL_TOML_URL = "https://claude.com/.well-known/sail"
BASELINE_AS399358_IPV4 = ("160.79.104.0/21",)
BASELINE_AS399358_IPV6 = ("2607:6bc0::/32",)


def fetch_url_text_via_curl(target_url: str) -> str:
    completed = subprocess.run(
        ["curl", "-fsSL", "--max-time", "15", target_url],
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout


def collect_live_enclosure_prefixes(include_sail_agentic_ranges: bool = True) -> tuple[list[str], list[str]]:
    ipv4_networks: set[ipaddress.IPv4Network] = {
        ipaddress.IPv4Network(cidr, strict=False) for cidr in BASELINE_AS399358_IPV4
    }
    ipv6_networks: set[ipaddress.IPv6Network] = {
        ipaddress.IPv6Network(cidr, strict=False) for cidr in BASELINE_AS399358_IPV6
    }

    bots_payload = json.loads(fetch_url_text_via_curl(DEFAULT_BOTS_JSON_URL))
    for entry in bots_payload.get("prefixes", []):
        if entry.get("ipv4Prefix"):
            ipv4_networks.add(ipaddress.IPv4Network(entry["ipv4Prefix"], strict=False))
        if entry.get("ipv6Prefix"):
            ipv6_networks.add(ipaddress.IPv6Network(entry["ipv6Prefix"], strict=False))

    if include_sail_agentic_ranges:
        sail_payload = tomllib.loads(fetch_url_text_via_curl(DEFAULT_SAIL_TOML_URL))
        for prefix_set in sail_payload.get("prefix_sets", []):
            for raw_v4 in prefix_set.get("ipv4_prefixes", []):
                cidr_text = raw_v4 if "/" in raw_v4 else f"{raw_v4}/32"
                ipv4_networks.add(ipaddress.IPv4Network(cidr_text, strict=False))
            for raw_v6 in prefix_set.get("ipv6_prefixes", []):
                cidr_text = raw_v6 if "/" in raw_v6 else f"{raw_v6}/128"
                ipv6_networks.add(ipaddress.IPv6Network(cidr_text, strict=False))

    collapsed_ipv4 = [str(net) for net in ipaddress.collapse_addresses(sorted(ipv4_networks))]
    collapsed_ipv6 = [str(net) for net in ipaddress.collapse_addresses(sorted(ipv6_networks))]
    return collapsed_ipv4, collapsed_ipv6


def update_overlay_xml_prefixes(
    overlay_xml_path: Path,
    entity_identifier: str,
    ipv4_prefixes: list[str],
    ipv6_prefixes: list[str],
) -> None:
    parser = xml_element_tree.XMLParser(remove_blank_text=True)
    tree = xml_element_tree.parse(str(overlay_xml_path), parser)
    root = tree.getroot()
    namespace_map = {"ov": OVERLAY_NAMESPACE}

    matching_entities = root.xpath(
        f"ov:BannedPrimaryEntity[@entityIdentifier='{entity_identifier}']",
        namespaces=namespace_map,
    )
    if not matching_entities:
        raise ValueError(f"Primary entity `{entity_identifier}` not found in {overlay_xml_path}")
    entity_node = matching_entities[0]

    for old_node in entity_node.xpath("ov:Ipv4CidrPrefix | ov:Ipv6CidrPrefix", namespaces=namespace_map):
        entity_node.remove(old_node)

    asn_nodes = entity_node.xpath("ov:AutonomousSystemNumber", namespaces=namespace_map)
    insert_index = (entity_node.index(asn_nodes[-1]) + 1) if asn_nodes else 0

    for offset, cidr in enumerate(ipv4_prefixes):
        element = xml_element_tree.Element(f"{{{OVERLAY_NAMESPACE}}}Ipv4CidrPrefix")
        element.text = cidr
        entity_node.insert(insert_index + offset, element)

    base_v6 = insert_index + len(ipv4_prefixes)
    for offset, cidr in enumerate(ipv6_prefixes):
        element = xml_element_tree.Element(f"{{{OVERLAY_NAMESPACE}}}Ipv6CidrPrefix")
        element.text = cidr
        entity_node.insert(base_v6 + offset, element)

    xml_element_tree.indent(root, space="  ")
    overlay_xml_path.write_bytes(
        xml_element_tree.tostring(root, encoding="utf-8", xml_declaration=True, pretty_print=True)
    )


def main() -> None:
    argument_parser = argparse.ArgumentParser(description="Sync live crawler CIDR feeds into banned-entities-overlay.xml.")
    argument_parser.add_argument(
        "--overlay",
        type=Path,
        default=Path("contracts/banned-entities-overlay.xml"),
        help="Path to banned-entities-overlay.xml.",
    )
    argument_parser.add_argument(
        "--entity-id",
        default="Anthropic_PBC",
        help="Target BannedPrimaryEntity identifier to refresh.",
    )
    arguments = argument_parser.parse_args()
    ipv4_list, ipv6_list = collect_live_enclosure_prefixes(include_sail_agentic_ranges=True)
    update_overlay_xml_prefixes(arguments.overlay, arguments.entity_id, ipv4_list, ipv6_list)
    print(
        json.dumps(
            {
                "updated_overlay": str(arguments.overlay),
                "collapsed_ipv4_prefix_count": len(ipv4_list),
                "collapsed_ipv6_prefix_count": len(ipv6_list),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
