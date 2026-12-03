#!/usr/bin/env python3
"""Write TODO-VERIFY.md: everything in the data that still needs checking.

Usage:  python3 scripts/build_todo.py
The file is private (listed in .gitignore). Re-run it after each round of checks.
"""
from __future__ import annotations

import datetime as dt
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
STALE_AFTER_DAYS = 120


def load(name: str) -> dict:
    with (ROOT / "data" / name).open(encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def main() -> None:
    today = dt.date.today()
    tools = load("tools.yaml")["tools"]
    recipes = load("recipes.yaml").get("recipes", [])
    lines = [f"# To verify (private, generated {today.isoformat()})", "",
             "Re-generate with `python3 scripts/build_todo.py`. Tick items here, "
             "but the real fix is updating `data/tools.yaml` (and the `verified` date).", ""]

    def section(title: str, items: list[str], hint: str = "") -> None:
        lines.append(f"## {title} ({len(items)})\n")
        if hint:
            lines.append(f"{hint}\n")
        lines.extend(items or ["- nothing left 🎉"])
        lines.append("")

    never = [f"- [ ] **{t['name']}** (`{t['id']}`) → {t['pricing_url']}"
             for t in tools if not t.get("verified")]
    old = []
    for t in tools:
        v = t.get("verified")
        if v and (today - dt.date.fromisoformat(str(v))).days > STALE_AFTER_DAYS:
            old.append(f"- [ ] **{t['name']}** (`{t['id']}`), last checked {v} → {t['pricing_url']}")
    section("1. Free-plan limits never verified", never,
            "Open the official pricing page, compare with `free_tier` and `gotchas`, then set `verified`.")
    section(f"2. Limits verified more than {STALE_AFTER_DAYS} days ago", old)

    unclear = [f"- [ ] **{t['name']}** (`{t['id']}`): commercial use marked `unclear` → read the terms"
               for t in tools if str(t.get("commercial")) == "unclear"]
    section("3. Commercial use unclear", unclear)

    unknown = [f"- [ ] **{t['name']}** (`{t['id']}`): search for an official MCP server"
               for t in tools if (t.get("mcp") or {}).get("status") == "unknown"]
    section("4. MCP server not checked yet", unknown,
            "Set `mcp.status` to official, community or none, with `endpoint`/`docs`.")

    def fresh(date) -> bool:
        return bool(date) and (today - dt.date.fromisoformat(str(date))).days <= STALE_AFTER_DAYS

    community = [f"- [ ] **{t['name']}**: {(t['mcp'].get('docs') or '')} (still maintained? last commit?)"
                 for t in tools if (t.get("mcp") or {}).get("status") == "community"
                 and not fresh(t["mcp"].get("reviewed"))]
    section("5. Community MCP servers to review", community,
            f"Set `mcp.reviewed` to today's date once checked (asked again after {STALE_AFTER_DAYS} days).")

    no_price = [f"- [ ] **{t['name']}** (`{t['id']}`): `next_tier` has no price"
                for t in tools if t.get("next_tier") and not t["next_tier"].get("price")]
    no_tier = [f"- [ ] **{t['name']}** (`{t['id']}`): no `next_tier` (paid step unknown)"
               for t in tools if t["role"] == "pick" and t["kind"] in ("saas", "both")
               and t.get("next_tier") is None and "free" not in " ".join(t["free_tier"]).lower()[:40]]
    section("6. Paid tiers to complete", no_price + no_tier,
            "Set `next_tier: false` when the tool has no paid plan.")

    section("7. Recipe cost estimates to sanity-check",
            [f"- [ ] **{r['name']}**: 1k `{r['cost']['1k']}` · 10k `{r['cost']['10k']}` · 100k `{r['cost']['100k']}`"
             for r in recipes if not fresh(r.get("cost_checked"))],
            "Set `cost_checked` on the recipe once the numbers match the `next_tier` prices.")

    section("8. Manual checks before going public", [
        "- [ ] Run the link checker locally or in CI (`lychee`) and fix broken API/MCP doc links",
        "- [ ] Test `self-host/docker-compose.yml` on a real VPS (certificates, first login, backups)",
        "- [ ] Install the skill in Claude Code from the repo and run one full session end to end",
        "- [ ] Upload `skills/launch-kit` as a ZIP in the Claude app and test it there too",
        "- [ ] Enable GitHub Pages (Settings → Pages → Source: GitHub Actions) and open the site",
        "- [ ] Add a social preview image (Settings → General, 1280×640) and repo topics",
        "- [ ] Add at least one real project to `data/showcase.yaml` before launch",
        "- [ ] Re-read every guide once on a phone",
    ])
    out = ROOT / "TODO-VERIFY.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {out.name}")


if __name__ == "__main__":
    main()
