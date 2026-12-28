#!/usr/bin/env python3
"""Rewrite the "By the Numbers" block from the LIVE oracle + chain.

Runs in GitHub Actions daily. Every dynamic figure is derived at run time —
a hand-typed number rots into a false claim (this repo's README carried a
superseded contract as "the" oracle for a month; never again). On ANY fetch
failure the script leaves the README untouched and exits 0: stale-but-honest
beats fresh-but-wrong, and yesterday's numbers carry yesterday's date stamp.
Static lines (tooling counts, test counts) stay static on purpose.
"""
import json
import re
import sys
import urllib.request
from datetime import date

UA = {"User-Agent": "sailorpepe-profile-refresh/1.0"}


def get_json(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    return json.load(urllib.request.urlopen(req, timeout=timeout))


def eth_call(sel, to):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "eth_call",
                       "params": [{"to": to, "data": sel}, "latest"]}).encode()
    req = urllib.request.Request("https://mainnet.base.org", data=body,
                                 headers={"Content-Type": "application/json", **UA})
    return json.load(urllib.request.urlopen(req, timeout=30))["result"]


def mcp_tool_count(url="https://mcp.the-undesirables.com"):
    """Live hosted tool count via the MCP initialize -> tools/list handshake.

    This was a static literal and rotted twice (23 -> 27 -> 25 as tools were
    added and the retired grading tools were pulled). It needs a session id,
    which is the only reason it was ever hand-typed. Returns None on any
    failure so the caller can leave the old line alone.
    """
    try:
        body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                           "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                                      "clientInfo": {"name": "sailorpepe-profile-refresh", "version": "1.0"}}}).encode()
        req = urllib.request.Request(url, data=body, headers={
            **UA, "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream"})
        with urllib.request.urlopen(req, timeout=30) as r:
            sid = r.headers.get("mcp-session-id")
        if not sid:
            return None
        body = json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}).encode()
        req = urllib.request.Request(url, data=body, headers={
            **UA, "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream", "mcp-session-id": sid})
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read().decode()
        m = re.search(r"\{.*\}", raw, re.S)
        return len(json.loads(m.group(0))["result"]["tools"])
    except Exception:
        return None


def last_tool_count(readme):
    """The tool count already in the README, for days when the live check fails. Never a guess."""
    m = re.search(r"^(\d+)\s+MCP oracle tools", readme, re.M)
    return int(m.group(1)) if m else None


def main():
    readme = open("README.md").read()
    root = get_json("https://oracle.the-undesirables.com/")
    sr = get_json("https://oracle.the-undesirables.com/api/v1/soul-rating")

    catalog = root["total_products"]
    endpoints = root["total_endpoints"]
    free, paid = root["free_endpoints"], root["paid_endpoints"]
    susp = root.get("suspended_endpoints") or 0
    susp_txt = f", {susp} suspended while the USD panel is frozen" if susp else ""
    # "0 paid" is true but reads like an omission. The oracle says WHY.
    ppc = root.get("pay_per_call") or {}
    if ppc.get("status") == "paused":
        since = f" since {ppc['since']}" if ppc.get("since") else ""
        mix_txt = f"all {free} free — pay-per-call paused{since}{susp_txt}"
    else:
        mix_txt = f"{free} free, {paid} paid{susp_txt}"
    tools = mcp_tool_count() or last_tool_count(readme)
    proof_n = int(eth_call("0x9b9d326d", "0xE49104b3d540CBA4BFFe3B73bc06e910A3A7da4e"), 16)
    rated = len(sr.get("rated") or [])
    lock_n = (sr.get("latest_lock") or {}).get("n_predictions")
    sealed = (sr.get("sealed_souls") or {}).get("count")
    prices = get_json("https://oracle.the-undesirables.com/health").get("total_prices")
    # Panel freshness comes from the oracle itself (root -> "panels"), never
    # hard-coded here. The USD feed froze on 2026-09-07 while several surfaces
    # went on advertising "daily", which is exactly what this avoids repeating.
    if not tools:
        print("no tool count, neither live nor in the README — leaving README untouched")
        return
    panels = root.get("panels") or {}
    usd = panels.get("usd") or {}
    jp = panels.get("japanese") or {}
    usd_state = "refreshing daily" if usd.get("refreshing") else \
                f"USD frozen at {usd.get('as_of', 'its last good date')}"
    jp_cards = jp.get("cards") or 0
    jp_two = jp.get("two_sided") or 0
    if not jp_cards:
        print("japanese panel figures came back empty — leaving README untouched")
        return

    if not all([catalog, prices, endpoints, proof_n, rated, lock_n, sealed]):
        print("a live figure came back empty — leaving README untouched")
        return

    rows = [
        (f"{catalog:,}", "Products indexed across 25+ TCG games"),
        (f"{prices:,}", f"Price history data points ({usd_state})"),
        (f"{proof_n:,}", f"Products in the Merkle proof tree ({usd_state}, roots on Base + LiteForge)"),
        (f"{jp_cards:,}", "Japanese-print cards priced daily across 24 games"),
        (f"{jp_two:,}", "of those carrying BOTH an ask and a dealer buyback bid"),
        (f"{lock_n:,}", "Predictions locked in the latest weekly soul cohort (whole 4,444-soul family)"),
        (f"{rated * 3:,}", "Calls graded per weekly cohort into write-once on-chain results roots"),
        (f"{rated:,}", "Souls competing on the public leaderboard"),
        (f"{sealed:,}", "Sealed souls making the same calls, records hidden until mint"),
        ("50", f"Blue-chip cards on the TWAP feed ({usd_state}; the updater skips rather than re-push stale prices)"),
        (f"{endpoints}", f"API endpoints listed ({mix_txt})"),
        (f"{tools}", "MCP oracle tools (hosted endpoint + stdio package)"),
        ("26", "AI agent skills in the ElizaOS plugin, 9 of them with live data"),
        ("4,444", "NFTs generated (ERC-721)"),
        ("196", "Solidity test cases passing"),
    ]
    lines = "\n".join(f"{n:<13}{text}" for n, text in rows)
    block = f"""<!-- numbers:start -->
```
{lines}
```
<sub>auto-refreshed daily from the live oracle · last refresh {date.today().isoformat()}</sub>
<!-- numbers:end -->"""

    new, found = re.subn(r"<!-- numbers:start -->.*?<!-- numbers:end -->", lambda _: block,
                         readme, count=1, flags=re.S)
    if not found:
        print("the numbers:start / numbers:end markers are missing from README.md — nothing was updated")
        sys.exit(1)
    if new == readme:
        print("no change")
        return
    open("README.md", "w").write(new)
    print("numbers refreshed")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"refresh skipped ({e}) — README left untouched")
        sys.exit(0)
