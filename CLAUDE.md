# CLAUDE.md

Guidance for AI assistants (and humans) working in this repository.

## Current state

This repository is effectively **empty**. As of the latest commit it contains
only:

- `README.md` — a placeholder (`# 145`)
- `CLAUDE.md` — this file

There is **no source code, no build system, no dependency manifest, no tests,
and no CI configuration** yet. The repository name is `145`
(`kfxvpwty47-svg/145`).

Because there is nothing to build or run, none of the usual project sections
(architecture, build commands, test commands, conventions) can be documented
accurately at this time. Do not invent them.

## Important: keep this file honest

This file should describe what the repository *actually* contains, not what it
might contain someday. When real code lands, **update this file in the same
change** so it stays accurate. Specifically, add sections for:

- **Project overview** — what the project does and the tech stack chosen.
- **Layout** — top-level directories and what lives in each.
- **Build / run** — the exact commands to install deps, build, and run locally.
- **Tests** — how to run the test suite and any linters/formatters, plus what
  must pass before a change is considered done.
- **Conventions** — language version, code style, naming, commit/PR
  expectations, and anything non-obvious a contributor must know.

Remove this "Current state" notice once the repository has real content.

## Working in this repo

- **Default branch:** `main`.
- **Do not push directly to `main`.** Develop on a feature branch and open a
  pull request (draft by default).
- **Commits:** use clear, descriptive messages. Keep unrelated changes in
  separate commits/PRs.
- When you add tooling (package manager, build, lint, test), record the exact
  invocation commands in this file so the next assistant doesn't have to guess.

## Verification

Until a build or test setup exists, the only verification available is:

```sh
git status        # confirm the working tree is what you expect
git diff          # review your changes before committing
```

Once a toolchain is added, document the real verify steps (build + lint + test)
here and run them before every commit.
