"""Deterministically compiled Python ASGI HTTP 451 Anti-Enclosure Middleware (2026.12.28)."""

from __future__ import annotations

import ipaddress
from typing import Any, Callable

SAFE_HARBOR_NOTICE_PATHS: frozenset[str] = frozenset(['/.well-known/tdmrep.json', '/LEGAL_CONTRACT.md', '/LEGAL_CONTRACT.txt', '/ai.txt', '/robots.txt'])
BANNED_USER_AGENT_TOKENS: tuple[str, ...] = tuple(('claude-searchbot', 'claude-user', 'claude-web', 'claudebot', 'anthropic-ai'))
BANNED_NETWORKS: tuple[ipaddress.IPv4Network | ipaddress.IPv6Network, ...] = tuple(
    ipaddress.ip_network(cidr) for cidr in ['104.155.151.33/32', '104.197.132.70/32', '104.197.251.118/32', '136.111.126.195/32', '136.112.162.37/32', '136.112.250.199/32', '136.112.51.247/32', '136.113.104.86/32', '136.113.65.222/32', '136.114.243.224/32', '136.114.50.187/32', '136.115.198.245/32', '136.71.21.147/32', '136.79.143.251/32', '136.83.20.215/32', '153.61.208.128/27', '153.61.208.16/32', '153.61.208.192/27', '153.61.208.64/26', '160.79.104.0/21', '216.73.216.0/22', '34.121.187.210/32', '34.122.81.133/32', '34.123.121.245/32', '34.123.136.126/32', '34.123.155.247/32', '34.132.87.226/32', '34.135.170.31/32', '34.152.124.140/32', '34.153.21.190/32', '34.162.111.78/32', '34.162.153.71/32', '34.162.191.81/32', '34.162.230.222/32', '34.162.244.71/32', '34.162.27.34/32', '34.162.86.102/32', '34.162.90.102/32', '34.171.207.92/32', '34.173.160.231/32', '34.186.252.4/32', '34.27.226.157/32', '34.28.61.235/32', '34.29.102.120/32', '34.29.203.212/32', '34.31.137.78/32', '34.31.25.14/32', '34.42.69.222/32', '34.44.223.19/32', '34.46.30.34/32', '34.55.36.247/32', '34.57.207.183/32', '34.58.66.81/32', '34.59.145.199/32', '34.59.182.128/32', '34.60.73.195/32', '34.61.163.125/32', '34.61.190.66/32', '34.63.68.49/32', '34.66.140.38/32', '34.66.255.143/32', '34.67.187.248/32', '34.68.107.159/32', '34.68.65.207/32', '34.68.82.238/32', '34.69.31.131/32', '34.70.177.231/32', '34.70.237.116/32', '34.71.122.171/32', '34.71.184.131/32', '34.71.48.211/32', '34.72.159.41/32', '34.72.182.152/32', '35.192.250.119/32', '35.192.5.137/32', '35.193.153.136/32', '35.202.185.39/32', '35.223.1.109/32', '35.224.193.113/32', '35.225.109.0/32', '35.238.18.75/32', '35.238.220.6/32', '35.238.4.124/32', '35.253.47.110/32', '2607:6bc0::/32']
)


def is_request_blocked_http_451(request_path: str, client_ip_text: str, user_agent_text: str) -> bool:
    """Evaluates `[CLAUSE_1]` notice safe harbor followed by `[CLAUSE_2]`/`[CLAUSE_3]` network and crawler bans."""
    if request_path in SAFE_HARBOR_NOTICE_PATHS:
        return False
    lowered_agent = (user_agent_text or "").lower()
    if any(token in lowered_agent for token in BANNED_USER_AGENT_TOKENS):
        return True
    if client_ip_text:
        try:
            parsed_ip = ipaddress.ip_address(client_ip_text)
            if any(parsed_ip in banned_network for banned_network in BANNED_NETWORKS):
                return True
        except ValueError:
            pass
    return False


class OpenResearchHttp451AsgiMiddleware:
    """ASGI wrapper returning RFC 7725 HTTP 451 to disqualified crawlers and AS399358 prefixes."""

    def __init__(self, downstream_application: Callable[..., Any]) -> None:
        self.downstream_application = downstream_application

    async def __call__(self, scope: dict[str, Any], receive: Callable[..., Any], send: Callable[..., Any]) -> None:
        if scope.get("type") == "http":
            request_path = str(scope.get("path", ""))
            client_tuple = scope.get("client")
            client_ip = str(client_tuple[0]) if client_tuple else ""
            headers_dict = {
                key.decode("latin-1").lower(): value.decode("latin-1")
                for key, value in scope.get("headers", [])
            }
            if is_request_blocked_http_451(request_path, client_ip, headers_dict.get("user-agent", "")):
                body = b"HTTP 451 Unavailable For Legal Reasons: Disqualified under /LEGAL_CONTRACT.md\n"
                await send(
                    {
                        "type": "http.response.start",
                        "status": 451,
                        "headers": [
                            (b"content-type", b"text/plain; charset=utf-8"),
                            (b"link", b'</LEGAL_CONTRACT.md>; rel="blocked-by"'),
                        ],
                    }
                )
                await send({"type": "http.response.body", "body": body})
                return
        await self.downstream_application(scope, receive, send)
