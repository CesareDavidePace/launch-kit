#!/usr/bin/env python3
"""Build the static launch-kit website from data/*.yaml.

Usage:
    python3 scripts/build_site.py            # writes _site/index.html
    python3 scripts/build_site.py --out dir  # custom output folder

The page is a single self-contained HTML file: the data is embedded as JSON
and filtered in the browser. No framework, no build step beyond this script.
"""
from __future__ import annotations

import argparse
import html
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
EU = {"austria", "belgium", "bulgaria", "croatia", "cyprus", "czechia", "denmark", "estonia",
      "finland", "france", "germany", "greece", "hungary", "ireland", "italy", "latvia",
      "lithuania", "luxembourg", "malta", "netherlands", "poland", "portugal", "romania",
      "slovakia", "slovenia", "spain", "sweden"}


def load(name: str) -> dict:
    with (ROOT / "data" / name).open(encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def payload() -> dict:
    tools, recipes, showcase = load("tools.yaml"), load("recipes.yaml"), load("showcase.yaml")
    rows = []
    for t in tools["tools"]:
        hq = (t.get("hq") or "").lower()
        rows.append({
            "id": t["id"], "name": t["name"], "url": t["url"], "phase": t["phase"],
            "need": tools["needs"][t["need"]], "role": t["role"], "kind": t["kind"],
            "why": t["why"], "free": t["free_tier"], "gotchas": t.get("gotchas") or [],
            "commercial": str(t["commercial"]), "hq": t.get("hq") or "",
            "eu": any(c in hq for c in EU),
            "selfhost": t["kind"] in ("self-hosted", "both", "library"),
            "license": t.get("license") or "", "pricing": t["pricing_url"],
            "verified": str(t.get("verified") or ""), "next": t.get("next_tier"),
            "mcp": t.get("mcp") or {"status": "none"}, "api": t.get("api") or "",
            "guide": t.get("guide") or "",
        })
    return {"phases": {str(k): v for k, v in tools["phases"].items()}, "tools": rows,
            "recipes": recipes.get("recipes", []), "assumptions": recipes.get("assumptions", []),
            "showcase": showcase.get("projects") or []}


TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>launch-kit · free tools to launch online</title>
<meta name="description" content="Free tools to launch a website or online service, with verified limits, gotchas, costs at scale and MCP support.">
<script defer src="https://cloud.umami.is/script.js" data-website-id="ba8ba987-68c1-43ad-bab0-3bedbd4d4bba" data-domains="cesaredavidepace.github.io"></script>
<style>
:root{--bg:#fafaf7;--fg:#1b1b18;--muted:#6b6b63;--line:#e4e3dc;--card:#fff;--accent:#0b7285;--accent-soft:#e3f2f4;--warn:#9a5b00;--warn-soft:#fff4e0;--ok:#2b7a3d}
@media (prefers-color-scheme:dark){:root{--bg:#141413;--fg:#ecebe4;--muted:#a3a299;--line:#2c2c29;--card:#1c1c1a;--accent:#5fc4d4;--accent-soft:#16343a;--warn:#f0b35a;--warn-soft:#3a2a12;--ok:#7fd18f}}
*{box-sizing:border-box}body{margin:0;font:15px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif;background:var(--bg);color:var(--fg)}
a{color:var(--accent)}header{max-width:1100px;margin:0 auto;padding:40px 20px 8px}
h1{font-size:34px;margin:0 0 6px;letter-spacing:-.02em}header p{color:var(--muted);margin:0;max-width:680px}
.wrap{max-width:1100px;margin:0 auto;padding:0 20px 60px}
.controls{position:sticky;top:0;z-index:5;background:var(--bg);padding:16px 0 12px;border-bottom:1px solid var(--line);display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.controls input[type=search],.controls select{font:inherit;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--fg)}
.controls input[type=search]{flex:1 1 220px}
@media (max-width:700px){.controls{position:static}}
.chip{display:inline-flex;gap:6px;align-items:center;padding:6px 10px;border:1px solid var(--line);border-radius:999px;background:var(--card);cursor:pointer;user-select:none;font-size:13px}
.chip input{accent-color:var(--accent)}
.count{color:var(--muted);font-size:13px;margin:14px 0}
.recipe{background:var(--accent-soft);border-radius:12px;padding:14px 16px;margin:14px 0;display:none}
.recipe table{border-collapse:collapse;margin-top:8px;font-size:13px}.recipe td,.recipe th{padding:4px 10px 4px 0;text-align:left;vertical-align:top}
h2{font-size:20px;margin:28px 0 4px}.phase-intro{color:var(--muted);margin:0 0 12px;font-size:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:14px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;display:flex;flex-direction:column;gap:8px}
.card.alt{opacity:.92}.top{display:flex;justify-content:space-between;gap:8px;align-items:baseline}
.card h3{margin:0;font-size:17px}.need{font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:var(--muted)}
.why{margin:0}.badges{display:flex;flex-wrap:wrap;gap:6px}
.b{font-size:12px;padding:2px 8px;border-radius:999px;border:1px solid var(--line);white-space:nowrap}
.b.pick{background:var(--accent);color:#fff;border-color:var(--accent)}.b.warn{background:var(--warn-soft);color:var(--warn);border-color:transparent}
.b.ok{color:var(--ok)}
ul{margin:0;padding-left:18px}li{margin:2px 0}
.label{font-size:12px;font-weight:600;color:var(--muted);margin-top:4px}
.gotchas li{color:var(--warn)}
.next{font-size:13px;background:var(--bg);border-radius:8px;padding:8px 10px}
.links{display:flex;flex-wrap:wrap;gap:10px;font-size:13px;margin-top:auto;padding-top:6px;border-top:1px solid var(--line)}
footer{color:var(--muted);font-size:13px;margin-top:40px}
.empty{color:var(--muted);padding:30px 0}
</style>
</head>
<body>
<header>
  <h1>🚀 launch-kit</h1>
  <p>Free tools to launch a website or online service, in the order you need them: verified limits, the gotchas, what it costs when you grow, and whether Claude can manage it for you.</p>
</header>
<div class="wrap">
  <div class="controls">
    <input type="search" id="q" placeholder="Search tools, needs, limits…" aria-label="Search">
    <select id="recipe" aria-label="Recipe"><option value="">All tools</option></select>
    <select id="phase" aria-label="Phase"><option value="">All phases</option></select>
    <label class="chip"><input type="checkbox" id="f-commercial"> Commercial use OK</label>
    <label class="chip"><input type="checkbox" id="f-eu"> EU-based or self-hostable</label>
    <label class="chip"><input type="checkbox" id="f-mcp"> Official MCP</label>
    <label class="chip"><input type="checkbox" id="f-self"> Open source / self-host</label>
    <label class="chip"><input type="checkbox" id="f-verified"> Verified limits</label>
    <label class="chip"><input type="checkbox" id="f-picks"> Picks only</label>
  </div>
  <div class="recipe" id="recipe-box"></div>
  <div class="count" id="count"></div>
  <main id="list"></main>
  <footer>
    Data from <a href="__REPO__">the launch-kit repository</a> · generated __DATE__ ·
    Free plans change often: always open the pricing page before you rely on a limit.
  </footer>
</div>
<script id="data" type="application/json">__DATA__</script>
<script>
const D = JSON.parse(document.getElementById('data').textContent);
const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const KIND = {'saas':'hosted','self-hosted':'self-hosted','both':'hosted or self-hosted','library':'library'};

for (const r of D.recipes) $('recipe').insertAdjacentHTML('beforeend', `<option value="${esc(r.id)}">${esc(r.name)}</option>`);
for (const [k, p] of Object.entries(D.phases)) $('phase').insertAdjacentHTML('beforeend', `<option value="${k}">${esc(p.title)}</option>`);

const params = new URLSearchParams(location.search);
for (const id of ['q','recipe','phase']) if (params.get(id)) $(id).value = params.get(id);

function card(t, inRecipe) {
  const b = [];
  b.push(`<span class="b ${t.role === 'pick' ? 'pick' : ''}">${t.role === 'pick' ? 'Recommended' : 'Alternative'}</span>`);
  b.push(`<span class="b">${KIND[t.kind]}</span>`);
  if (t.commercial === 'no') b.push('<span class="b warn">personal use only</span>');
  if (t.commercial === 'unclear') b.push('<span class="b warn">check commercial terms</span>');
  if (t.eu) b.push('<span class="b">🇪🇺 ' + esc(t.hq) + '</span>');
  if (t.mcp.status === 'official') b.push('<span class="b ok">🤖 official MCP</span>');
  if (t.mcp.status === 'community') b.push('<span class="b">🧩 community MCP</span>');
  if (t.license) b.push(`<span class="b">${esc(t.license)}</span>`);
  const next = t.next ? `<div class="next"><b>When you outgrow it:</b> ${esc(t.next.outgrow)}.<br><b>${esc(t.next.plan)}</b>${t.next.price ? ' · ' + esc(t.next.price) : ''}: ${esc(t.next.includes)}</div>` : '';
  const links = [`<a href="${esc(t.url)}" rel="noopener">Website</a>`, `<a href="${esc(t.pricing)}" rel="noopener">Pricing</a>`];
  if (t.guide) links.push(`<a href="__REPO__/blob/main/${esc(t.guide)}" rel="noopener">Setup guide</a>`);
  if (t.mcp.docs || t.mcp.endpoint) links.push(`<a href="${esc(t.mcp.docs || t.mcp.endpoint)}" rel="noopener">MCP</a>`);
  if (t.api) links.push(`<a href="${esc(t.api)}" rel="noopener">API</a>`);
  links.push(`<span style="color:var(--muted)">${t.verified ? '✓ verified ' + esc(t.verified) : '⚠️ not yet verified'}</span>`);
  return `<article class="card ${t.role === 'alt' ? 'alt' : ''}">
    <div class="top"><h3>${inRecipe ? inRecipe + '. ' : ''}${esc(t.name)}</h3></div>
    <div class="need">${esc(t.need)}</div>
    <p class="why">${esc(t.why)}</p>
    <div class="badges">${b.join('')}</div>
    <div class="label">Free plan</div><ul>${t.free.map(x => `<li>${esc(x)}</li>`).join('')}</ul>
    ${t.gotchas.length ? `<div class="label">Watch out</div><ul class="gotchas">${t.gotchas.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}
    ${next}
    <div class="links">${links.join('')}</div>
  </article>`;
}

function render() {
  const q = $('q').value.trim().toLowerCase();
  const recipe = D.recipes.find(r => r.id === $('recipe').value);
  const phase = $('phase').value;
  const f = id => $(id).checked;
  let tools = D.tools.filter(t => {
    if (recipe && !recipe.stack.includes(t.id) && !(recipe.optional || []).includes(t.id)) return false;
    if (phase !== '' && String(t.phase) !== phase) return false;
    if (f('f-commercial') && t.commercial !== 'yes') return false;
    if (f('f-eu') && !(t.eu || t.selfhost)) return false;
    if (f('f-mcp') && t.mcp.status !== 'official') return false;
    if (f('f-self') && !t.selfhost) return false;
    if (f('f-verified') && !t.verified) return false;
    if (f('f-picks') && !recipe && t.role !== 'pick') return false;
    if (q && !JSON.stringify([t.name, t.need, t.why, t.free, t.gotchas, t.hq]).toLowerCase().includes(q)) return false;
    return true;
  });
  const box = $('recipe-box');
  if (recipe) {
    const c = recipe.cost;
    box.style.display = 'block';
    box.innerHTML = `<b>${esc(recipe.name)}</b> — ${esc(recipe.for)}
      <table><tr><th>Visits/month</th><th>1,000</th><th>10,000</th><th>100,000</th></tr>
      <tr><td>Monthly cost</td><td>${esc(c['1k'])}</td><td>${esc(c['10k'])}</td><td>${esc(c['100k'])}</td></tr></table>
      <div style="font-size:12px;color:var(--muted);margin-top:6px">${D.assumptions.map(esc).join(' ')}</div>`;
    const order = [...recipe.stack, ...(recipe.optional || [])];
    tools.sort((a, b) => order.indexOf(a.id) - order.indexOf(b.id));
  } else box.style.display = 'none';
  $('count').textContent = `${tools.length} of ${D.tools.length} tools`;
  let out = '';
  if (recipe) {
    const main = tools.filter(t => recipe.stack.includes(t.id));
    const opt = tools.filter(t => !recipe.stack.includes(t.id));
    out += `<h2>Set up in this order</h2><div class="grid">${main.map(t => card(t, recipe.stack.indexOf(t.id) + 1)).join('')}</div>`;
    if (opt.length) out += `<h2>Optional</h2><div class="grid">${opt.map(t => card(t)).join('')}</div>`;
  } else {
    for (const [k, p] of Object.entries(D.phases)) {
      const list = tools.filter(t => String(t.phase) === k);
      if (!list.length) continue;
      out += `<h2>${esc(p.title)}</h2><p class="phase-intro">${esc(p.when)}. ${esc(p.intro)}</p><div class="grid">${list.map(t => card(t)).join('')}</div>`;
    }
  }
  $('list').innerHTML = out || '<p class="empty">No tool matches these filters.</p>';
  const p = new URLSearchParams();
  for (const id of ['q','recipe','phase']) if ($(id).value) p.set(id, $(id).value);
  history.replaceState(null, '', p.toString() ? '?' + p : location.pathname);
}
document.querySelectorAll('input,select').forEach(el => el.addEventListener('input', render));
render();
</script>
</body>
</html>
"""


def main() -> None:
    import datetime as dt
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "_site"))
    ap.add_argument("--repo", default="https://github.com/cesaredavidepace/launch-kit")
    args = ap.parse_args()
    data = json.dumps(payload(), ensure_ascii=False).replace("</", "<\\/")
    page = (TEMPLATE.replace("__DATA__", data)
            .replace("__REPO__", html.escape(args.repo))
            .replace("__DATE__", dt.date.today().isoformat()))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    print(f"Wrote {out / 'index.html'} ({len(page) // 1024} KB)")


if __name__ == "__main__":
    main()
