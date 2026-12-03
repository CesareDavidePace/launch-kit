# Contributing to launch-kit

Thank you! This repo is only useful if the data is **right today**, so the most valuable contributions are, in order:

1. **A free-plan limit that changed.** Open an issue (there's a template) or a PR with a link to the official page.
2. **A gotcha** you actually ran into: a quota that runs out, a restriction hidden in the terms.
3. **A fix to a guide.**
4. **A new tool**, but only if it covers a missing need or is clearly better than the current pick. The goal is to stay short.
5. **Your project in the showcase** (see below).

## How to edit the data

| File | What it holds |
|---|---|
| [`data/tools.yaml`](data/tools.yaml) | Every tool: limits, gotchas, next paid tier, MCP and API |
| [`data/recipes.yaml`](data/recipes.yaml) | Ready-made stacks and their cost at 1k / 10k / 100k visits |
| [`data/showcase.yaml`](data/showcase.yaml) | Projects launched with the kit |
| [`CHANGELOG-free-tiers.md`](CHANGELOG-free-tiers.md) | History of free-plan changes |

**Don't edit the README by hand** between the `BEGIN:` and `END:` markers: it's generated, and so is the website.

```bash
pip install pyyaml
python3 scripts/build_readme.py          # regenerate the README
python3 scripts/build_readme.py --check  # what CI runs
python3 scripts/build_readme.py --stale  # entries that need re-verifying
python3 scripts/build_site.py            # build the website into _site/
```

When a free plan changes, update the tool **and** add a row to the free-tier changelog in the same PR.

Rules for an entry:

- `free_tier` and `gotchas`: short sentences, exact numbers, no marketing.
- `verified`: the date **you** read the official page, not a third-party article.
- `commercial`: use `unclear` if the terms are ambiguous or contradictory, and explain why in `gotchas`.
- One `pick` per need. If you propose changing it, explain why in the PR.
- No affiliate links.

## Add your project to the showcase

Launched something using launch-kit? Add it to [`data/showcase.yaml`](data/showcase.yaml):

```yaml
projects:
  - name: My Project
    url: https://myproject.com
    tagline: "One line on what it does"
    launched: "2027-01"
    stack: [cloudflare-pages, umami, clarity, sentry, tally]   # ids from data/tools.yaml
    author: "@your-github-username"
```

Run `python3 scripts/build_readme.py`, commit both files and open a PR. The project must be live and publicly reachable, and the stack should list the tools you really use.

Then add the badge to your project's README:

```markdown
[![Launched with launch-kit](https://img.shields.io/badge/launched%20with-launch--kit-0b7285)](https://github.com/cesaredavidepace/launch-kit)
```

## The monthly check

A GitHub Action runs on the first of every month: it checks that links still work and opens an issue listing entries verified more than 120 days ago. Pick one, re-verify it, update `verified` and send a PR.
