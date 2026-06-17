# CLAUDE.md

Guidance for AI assistants (e.g. Claude Code) working in this repository.

## Current state of the repository

This repository is effectively **empty** — it has not been initialized with any
source code yet. As of this writing it contains only:

```
.
├── README.md     # Placeholder: "# 145" / "no"
└── CLAUDE.md     # This file
```

There is **no** application code, build system, dependency manifest, test
suite, CI configuration, or tooling in the repo. Treat this as a greenfield
project.

> Keep this file honest. The sections below describe what *exists today* plus
> conventions to follow as code is added. When real structure, build commands,
> or workflows are introduced, **update this file in the same change** so it
> never drifts from reality. Do not document tools, scripts, or directories
> that don't actually exist.

## Working in this repo

### Git workflow

- The default branch is `main`.
- Do all work on a dedicated feature branch; never commit directly to `main`.
- Write clear, descriptive commit messages explaining the *why*, not just the
  *what*.
- Push with `git push -u origin <branch-name>`.
- **Do not open a pull request unless the user explicitly asks for one.**

### When adding code to this project

Because nothing is established yet, the first substantial change sets the
conventions for everything after it. When you introduce a language, framework,
or toolchain:

1. Add the standard project files for that ecosystem (e.g. `package.json` +
   lockfile for Node, `pyproject.toml` for Python, `go.mod` for Go, etc.).
2. Add a `.gitignore` appropriate to the chosen stack before committing build
   artifacts or dependencies.
3. Wire up a minimal but real build/test/lint setup rather than leaving it
   implicit.
4. **Update this CLAUDE.md** with the concrete commands and structure:
   - How to install dependencies
   - How to build
   - How to run the app / entry point
   - How to run tests (and a single test)
   - How to lint and format
   - A short tour of the directory layout

### General conventions

- Match the style of surrounding code once code exists; until then, follow the
  idiomatic conventions of the chosen language.
- Prefer small, focused commits.
- Don't add dependencies or tooling that the task doesn't need.
- Keep the `README.md` updated for human readers as the project takes shape.

## Notes for future updates of this file

When the codebase grows, replace the "Current state" section with an accurate
description and fill in the command/structure details above. The goal is that a
new AI assistant (or human) can read this file and be productive without having
to rediscover the project layout and workflows from scratch.
