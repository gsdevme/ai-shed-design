# Setup checklist

Manual steps that the repository cannot do for you. Run them on your own
machine: the board needs GraphQL, which Claude Code cloud sessions refuse.

## Every clone

- [ ] Install the tools:

  ```bash
  brew install lefthook gitleaks bats shellcheck actionlint jq gh python
  ```

- [ ] Install the git hooks: `lefthook install`. This wires the secret scan
  (`pre-commit`), the Conventional Commit check (`commit-msg`) and the refusal
  to push to `master` (`pre-push`).
- [ ] Authenticate the GitHub CLI: `gh auth login`, then
  `gh auth refresh -s project` so that agents can read and move board cards.
- [ ] Install the Superpowers plugin. The repository enables it, but does not
  download it for you. From the repository:

  ```bash
  claude plugin marketplace add anthropics/claude-plugins-official
  claude plugin install superpowers@claude-plugins-official --scope project
  ```

  For Claude Code on the web, add Superpowers to your account at
  <https://claude.ai/customize/plugins> instead, then start a new session.

## Repository, labels and board (once)

- [ ] Run `scripts/setup-github.sh all`. It sets squash-merge only, creates the
  labels, and finds or creates the "Shed Design" board and links it to the
  repository. Safe to re-run.
- [ ] Commit the `.github/project.env` it writes. Until then the hooks list
  open issues instead of board items, and `scripts/board-status.sh` fails.
- [ ] In the board's settings, under Workflows, enable:
  - **Item added to project** → Status `Backlog`
  - **Item closed** → Status `Done`
  - **Pull request merged** → Status `Done`

## Branch protection (once)

- [ ] When `pr-lint`, `gitleaks` and `ci` have each reported on a PR, run
  `scripts/setup-github.sh protect`. It creates the `master-protection`
  ruleset: PR required with 0 approvals, those three checks required, no
  force-push and no deletion.
