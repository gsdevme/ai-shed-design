# ai-shed-design

The design of a 3200 x 1600mm timber garden shed in Scotland: planning rules,
foundations, structure, costings and a build guide, as Markdown. There is no
application code; the scripts check the design and run the workflow. GitHub
Issues and the "Shed Design" Project board are the source of truth for work.

## Where things live

- `00-overview.md` to `05-build-guide.md`: the design documents, for a DIY
  builder. `00-overview.md` indexes them.
- `design/parameters.toml`: the single source of chosen dimensions.
- `scripts/check_design.py`: derives heights and cut lengths from the
  parameters, then checks the planning limits, the figures the documents
  quote, the costing arithmetic and the links.
- `.claude/agents/`: `scottish-permitted-development-advisor` (`/planning`)
  and `timber-structure-advisor` (`/timber`).

## Design rules

- To change a dimension, edit `design/parameters.toml`, run
  `python3 scripts/check_design.py`, and update every document it names. Then
  search the documents for the old figure: the check covers only the figures
  listed in `document_claims`. Add a claim for any derived figure you newly
  quote.
- Never edit `[limits]` or weaken a check to make a design pass. The 2500mm
  limit within 1m of the boundary has only ~66mm of margin.
- A dimension change ripples: cut lengths, sheet layouts, quantities, costings
  and build steps. Follow it through all of them in the same PR.
- Consult the planning advisor when a change affects height, footprint,
  position or use, and the timber advisor when it affects structure,
  foundations or materials. Check their figures against the documents and the
  cited sources; neither replaces the council or a structural engineer.
- Prices are estimates. Give a source, and never invent a price or product.
- Units are mm. Timber is quoted at finished size (47x100mm, not 4x2).
- British English, plain wording, `~` before rounded figures.
- Some facts only a person can confirm: site measurements, ground conditions,
  title deeds, council replies, live prices and anything built. Mark these
  `(human)` on the issue and never tick them yourself.

## Drawings and 3D models

None exist yet. When they are added:

- Generate them from code that reads `design/parameters.toml`, so a dimension
  change updates them. Do not retype dimensions into a drawing or model.
- Commit the source, and make the build a step in the `ci` job so that a
  broken drawing or model cannot merge.
- Add any missing dimension to `design/parameters.toml` first. Reuse `derive`
  in `scripts/check_design.py` for computed ones.
- The ASCII diagrams in the documents are not to scale; the parameters win.
- The tool is not chosen. Decide it on an issue before building on one.

## The agent loop

1. Pick a `Ready` issue (or create one); move it to `In Progress`
   (`scripts/board-status.sh <N> "In Progress"`); branch `<type>/<N>-<slug>`,
   e.g. `feat/12-lower-front-wall`.
2. Superpowers: brainstorming → writing-plans → subagent-driven-development /
   TDD → requesting-code-review → finishing-a-development-branch. See
   "Superpowers" below.
3. Commit with reconciliation (see below).
4. Open a PR whose body says `Closes #N`, with a summary and test plan, and
   move the issue to `In Review`.
5. Merge gate, in order:
   1. Wait for the required checks (`pr-lint`, `gitleaks`, `ci`) to pass
      (`gh pr checks <PR> --watch`).
   2. Read the issue (`gh issue view <N>`) and confirm every acceptance and
      exit criterion is met and ticked. Where the work differs, amend the
      issue or comment with what actually happened. If any `(human)` item is
      unticked, do not merge: hand the PR to the human.
   3. Run `/code-review medium --include-nits <PR>`. Only findings marked
      `important` block: fix them, squash the fixes into the commits they
      belong to, `git push --force-with-lease`, wait for the checks and
      review again. Fix cheap nits in the same round and list the rest in a
      PR comment as accepted. **At most 3 rounds:** if round 3 still reports
      important findings, comment on the PR listing them and hand it to the
      human.
   4. Once a round reports no important findings **and** all three checks are
      green: note the head SHA that round reviewed, make sure the PR body has
      no leftover HTML comment, then
      `gh pr merge <PR> --squash --match-head-commit <sha>` and move the
      issue to `Done`.
   5. When handing a PR to the human, comment with what is left, start
      nothing else, and enter plan mode.
6. **At each break between tasks, enter plan mode so the human can clear
   context and approve the next plan.**

Multi-phase work (the drawings, the 3D model) is an issue labelled `epic` with
the strategy and a task list (`- [ ] #NN`) of phase issues, each sized to one
or a few PRs with its own exit criteria.

### Superpowers

`.claude/settings.json` enables the `superpowers` plugin, but each machine or
claude.ai account must install it (`docs/setup-checklist.md`). If its skills are
missing, tell the human and follow the same steps by hand.

- Specs go in `docs/superpowers/specs/` and plans in `docs/superpowers/plans/`,
  committed with the work. They record a decision at a point in time; the
  numbered documents and `design/parameters.toml` are what is current.
- TDD here means: change the parameter, or add the claim or test, first; watch
  the check fail; then update the documents until it passes.
- Where a skill and this file disagree, this file wins, in particular on
  branch names, commits, the merge gate and never merging from the cloud.

### Cloud sessions

Claude Code on the web refuses GraphQL, so `gh pr`, `gh issue` and
`gh project` fail there. In a cloud session:

- Read and write issues and PRs with `gh api repos/gsdevme/ai-shed-design/...`.
- Skip board moves and say so; the board's built-in workflows catch `Done`.
- Use the branch the session was given, even without an issue number, and put
  `Refs #N` in commits by hand.
- Never merge. Work the gate up to that point, then hand the PR to the human.

## Reconciliation

- Before committing, link the commit to an issue (`Refs #N`) or say why none
  applies.
- When work completes, partially completes or diverges from the issue, comment
  on the issue and tick (or amend) its checklist.
- Hooks in `.claude/hooks/` help: `session-start.sh` injects the branch's issue
  and the active work, `pre-commit-reconcile.sh` adds a reminder at
  `git commit`, and `stop-reconcile.sh` reminds once per new commit, PR or
  merge. They are advisory and stay silent without `gh`.

## Conventions

- Conventional Commits: `type(scope): subject`, types `feat fix docs style
  refactor perf test build ci revert`. No `chore`, no `!` (use a
  `BREAKING CHANGE:` footer). Subject ≤ 72 characters, imperative, no trailing
  period. One atomic commit per change; squash review fixups.
- `feat` changes the design or adds a drawing, model or tool; `fix` corrects an
  error in one; `docs` changes wording only. Scopes: `planning`,
  `foundations`, `structure`, `materials`, `build`, `drawings`, `model`.
- The PR title and body become the squash commit on `master`, so the title
  follows the same rules and the body carries no HTML comments or placeholder
  text.
- `master` is the default branch. Changes reach it only by PR; the pre-push
  hook refuses direct pushes.
- Labels: `type:feat`, `type:fix`, `type:docs`, `type:ci`, `epic`,
  `no-linked-issue`, `dependencies`. Board Status: `Backlog`, `Ready`,
  `In Progress`, `In Review`, `Done`.
- Pin third-party Actions to a full commit SHA with the version in a trailing
  comment.
- Scripts: doc block at the top of each script and function, no narrating
  inline comments (YAML may be commented generously).
- This repository is public: never commit secrets, the property's address or
  other personal details.

## Before opening a PR

```bash
python3 scripts/check_design.py
python3 -m unittest discover -s tests
bats tests/
git ls-files -z '*.sh' | xargs -0 shellcheck
actionlint
```

Setup, once per clone and once per repository: `docs/setup-checklist.md`.
