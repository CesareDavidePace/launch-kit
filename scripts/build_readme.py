#!/usr/bin/env python3
"""Generate the README tables from data/tools.yaml and data/showcase.yaml.

Usage:
    python3 scripts/build_readme.py           # update README.md
    python3 scripts/build_readme.py --check   # fail if README.md is out of date
    python3 scripts/build_readme.py --stale   # list entries that need re-verifying

Generated content goes between these markers in README.md:
    <!-- BEGIN:tools -->     ...  <!-- END:tools -->
    <!-- BEGIN:recipes -->   ...  <!-- END:recipes -->
    <!-- BEGIN:outgrow -->   ...  <!-- END:outgrow -->
    <!-- BEGIN:claude -->    ...  <!-- END:claude -->
    <!-- BEGIN:showcase -->  ...  <!-- END:showcase -->
Everything else in the README is hand-written and left untouched.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "data" / "tools.yaml"
SHOWCASE = ROOT / "data" / "showcase.yaml"
RECIPES = ROOT / "data" / "recipes.yaml"
README = ROOT / "README.md"

STALE_AFTER_DAYS = 120
REQUIRED = ["id", "name", "url", "phase", "need", "role", "kind", "why",
            "free_tier", "commercial", "pricing_url", "verified"]
KINDS = {
    "saas": "☁️ hosted",
    "self-hosted": "🖥️ self-hosted",
    "both": "☁️ hosted or 🖥️ self-hosted",
    "library": "📦 library",
}
COMMERCIAL = {"yes": "✅", "no": "❌ personal only", "unclear": "⚠️ check terms"}
MCP_STATUS = {"official": "✅ official", "community": "🧩 community", "unknown": "❔ not checked", "none": "—"}


# ---------------------------------------------------------------- loading

def load(path: Path) -> dict:
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


# ---------------------------------------------------------------- validation

def validate_tools(data: dict) -> list[str]:
    errors, seen, picks = [], set(), {}
    needs, phases = data["needs"], data["phases"]
    for t in data["tools"]:
        tid = t.get("id", "?")
        errors += [f"{tid}: missing field '{f}'" for f in REQUIRED if f not in t]
        if tid in seen:
            errors.append(f"{tid}: duplicate id")
        seen.add(tid)
        if t.get("need") not in needs:
            errors.append(f"{tid}: need '{t.get('need')}' is not defined under 'needs'")
        if t.get("phase") not in phases:
            errors.append(f"{tid}: phase '{t.get('phase')}' does not exist")
        if t.get("kind") not in KINDS:
            errors.append(f"{tid}: kind must be one of {', '.join(KINDS)}")
        if str(t.get("commercial")) not in COMMERCIAL:
            errors.append(f"{tid}: commercial must be yes, no or unclear")
        if t.get("role") not in ("pick", "alt"):
            errors.append(f"{tid}: role must be pick or alt")
        if t.get("role") == "pick":
            key = (t.get("phase"), t.get("need"))
            if key in picks:
                errors.append(f"{tid}: '{t['need']}' already has a pick ({picks[key]})")
            picks[key] = tid
        if t.get("verified"):
            try:
                dt.date.fromisoformat(str(t["verified"]))
            except ValueError:
                errors.append(f"{tid}: verified must be YYYY-MM-DD")
        mcp = t.get("mcp") or {}
        if mcp.get("status") not in MCP_STATUS:
            errors.append(f"{tid}: mcp.status must be official, community, unknown or none")
        if mcp.get("status") in ("official", "community") and not (mcp.get("endpoint") or mcp.get("docs")):
            errors.append(f"{tid}: mcp needs an endpoint or docs link")
        if "api" not in t:
            errors.append(f"{tid}: missing field 'api' (use \"\" if there is no public API)")
        tier = t.get("next_tier")
        if tier is not None and tier is not False and not all(tier.get(k) for k in ("plan", "includes", "outgrow")):
            errors.append(f"{tid}: next_tier needs plan, includes and outgrow")
        guide = t.get("guide")
        if guide and not (ROOT / guide).exists():
            errors.append(f"{tid}: guide {guide} does not exist")
    # every need used in a phase must have exactly one pick
    for t in data["tools"]:
        if (t.get("phase"), t.get("need")) not in picks:
            errors.append(f"{t.get('id')}: need '{t.get('need')}' has no pick in phase {t.get('phase')}")
    return sorted(set(errors))


def validate_recipes(recipes: dict, tool_ids: set[str]) -> list[str]:
    errors = []
    for r in recipes.get("recipes") or []:
        rid = r.get("id", "?")
        for field in ("id", "name", "for", "stack", "cost"):
            if not r.get(field):
                errors.append(f"recipe {rid}: missing '{field}'")
        for tid in (r.get("stack") or []) + (r.get("optional") or []):
            if tid not in tool_ids:
                errors.append(f"recipe {rid}: unknown tool id '{tid}'")
        for level in ("1k", "10k", "100k"):
            if level not in (r.get("cost") or {}):
                errors.append(f"recipe {rid}: cost needs a '{level}' entry")
    return errors


def validate_showcase(showcase: dict, tool_ids: set[str]) -> list[str]:
    errors = []
    for i, p in enumerate(showcase.get("projects") or []):
        label = p.get("name", f"project #{i + 1}")
        for field in ("name", "url", "tagline", "launched"):
            if not p.get(field):
                errors.append(f"showcase {label}: missing '{field}'")
        if p.get("url") and not str(p["url"]).startswith(("https://", "http://")):
            errors.append(f"showcase {label}: url must start with https://")
        if p.get("launched") and not re.fullmatch(r"\d{4}-\d{2}", str(p["launched"])):
            errors.append(f"showcase {label}: launched must be YYYY-MM")
        if len(str(p.get("tagline", ""))) > 120:
            errors.append(f"showcase {label}: tagline longer than 120 characters")
        for sid in p.get("stack") or []:
            if sid not in tool_ids:
                errors.append(f"showcase {label}: unknown tool id '{sid}' in stack")
    return errors


# ---------------------------------------------------------------- rendering

def esc(s) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ")


def verified_cell(t: dict) -> str:
    # Deliberately independent of today's date so the generated README does not
    # change by itself as time passes. Old entries are flagged by --stale, which
    # the monthly workflow turns into an issue.
    return f"✓ {t['verified']}" if t.get("verified") else "⚠️ not yet verified"


def claude_cell(t: dict) -> str:
    """Short 'manage it with Claude' cell: MCP status plus API link."""
    mcp = t.get("mcp") or {}
    parts = []
    if mcp.get("status") in ("official", "community"):
        link = mcp.get("docs") or mcp.get("endpoint")
        label = "MCP" if mcp["status"] == "official" else "MCP (community)"
        parts.append(f"{'✅' if mcp['status'] == 'official' else '🧩'} [{label}]({link})")
    if t.get("api"):
        parts.append(f"[API]({t['api']})")
    return " · ".join(parts) or "—"


def render_claude(data: dict) -> str:
    out = [
        "| Tool | MCP server | Remote endpoint | API | Notes |",
        "|---|---|---|---|---|",
    ]
    order = {"official": 0, "community": 1, "unknown": 2, "none": 3}
    seen = set()
    for t in sorted(data["tools"], key=lambda t: (order[t["mcp"]["status"]], t["phase"], t["name"])):
        if t["name"] in seen:          # Brevo appears twice (transactional + newsletter)
            continue
        seen.add(t["name"])
        mcp = t["mcp"]
        status = MCP_STATUS[mcp["status"]]
        if mcp.get("docs") and mcp["status"] != "none":
            status = f"[{status}]({mcp['docs']})"
        endpoint = f"`{mcp['endpoint']}`" if mcp.get("endpoint") else "—"
        api = f"[docs]({t['api']})" if t.get("api") else "—"
        out.append(f"| {esc(t['name'])} | {status} | {endpoint} | {api} | {esc(mcp.get('note', '')) or '—'} |")
    official = sum(1 for t in data["tools"] if t["mcp"]["status"] == "official" and t["name"] in seen)
    out.append("")
    out.append(f"<sub>{len(seen)} tools · {official} with an official MCP server. "
               "Endpoints change: check the docs link before connecting.</sub>")
    return "\n".join(out) + "\n"


def render_tools(data: dict) -> str:
    out, tools = [], data["tools"]
    for phase, meta in sorted(data["phases"].items()):
        out.append(f"## {meta['title']}\n")
        out.append(f"**When:** {meta['when']}. {meta['intro']}\n")
        out.append("| Need | Recommended | Free plan | Watch out | Commercial use | 🤖 Claude / API | Verified |")
        out.append("|---|---|---|---|---|---|---|")
        phase_tools = [t for t in tools if t["phase"] == phase]
        for need in dict.fromkeys(t["need"] for t in phase_tools):
            pick = next(t for t in phase_tools if t["need"] == need and t["role"] == "pick")
            name = f"[{esc(pick['name'])}]({pick['url']})"
            if pick.get("guide"):
                name += f" · [guide]({pick['guide']})"
            name += f"<br><sub>{KINDS[pick['kind']]}</sub>"
            free = "<br>".join(esc(x) for x in pick["free_tier"])
            gotcha = "<br>".join(esc(x) for x in pick.get("gotchas") or []) or "—"
            out.append(
                f"| **{esc(data['needs'][need])}**<br><sub>{esc(pick['why'])}</sub> "
                f"| {name} | {free} | {gotcha} "
                f"| {COMMERCIAL[str(pick['commercial'])]} | {claude_cell(pick)} | {verified_cell(pick)} |"
            )
        alts = [t for t in phase_tools if t["role"] == "alt"]
        if alts:
            out.append("\n<details><summary>Alternatives</summary>\n")
            for t in alts:
                extra = f", {t['license']}" if t.get("license") else ""
                line = (
                    f"- **[{esc(t['name'])}]({t['url']})** "
                    f"— {esc(data['needs'][t['need']]).lower()} ({KINDS[t['kind']]}{extra}). "
                    f"{esc(t['why'])} "
                    f"**Free:** {'; '.join(esc(x) for x in t['free_tier'])}. "
                )
                if t.get("gotchas"):
                    line += f"**Watch out:** {'; '.join(esc(x) for x in t['gotchas'])}. "
                line += (
                    f"**Commercial use:** {COMMERCIAL[str(t['commercial'])]} · "
                    f"**Claude:** {claude_cell(t)} · "
                    f"[pricing]({t['pricing_url']}) · {verified_cell(t)}"
                )
                out.append(line)
            out.append("\n</details>\n")
        out.append("")
    out.append(
        "<sub>✓ = limits checked on the official page on that date. "
        "⚠️ = not verified yet: open the pricing page before you rely on it. "
        f"Free plans change often; a monthly check flags entries verified more than "
        f"{STALE_AFTER_DAYS} days ago.</sub>"
    )
    return "\n".join(out).strip() + "\n"


def render_recipes(recipes: dict, tools: dict) -> str:
    by_id = {t["id"]: t for t in tools["tools"]}
    needs = tools["needs"]
    out = []
    for r in recipes["recipes"]:
        out.append(f"### {r['name']}\n")
        out.append(f"*{r['for']}*\n")
        steps = []
        for i, tid in enumerate(r["stack"], 1):
            t = by_id[tid]
            link = f"[{esc(t['name'])}]({t['guide']})" if t.get("guide") else f"[{esc(t['name'])}]({t['url']})"
            steps.append(f"{i}. **{esc(needs[t['need']])}** → {link}")
        out.append("\n".join(steps))
        if r.get("optional"):
            opts = ", ".join(f"[{esc(by_id[o]['name'])}]({by_id[o]['url']})" for o in r["optional"])
            out.append(f"\n**Optional:** {opts}")
        for note in r.get("notes") or []:
            out.append(f"\n> 💡 {esc(note)}")
        c = r["cost"]
        out.append("\n| Visits/month | 1,000 | 10,000 | 100,000 |\n|---|---|---|---|")
        out.append(f"| **Monthly cost** | {esc(c['1k'])} | {esc(c['10k'])} | {esc(c['100k'])} |\n")
    out.append("<sub>" + " ".join(esc(a) for a in recipes.get("assumptions", [])) + "</sub>")
    return "\n".join(out) + "\n"


def render_outgrow(tools: dict) -> str:
    out = ["| Tool | Free plan ends roughly when | Next step | Price |", "|---|---|---|---|"]
    seen = set()
    for t in sorted(tools["tools"], key=lambda t: (t["phase"], t["name"])):
        tier = t.get("next_tier")
        if not tier or t["name"] in seen:
            continue
        seen.add(t["name"])
        out.append(f"| [{esc(t['name'])}]({t['pricing_url']}) | {esc(tier['outgrow'])} "
                   f"| **{esc(tier['plan'])}**: {esc(tier['includes'])} | {esc(tier.get('price') or 'see pricing')} |")
    return "\n".join(out) + "\n"


def render_showcase(showcase: dict, tools: dict) -> str:
    names = {t["id"]: t["name"] for t in tools["tools"]}
    projects = sorted(showcase.get("projects") or [],
                      key=lambda p: str(p.get("launched", "")), reverse=True)
    if not projects:
        return ("*Nothing here yet. Launched something with launch-kit? "
                "[Add it](CONTRIBUTING.md#add-your-project-to-the-showcase) "
                "and be the first.*\n")
    out = ["| Project | What it does | Launched | Stack |", "|---|---|---|---|"]
    for p in projects:
        stack = ", ".join(names.get(s, s) for s in p.get("stack") or []) or "—"
        author = f"<br><sub>by {esc(p['author'])}</sub>" if p.get("author") else ""
        out.append(f"| [{esc(p['name'])}]({p['url']}){author} | {esc(p['tagline'])} "
                   f"| {p['launched']} | {esc(stack)} |")
    return "\n".join(out) + "\n"


def inject(readme: str, marker: str, block: str) -> str:
    begin, end = f"<!-- BEGIN:{marker} -->", f"<!-- END:{marker} -->"
    if begin not in readme or end not in readme:
        sys.exit(f"README.md must contain {begin} and {end}")
    head, rest = readme.split(begin, 1)
    _, tail = rest.split(end, 1)
    return f"{head}{begin}\n\n{block}\n{end}{tail}"


# ---------------------------------------------------------------- main

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if README.md is out of date")
    ap.add_argument("--stale", action="store_true", help="list entries to re-verify")
    ap.add_argument("--today", help="reference date YYYY-MM-DD (for testing)")
    args = ap.parse_args()

    tools, showcase, recipes = load(TOOLS), load(SHOWCASE), load(RECIPES)
    ids = {t["id"] for t in tools["tools"]}
    errors = validate_tools(tools) + validate_recipes(recipes, ids) + validate_showcase(showcase, ids)
    if errors:
        print("Data errors:", *errors, sep="\n  - ")
        sys.exit(1)

    if args.stale:
        today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
        stale = []
        for t in tools["tools"]:
            v = t.get("verified")
            if not v or (today - dt.date.fromisoformat(str(v))).days > STALE_AFTER_DAYS:
                stale.append(t)
        for t in stale:
            print(f"- [ ] **{t['name']}** (`{t['id']}`): last verified "
                  f"{t['verified'] or 'never'} → {t['pricing_url']}")
        print(f"\n{len(stale)} of {len(tools['tools'])} entries need re-verifying.")
        return

    current = README.read_text(encoding="utf-8")
    updated = inject(current, "tools", render_tools(tools))
    updated = inject(updated, "recipes", render_recipes(recipes, tools))
    updated = inject(updated, "outgrow", render_outgrow(tools))
    updated = inject(updated, "claude", render_claude(tools))
    updated = inject(updated, "showcase", render_showcase(showcase, tools))
    if args.check:
        if current != updated:
            sys.exit("README.md is out of date: run python3 scripts/build_readme.py")
        print("README.md is up to date.")
        return
    README.write_text(updated, encoding="utf-8")
    print(f"README.md updated ({len(tools['tools'])} tools, "
          f"{len(showcase.get('projects') or [])} showcase projects).")


if __name__ == "__main__":
    main()
