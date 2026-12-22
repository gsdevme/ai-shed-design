# ai-shed-design

The design of a 3200 x 1600mm timber garden shed that fits Scottish permitted
development rules, developed with Claude Code. Start with
[00-overview.md](00-overview.md), which summarises the shed and links to the
planning, foundation, structure, costing and build documents.

This is a personal design, not professional advice. Check planning rules with
your council and prices with the supplier before you build.

## Working on the design

- Dimensions live in [design/parameters.toml](design/parameters.toml). After
  changing one, run `python3 scripts/check_design.py` (Python 3.11+). It checks
  the planning limits, the costings and that the documents still agree.
- Work is tracked in GitHub Issues and lands by pull request.
  [CLAUDE.md](CLAUDE.md) describes the workflow agents follow.
- First-time setup: [docs/setup-checklist.md](docs/setup-checklist.md).
