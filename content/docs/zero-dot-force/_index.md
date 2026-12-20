---
title: "Zero Dot Force"
description: "Zero Dot Force is the junior hero team of Unbound Force — the incubator where new tools start and team up with the senior heroes."
lead: "The junior hero team of Unbound Force. New tools start here, train alongside the senior heroes, and grow into the swarm."
date: 2026-11-25T00:00:00+00:00
draft: false
weight: 25
toc: true
---

## The Juniors

[Zero Dot Force](https://github.com/zero-dot-force) is Unbound Force's incubator. Where Cobalt-Crush, Gaze and The Divisor are the senior heroes, Zero Dot Force is the junior team: smaller, newer tools that each do one job. Most of them check the quality of AI-written code and tests; bump-bot reviews dependency updates.

Each junior project lives in its own repository and installs on its own, the same [composability](/docs/vision/) rule the senior heroes follow. Several of them team up with a senior hero: they extend what that hero can see, or carry a hero's practice into a standalone package.

## Projects

| Project                                                            | What it does                                                                                                                    | Trains with                            | Get it                                                                 |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- | ---------------------------------------------------------------------- |
| [vibe-check](https://github.com/zero-dot-force/vibe-check)         | Coupling, cohesion and dependency-cycle metrics for Go, Python and TypeScript, emitted as JSON.                                 | —                                      | [Releases](https://github.com/zero-dot-force/vibe-check/releases)      |
| [reading-stone](https://github.com/zero-dot-force/reading-stone)   | TypeScript analyzer for Gaze: side effects, coverage and test-to-assertion mapping.                                             | [Gaze](/docs/team/gaze-tester/)        | [npm](https://www.npmjs.com/package/reading-stone)                     |
| [snake-eyes](https://github.com/zero-dot-force/snake-eyes)         | Python analyzer for Gaze: side effects, coverage and test-to-assertion mapping.                                                 | [Gaze](/docs/team/gaze-tester/)        | [PyPI](https://pypi.org/project/snake-eyes-analyzer/)                  |
| [review-council](https://github.com/zero-dot-force/review-council) | Six specialist AI reviewers (security, architecture, testing and more) that review a change in parallel and return one verdict. | [The Divisor](/docs/team/the-divisor/) | [Lola module](https://github.com/zero-dot-force/review-council#readme) |
| [bump-bot](https://github.com/zero-dot-force/bump-bot)             | Reviews Dependabot PRs by reading the published package, and gates auto-merge on that review.                                   | [The Divisor](/docs/team/the-divisor/) | [GitHub Actions](https://github.com/zero-dot-force/bump-bot#readme)    |

### vibe-check

Vibe-check measures design and architectural quality. It computes Robert C. Martin's package-coupling metrics — afferent and efferent coupling, instability, abstractness and distance from the main sequence — plus LCOM4 cohesion and circular-dependency detection, and writes the results as JSON. It detects a project's language from its markers (`go.mod`, `pyproject.toml`, `tsconfig.json`); Python and TypeScript analysis uses the external [ripwire](https://github.com/redhat-et/ripwire) tool.

```bash
go install github.com/zero-dot-force/vibe-check/cmd/vibe-check@latest
vibe-check analyze .
```

Gaze tells you whether your tests are good; vibe-check tells you whether your design is sound. The [vibe-check reference](/docs/zero-dot-force/vibe-check/) covers its commands, the CI gate and the `/vibe-check` agent command. Its path to general availability is tracked on the [roadmap](/docs/roadmap/#vibe-check-ga).

### reading-stone

Reading-stone is the TypeScript analyzer backend for [Gaze](/docs/projects/gaze/). Gaze spawns it as a subprocess and talks to it over the JSON-RPC 2.0 [external analyzer protocol](/docs/projects/gaze/#external-analyzers); Gaze keeps the CLI, scoring and reports. Reading-stone reports side effects with contractual/incidental classification, complexity, coverage and test-to-assertion mapping for TypeScript code.

```bash
npm i -g reading-stone
```

### snake-eyes

Snake-eyes is the Python analyzer backend for [Gaze](/docs/projects/gaze/), built on the same protocol as reading-stone. It brings side-effect detection, classification signals, complexity, coverage and test-to-assertion mapping to Python 3.11+ codebases.

```bash
uv tool install snake-eyes-analyzer
```

### review-council

Review-council is a standalone take on [The Divisor's](/docs/team/the-divisor/) review council, packaged as a [Lola](https://github.com/LobsterTrap/lola) module so it works in Claude Code, Cursor, Gemini CLI and OpenCode without the rest of Unbound Force. Six reviewer personas — the Guard, Architect, Adversary, Tester, Operator and Curator — review a change in parallel. The council checks every finding against the actual files, drops fabricated evidence, and returns one verdict: **APPROVE** or **REQUEST CHANGES**.

```bash
lola mod add https://github.com/zero-dot-force/review-council.git
lola install review-council
```

### bump-bot

Bump-bot reviews Dependabot updates and decides when they can merge on their own. It reads the published package rather than the release notes, and checks the change against how your repository uses the dependency. Two pieces are built: a **reviewer** that judges each update, and a **merge gate** that turns on auto-merge. The rest of the design, in [unbound-force/unbound-force#1237](https://github.com/unbound-force/unbound-force/issues/1237), adds agents that fix breaking updates and contain a bad version after it merges; those aren't built yet. Bump-bot ships as GitHub Actions that you pin by commit SHA; it has no tagged releases yet.

#### The reviewer

The reviewer is a composite action that reviews the open Dependabot PRs in one repository, once per head commit. It supports the `github_actions` and `go_modules` ecosystems and skips other PRs.

1. **Evidence, with no model.** It reads Dependabot's metadata and the PR diff, downloads the old and new published package and diffs them, checks that each new action pin is the commit of the tag it names, and finds where the repository uses the dependency. Each section has a size budget, and any cut is marked.
2. **Verdict.** An opencode agent reads only that evidence. It runs in an empty directory with every tool denied and no GitHub token, and must answer with a [Divisor](/docs/team/the-divisor/) persona verdict (`review-verdict` schema). An invalid answer gets one retry.
3. **Post.** The verdict goes on the PR as a review of the head commit, in the mode you choose.

#### Shadow and live mode

| Mode               | APPROVED verdict                                                       | CHANGES_REQUESTED verdict                                |
| ------------------ | ---------------------------------------------------------------------- | -------------------------------------------------------- |
| `shadow` (default) | A COMMENT review. The merge gate ignores it.                           | A COMMENT review. The merge gate ignores it.             |
| `live`             | An APPROVE review. The merge gate turns on auto-merge once it's clear. | A REQUEST_CHANGES review. The PR won't merge on its own. |

Start a repository in `shadow`, read the reviewer's verdicts on real updates for a while, and switch it to `live` once you trust them. A PR reviewed only in shadow mode gets a fresh review when its repository switches to live. The reviewer's evals run nightly against the same agent and command, with fixtures for clean updates, breaking changes, prompt injection and exfiltration attempts.

To override a live verdict, dismiss the review. The reviewer treats a dismissed review of the head commit as done and won't review that commit again; Dependabot's next push gets a fresh review.

#### The merge gate

The merge gate is a reusable workflow with no model in it, and it is the only thing that turns on auto-merge. It turns auto-merge on for a Dependabot PR when all of these hold, and off again when one stops holding:

- Dependabot opened the PR, and every commit on it is Dependabot's own, verified.
- The PR has been open longer than the cooldown for its update type (by default 3 days for a patch, 7 for a minor, 14 for a major or a GitHub Actions update).
- The reviewer's latest review approves the current head commit, which only happens in live mode.
- The circuit breaker is off.
- The repository requires at least one status check, and `dependency-review-action` finds no known vulnerabilities.

Auto-merge is pinned to the head commit, so a later push can't merge on an old approval. The circuit breaker is an Actions variable, `BUMP_BOT_BREAKER`: set it to anything but `off` on the org or a repository and merges stop wherever it reaches.

#### Approvals that count

If the branch requires an approving review, a live APPROVE from the reviewer can be that review, so a Dependabot PR merges with no person involved. GitHub counts approvals only from accounts with write access, and it judges the reviewer App by its installation, not by the token a run uses. So the App's permissions depend on the mode:

| Mode     | Contents permission on the App                       | Also needed                      |
| -------- | ---------------------------------------------------- | -------------------------------- |
| `shadow` | read                                                 | pull requests write, checks read |
| `live`   | write, where the branch requires an approving review | pull requests write, checks read |

Contents write means the App's key could mint a token that pushes. The caller workflow keeps each run from holding that power: it mints the run's token scoped down to `permission-contents: read`, `permission-pull-requests: write` and `permission-checks: read`, whatever the App is granted. Keep the key in the one repository that runs the reviewer.

The approval still can't merge anything on its own:

- The reviewer only reviews Dependabot's PRs. A person's PR still needs a person's approval.
- If the branch rule requires approval of the most recent push, as `require_last_push_approval` does, GitHub refuses the App's approval of any commit the App pushed itself.
- The merge gate's cooldown, vulnerability check, required status checks and circuit breaker all still apply.

The [bump-bot README](https://github.com/zero-dot-force/bump-bot#readme) has the caller workflows for both pieces, the GitHub App permissions the reviewer needs, and every gate input.

## Next Steps

- Browse the [Zero Dot Force organization on GitHub](https://github.com/zero-dot-force)
- Meet the senior heroes on [The Team](/docs/team/) page
- See how the juniors fit the plan on the [Roadmap](/docs/roadmap/)
