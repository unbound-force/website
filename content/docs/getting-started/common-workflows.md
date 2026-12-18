---
title: "Common Workflows"
description: "Slash command reference and end-to-end workflows — /uf.unleash, /uf.finale, /uf.review-council, /uf.review-pr, /uf.agent-brief, and more."
lead: "End-to-end workflows that show how the heroes collaborate across the development lifecycle."
date: 2026-03-22T00:00:00+00:00
draft: false
weight: 70
toc: true
---

## Quick Reference

| Command | Purpose |
|---------|---------|
| `/speckit.specify` | Create a new feature specification (Speckit) |
| `/opsx-propose <name>` | Create a tactical change with proposal, design, and tasks (OpenSpec) |
| `/uf.unleash` | Run the full autonomous pipeline — routes to Speckit, OpenSpec, or the quick tier when no spec exists |
| `/uf.cobalt-crush` | Implement an OpenSpec change with convention pack adherence |
| `/uf.review-council` | Pre-PR review by the Divisor review personas, in parallel |
| `/uf.review-pr [N]` | Post-PR review with CI causality analysis and fix branch offering; a small re-review push gets a light check |
| `/uf.address-feedback [N]` | Triage PR review feedback: fix CRITICAL and HIGH findings, file or answer MEDIUM and LOW ones |
| `/uf.fix-ci [N]` | Diagnose failing CI checks, then rebase, fix, or rerun, asking before each change |
| `/uf.rebase-pr <N>` | Rebase a conflicted PR onto its base and push with `--force-with-lease` |
| `/uf.agent-brief` | Create or audit AGENTS.md — the project briefing for AI agents |
| `/uf.finale` | Stage, commit, push, create PR, watch CI, and return to main |
| `/uf.run-pipeline-plan` | Run a plan file or a list of issues through `/uf.unleash` and `/uf.finale`, one item at a time |

## Autonomous Pipeline (`/uf.unleash`) {#autonomous-pipeline-unleash}

`/uf.unleash` is the autonomous change pipeline execution command. It takes a change from description to demo-ready code in a single command: when no spec exists yet, tier routing first selects the workflow — Speckit for large scopes, OpenSpec for smaller ones, or a lightweight quick tier for trivial fixes — then orchestrates the full pipeline with graceful exit points and full resumability.

### The Pipeline

| Step | Name              | Description                                                                                                                                                                                                                                  |
| ---- | ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1    | **Clarify**       | Scans spec.md for `[NEEDS CLARIFICATION]` markers and resolves what it can with Dewey. Asks you each remaining question, one at a time; questions you defer become a clarify exit. Speckit only.                                         |
| 2    | **Plan**          | Delegates to Cobalt-Crush to generate `plan.md` via `/speckit.plan`. Speckit only.                                                                                                                                                           |
| 3    | **Tasks**         | Delegates to Cobalt-Crush to generate `tasks.md` via `/speckit.tasks`. Speckit only.                                                                                                                                                         |
| 4    | **Spec Review**   | Runs the review council in Spec Review Mode. On REQUEST CHANGES, asks you about each finding before any spec file changes (see [Spec review decisions](#spec-review-decisions)). Up to 3 rounds. Speckit and OpenSpec.                    |
| 5    | **Implement**     | Parses `tasks.md` for phases. `[P]` parallel tasks run via Replicator worktrees (up to 4 concurrent workers). Each phase ends with a checkpoint that runs the build and test commands; failures go through the [fix loop](#build-and-test-fix-loop). |
| 6    | **Code Review**   | Runs every pre-flight check first, separating failures this branch caused from pre-existing ones, then dispatches the review council in Code Review Mode, with Gaze quality analysis when installed. Up to 3 fix iterations.               |
| 7    | **Retrospective** | Analyzes the session and stores at least one learning in Dewey semantic memory.                                                                                                                                                             |
| 8    | **Demo**          | Presents what was built, how to verify it, test results, and next steps, and saves that summary for `/uf.finale`.                                                                                                                          |

### Key Capabilities

- **No confirmations between steps**: once started, `/uf.unleash` moves from step to step without asking for confirmation. During the run it asks you at three points: the clarify questions in step 1, the per-finding decisions in step 4, and an enforcement stop, when it reaches something it may not settle on its own, such as a step the pipeline doesn't recognize, a decision it needs from you but doesn't have, or an advisory it must relay to you before continuing. Before the run starts, tier routing may also ask what to build.
- **Dewey-powered clarification**: auto-resolves spec ambiguities using semantic search, then asks you the rest instead of exiting. You can answer, pick the spec's stated default, or defer a question.
- **Parallel Replicator workers**: `[P]`-marked tasks execute in parallel via git worktrees (up to 4 concurrent). Falls back to sequential when Replicator is not installed.
- **Resumability**: on startup, it probes the spec artifacts (clarification markers, `plan.md`, `tasks.md` checkboxes) and the review results saved under `.uf/artifacts/dispatch/`, then resumes from the first incomplete step. The saved review results are the authority, so a resume stays correct even when checkpoint state is missing or stale.
- **CI command derivation**: build and test commands are derived from `.github/workflows/` and local tool configs, not hardcoded.

### Spec Review Decisions

When the spec review returns REQUEST CHANGES, `/uf.unleash` goes through the findings from most to least severe. For each one it shows the details and a recommendation, then asks you to choose:

- **Apply suggested fix** — apply the fix for this finding. Available at every severity, because you chose it.
- **Override & continue** — waive the finding with a recorded reason; it is listed as an advisory in the final report.
- **Show more context** — print the full finding, then ask again.
- **Pause & exit** — stop here with the unresolved findings listed.
- **Apply all remaining LOW/MEDIUM fixes** — offered on LOW and MEDIUM findings only; never touches HIGH or CRITICAL ones.

No spec file changes and no finding is waived without your choice, and the pipeline never moves past a HIGH or CRITICAL finding on its own. After fixes, the council reviews again; if REQUEST CHANGES persists after 3 rounds, the pipeline exits.

### Build and Test Fix Loop

At each blocking gate — the quick tier's pre-flight check, the per-phase checkpoints in step 5, and the pre-flight checks before code review — a failing check doesn't stop the pipeline straight away. Failures are first classified: only ones this branch caused (or whose cause is unknown) enter the loop, while pre-existing and environmental failures never do: they are recorded in the checkpoint inventory, the gate counts as green, and the pipeline continues without spending an attempt. Cobalt-Crush diagnoses and fixes the failure, the same checks run again, and this repeats up to 3 times. The count survives a resume, so the 3 attempts are shared across sessions. Only failures that persist after the third attempt exit the pipeline.

### Where It Exits

`/uf.unleash` is autonomous, not unattended. It exits at five points where human judgment is required:

| Exit                       | What you do                                                                                                       |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Deferred clarify questions | Answer them in spec.md, then re-run `/uf.unleash`.                                                                |
| Unresolved spec findings   | Speckit: run `/speckit.clarify`. OpenSpec: edit the artifacts in `openspec/changes/<name>/`. Then re-run `/uf.unleash`. |
| Build or test failures     | Fix what the fix loop could not, then re-run `/uf.unleash`.                                                       |
| Merge conflict             | Resolve the conflicts a parallel worker left, then re-run `/uf.unleash`.                                          |
| Code review exhausted      | Address the findings left after 3 review iterations, then re-run `/uf.unleash`.                                   |

It also exits on operational failures: a parallel worker that dies during implementation, or a code review where no reviewer completes successfully. Fix the cause and re-run `/uf.unleash` to resume.

Every exit message says what happened, what to do next, and how to resume, with guidance that matches the workflow tier. The demo's next steps work the same way: `/uf.finale` to open the PR, plus `/speckit.clarify` (Speckit) or editing `openspec/changes/<name>/` (OpenSpec) to refine.

### Tier Routing

When `/uf.unleash` starts on `main` or an unrecognized branch — no spec exists yet — tier routing picks the workflow first:

- **Gather the description** — from the command argument (`/uf.unleash fix the login timeout`) or a single question. A GitHub issue reference (`#123` or an issues URL) is resolved via `gh issue view`, and the issue threads through to the PR (`Closes #123`).
- **Apply the rubric** — Speckit for new capabilities and cross-cutting changes (3+ user stories, multiple subsystems); OpenSpec for focused features and non-trivial fixes (1-2 stories, bounded blast radius); quick for trivial fixes, chores, and docs (obvious implementation — acceptance is CI green plus code review).
- **Respect the risk floors** — security-sensitive code, auth flows, data-loss paths, and public-API-breaking changes never route below OpenSpec. Floors escalate; they never demote.
- **Announce and start** — the decision and its rationale are announced autonomously (no confirmation gate), a `quick/<name>` branch is created for quick changes, and Speckit or OpenSpec changes are delegated to their entry commands (`/speckit.specify`, `/opsx-propose`) with the result verified by a branch-gate re-run.

Quick changes skip the spec-artifact steps (clarify, plan, tasks, spec review) and run implement → pre-flight checkpoint → code review council (in code mode — no spec to check against) → retrospective → demo.

### Branch Safety

`/uf.unleash` works with Speckit (`NNN-*`), OpenSpec (`opsx/*`), and quick (`quick/*`) feature branches. It never modifies content on `main` — tier routing may start there, but a feature branch is created before any content work. For Speckit branches, it validates that `spec.md` exists. For OpenSpec branches, it detects the change name from the branch (`opsx/<name>`) and reads tasks from `openspec/changes/<name>/tasks.md`. A tier-named branch with missing artifacts is committed intent — the pipeline stops rather than routing around it.

After `/uf.unleash` completes, the demo step suggests running `/uf.finale` to commit, push, and create a PR.

See also: [From Spec to Demo in One Command](/blog/unleash-in-practice/) — a narrative walkthrough of a Speckit-tier run.

## End-of-Branch Workflow (`/uf.finale`) {#end-of-branch-workflow-finale}

`/uf.finale` automates the end-of-branch workflow — one command to stage, commit, push, create a PR, watch CI, and return to main. The PR stays open for human review.

### The 9-Step Workflow

| Step | Name                      | Description                                                                                                                                                                                                         |
| ---- | ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1    | **Branch Safety Gate**    | Stops if you are on `main`.                                                                                                                                                                                         |
| 2    | **Check for Changes**     | Stages the working tree, warning first if any file looks like a secret. With nothing to stage, it goes on to push unpushed commits or find an existing PR.                                                          |
| 3    | **Commit Message**        | Generates a conventional commit message with [AI attribution](#ai-attribution) and shows it for approval, editing, or replacement.                                                                                  |
| 4    | **Sync with Base Branch** | Fetches the PR's base branch (`upstream`, else `origin`). If your branch is behind, offers to rebase onto it, continue without rebasing (the PR body then notes how far behind it is), or abort. A rebase conflict is aborted cleanly and stops the run. |
| 5    | **Push**                  | Asks before pushing. After a rebase, it pushes with `--force-with-lease`, never a plain force push.                                                                                                               |
| 6    | **Create or Find PR**     | Finds the existing PR, or builds a [structured PR body](#structured-pr-descriptions) and asks before creating one. In a fork, first asks whether to target the upstream repository or your fork.                   |
| 7    | **Watch CI Checks**       | Waits for the checks. On a failure, offers to investigate, re-run, or stop; on a merge conflict, goes to [conflict recovery](#conflict-recovery).                                                                    |
| 8    | **Return to Main**        | Switches back to `main` and pulls.                                                                                                                                                                                  |
| 9    | **Summary**               | Reports the branch, commit, PR, checks, and status.                                                                                                                                                                 |

Every confirmation is a menu of labeled choices rather than a free-text yes or no, and each one is asked again if the session resumes mid-run.

**Dewey learnings stay off the branch**: the staging step stages everything except `.uf/dewey/learnings/`. Learnings stay untracked and reach `main` through a separate `chore/dewey-learnings-*` PR, so they never add commits to the PR under review. Compiled articles under `.uf/dewey/compiled/` still go in the feature PR.

### Structured PR Descriptions

When `/uf.finale` creates a PR, it generates a structured body with these sections:

- **Summary** — what the change does and why. After a `/uf.unleash` run, it uses the demo's "what was built"; otherwise it is derived from the branch's commit history. When tier routing recorded an originating issue, `Closes #<N>` follows the summary.
- **How to Test** — concrete steps a reviewer can follow to verify the change, taken from the `/uf.unleash` demo's "how to verify" when there is one, else from the spec artifacts or the diff
- **How to Demo** — how to demonstrate the feature to stakeholders
- **Key Files Changed** — the most important files with brief descriptions of what changed in each

Each section contains substantive content. For trivial changes, `/uf.finale` writes brief notes rather than fabricating detail to fill the template.

If unresolved findings from `/uf.review-council` exist, `/uf.finale` adds a **Known Issues** section listing them. This section is omitted when no review was run or all findings were resolved.

The PR body ends with an attribution footer: `This PR was generated by /uf.finale (AI-assisted).`

### PR Template Detection

If the repository contains a PR template (`.github/PULL_REQUEST_TEMPLATE.md`), `/uf.finale` detects it and maps its generated sections to the template's headings using case-insensitive matching. When a template heading matches a generated section (e.g., a template heading containing "summary" maps to the Summary section), `/uf.finale` fills in that section. Unmatched template sections are preserved as-is. If no template is found, `/uf.finale` uses its default section format.

### AI Attribution

`/uf.finale` adds AI attribution in two places:

- **Commit message** — an `Assisted-by: <model>` [git trailer](https://git-scm.com/docs/git-interpret-trailers) and a `Generated with AI assistance (<model>)` footer line are appended to the commit message. The model name is a cleaned version of the model identifier (provider prefixes, routing suffixes, and version digits are stripped). The user can edit or remove the attribution during the commit message approval step.
- **PR body** — an attribution footer appears as the last line of the PR description.

### Guardrails

- Never runs on `main`
- Never merges the PR — creates PRs for review, not for immediate merge
- Never stages secret files (`.env`, `credentials.json`, `*.key`, `*.pem`) without warning
- Never commits without user approval of the commit message
- Never creates a PR without user approval
- Never rebases or force-pushes without confirmation, and never uses `git push --force`: a rewritten branch is pushed with `--force-with-lease`
- Never commits an AI-assisted conflict resolution without your approval
- Uses `--body-file` instead of inline `--body` to safely handle AI-generated content containing shell metacharacters
- If any step fails, stops immediately with context and options

### Conflict Recovery

When the CI step (step 7) finds that the PR conflicts with its target branch, `/uf.finale` offers five options:

| Option | Name                         | Description                                                                                                  |
| ------ | ---------------------------- | ------------------------------------------------------------------------------------------------------------ |
| 1      | **Merge target branch**      | Merges the target branch into yours and pushes, with no force push needed. Stops if the merge conflicts.     |
| 2      | **Rebase onto target**       | Rebases and pushes with `--force-with-lease`. Stops if the rebase conflicts or the force push is refused.    |
| 3      | **Stop and resolve manually** | Reports the conflict and stops.                                                                              |
| 4      | **Continue anyway**          | Finishes the run; the summary notes that CI did not run.                                                     |
| 5      | **AI-assisted resolution**   | Merges the target branch and hands only the conflicted files to a sub-agent to resolve.                      |

With option 5, a `cobalt-crush-dev` sub-agent resolves the conflicts by integrating both sides rather than picking one. You then see the staged diff and choose to commit and push, request edits, or discard the resolution and return to the menu. If conflicts remain, the merge is aborted and the menu comes back.

`/uf.finale` works with Speckit (`NNN-*`), OpenSpec (`opsx/*`), and quick (`quick/*`) branches. It is the natural complement to `/uf.unleash` — `/uf.unleash` builds, `/uf.finale` wraps up the branch and creates a PR for review (closing the originating issue when tier routing recorded one).

## Run a Work Plan (`/uf.run-pipeline-plan`) {#run-a-work-plan-run-pipeline-plan}

`/uf.run-pipeline-plan` works through a list of work items, running each one through `/uf.unleash` and then `/uf.finale`. Use uf v0.26.0 or later. In v0.25.0 and earlier it sends every PR to `unbound-force/unbound-force` whatever project it runs in, so those releases work only inside that repository (see [Where PRs Go](#where-prs-go)).

```text
/uf.run-pipeline-plan sprint-42.md          # a plan file
/uf.run-pipeline-plan #123 #456 #789        # a list of issues (#NNN or URLs)
```

A plan file is a numbered list with one work item per line. Each item names its issues, then the literal marker `Change:` followed by a kebab-case change name, then an optional description after the dash. A runnable item without `Change:` doesn't parse. Items tagged `[INVESTIGATION]` or `[POLICY]` need no change name, because they are not run automatically:

```text
1. #42 Change: add-run-plan-command — Create /uf.run-pipeline-plan slash command
2. #55 [INVESTIGATION] Investigate CI flakiness in TestEmbeddedAssets
```

Before anything runs, it asks you to remove, convert, or defer each tagged item, then to confirm the ordered list. For a list of issues it also asks how to group them into PRs (one per issue by default).

For each item it delegates two commands to child sessions:

1. **`/uf.unleash`**, carrying the item's description and issues. The child routes the tier, runs the entry command, and runs the pipeline through the demo. It can run for up to 4 hours. A child that goes quiet for 10 minutes ends its wait: if it was waiting on a question, that is a gate timeout (below), and otherwise it counts as stalled and is re-run once from its last checkpoint. A second stall blocks the item. The 4-hour limit is only a backstop.
2. **`/uf.finale`**, only after the demo. The child stages the changes and prepares the commit message, then stops at the commit approval, where its wait ends after 5 quiet minutes or 10 minutes in total, whichever comes first. You either finish `/uf.finale` yourself on the feature branch, or answer the run's question so it carries out only the steps you approved.

### Pauses and Gates

Questions asked inside a child session can't reach you, so the child waits at the gate until it times out. The run surfaces gates in three ways:

- **Paused exits**: when `/uf.unleash` exits paused, the run shows the exit text word for word, marks the item `[BLOCKED: <variant>]`, and asks whether to re-run it after you act, skip it, or abort the run. A re-run resumes on the feature branch, except after a tier-routing pause, which starts fresh on `main`.
- **Spec review**: after every `/uf.unleash` run it checks whether a spec review is waiting on you. If one is, it shows every finding and the item stays blocked until you record a decision for each.
- **Timed-out gates**: you clear the gate on the feature branch, or the run picks up from the child's checkpoints. It still asks you before committing, pushing, or opening a PR.

### After the PR

The run checks that the PR body has a `Closes #N` line for each of the item's issues and adds any that are missing. An item is done only when its PR exists and CI is green; on red CI it asks whether to re-run `/uf.unleash`, leave the item blocked, or move on. Between items it returns to a clean `main`, and it never merges a PR.

### Where PRs Go {#where-prs-go}

From uf v0.26.0 ([unbound-force/unbound-force#1534](https://github.com/unbound-force/unbound-force/pull/1534)), the PR target comes from `/uf.finale`'s fork detection: when `origin` is a fork, `/uf.finale` asks whether to open the PR against the fork's parent or against your fork; otherwise it goes to `origin`. The rules that only make sense in the uf repository itself (syncing scaffold copies and removing a stray `internal/scaffold/AGENTS.md`) apply only when the project root contains `internal/scaffold/assets/`; every other project skips them.

In uf v0.25.0 and earlier, those rules always applied, and every PR targeted `unbound-force/unbound-force` from a hardcoded fork branch.

## New Feature (End-to-End) {#new-feature-end-to-end}

> For autonomous execution of this entire workflow in one command, use [`/uf.unleash`](#autonomous-pipeline-unleash). The manual flow below gives you step-by-step control over each stage.

A new feature moves through four stages: specify, implement, validate, and review. You run each stage yourself with slash commands, and each stage's output feeds the next.

### 1. Specify (You)

Write the specification and clarify ambiguities before any code is written.

- Create the specification: `/speckit.specify` (or `/opsx-propose <name>` for a smaller change)
- Provide acceptance criteria in Given/When/Then format
- Clarify ambiguities: `/speckit.clarify`

**Output**: Feature specification

### 2. Implement (Developer)

The [Developer (Cobalt-Crush)](/docs/getting-started/developer/) creates the technical plan and implements the feature.

- Generate the implementation plan: `/speckit.plan`
- Generate tasks: `/speckit.tasks`
- Run cross-artifact analysis: `/speckit.analyze`
- Validate checklists: `/speckit.checklist`
- Execute implementation: `/speckit.implement` or `/uf.cobalt-crush`
- For parallel work: use `/uf.unleash` which handles parallel task execution automatically
- Mark each task `[x]` in tasks.md as it completes
- Run tests after each phase checkpoint

**Output**: plan.md + tasks.md + code + tests

### 3. Validate (Tester)

[Gaze](/docs/getting-started/tester/) runs quality analysis on the implemented code.

- Analyze side effects: `gaze analyze --classify ./...`
- Assess test quality: `gaze quality ./...`
- Compute risk scores: `gaze crap ./...`
- Generate comprehensive report: `gaze report ./... --ai=opencode` (or `--ai=claude`)

**Output**: Quality report (contract coverage, CRAP scores, over-specification)

### 4. Review (Reviewer Council)

[The Divisor](/docs/team/the-divisor/) reviews the code through its specialized personas.

- Invoke the review council: `/uf.review-council`
- Review personas evaluate in parallel:
  - **Guard**: Intent drift, constitution alignment, zero-waste
  - **Architect**: Coding conventions, pattern adherence, DRY
  - **Adversary**: Security, resilience, error handling
  - **Testing**: Test architecture, coverage strategy, assertion depth
  - **SRE**: Release pipeline, dependency health, observability
  - **Curator**: Documentation gaps, blog/tutorial opportunities, website issue filing

If the council returns REQUEST CHANGES, address the findings and run the council again.

**Output**: Review verdict (APPROVE or REQUEST CHANGES)

When the council approves, run [`/uf.finale`](#end-of-branch-workflow-finale) to commit, push, and open the pull request.

### Knowledge Context

[Dewey](/docs/getting-started/knowledge/) provides context to every hero throughout the workflow. When Cobalt-Crush implements a feature, Dewey provides toolstack API documentation and implementation patterns from other repositories. When Gaze validates code quality, Dewey offers cross-repo quality baselines and known failure modes. When the Divisor reviews code, Dewey enriches convention pack context with actual framework documentation.

This context is automatic -- heroes query Dewey's MCP tools as part of their normal workflow. No additional steps are required from the operator.

Dewey operates on a [3-tier graceful degradation](/docs/getting-started/knowledge/#graceful-degradation) model: full semantic search when Dewey and Ollama are available, structured graph queries when only the knowledge graph is indexed, and direct file reads when Dewey is not configured. Every hero functions at all three tiers -- Dewey enriches the workflow but never blocks it.

## Issue Triage (`/uf.triage-issue`)

`/uf.triage-issue` evaluates a GitHub issue through 5 Divisor agents, each assessing the issue from a different perspective. The agents produce a consolidated triage recommendation with classification, severity, priority, and suggested labels.

```text
/uf.triage-issue 42
/uf.triage-issue owner/repo#42
```

### Triage Agents

| Agent          | Focus Area                                                        |
| -------------- | ----------------------------------------------------------------- |
| **Architect**  | Architectural impact, design implications, scope assessment       |
| **Adversary**  | Security risks, attack surface, resilience concerns               |
| **Guard**      | Intent alignment, scope discipline, duplicate detection           |
| **SRE**        | Operational impact, deployment risk, monitoring implications      |
| **Testing**    | Testability, regression risk, coverage gaps                       |

### Classification Categories

Each agent classifies the issue into one of 7 categories: **bug**, **feature**, **enhancement**, **question**, **opinion**, **duplicate**, or **needs-info**. The agents' assessments are aggregated into a final triage verdict with a consolidated severity, priority recommendation, and suggested labels.

### Human-Gated Label Mutations

Label changes are gated behind a confirmation prompt — the command never adds or removes labels on the issue automatically. After presenting the triage verdict, `/uf.triage-issue` asks for explicit approval before applying any label mutations to the GitHub issue.

## Swarm Coordination (`/forge`)

`/forge` orchestrates parallel task execution across isolated git worktrees. It decomposes a task into subtasks, spawns worker agents in separate worktrees, and coordinates their execution with file reservation to prevent conflicts. Use `/forge` when you have multiple independent tasks that can be implemented concurrently by separate agents.

```text
/forge "implement auth module and dashboard widget"
```

## Swarm Status (`/forge:status`)

`/forge:status` (a subcommand of `/forge`) checks the status of an active swarm execution. It reports progress for each spawned worker — including completion percentage, files touched, and any blockers — so you can monitor parallel work without switching between worktrees.

```text
/forge:status
```

## Work Item Management (`/org`)

`/org` queries and manages work items in the org database. It supports tasks, bugs, features, epics, and chores with priority scoring and dependency tracking. Use `/org` to list open items, filter by status or type, create new work items, or check what's ready to pick up next.

```text
/org                    # list open items
/org --ready            # show unblocked items
```

## Agent Inbox (`/inbox`)

`/inbox` checks the inter-agent communications inbox for messages from other agents in the swarm. Messages include progress updates, blockers, context broadcasts, and coordination signals. Use `/inbox` at session start to catch up on activity from parallel workers or previous sessions.

```text
/inbox
```

## Session Handoff (`/handoff`)

`/handoff` ends the current work session with structured handoff notes for the next session. It captures what was accomplished, what's in progress, any blockers encountered, and recommended next steps. The handoff notes are persisted so the next session can resume with full context.

```text
/handoff
```

## Bug Fix (Tactical)

For bug fixes and small changes, [`/uf.unleash`](#autonomous-pipeline-unleash) routes automatically — to the OpenSpec workflow for non-trivial fixes, or to the quick tier for trivial ones. The manual flow below gives you explicit control over each stage.

### 1. Propose

Create a change with proposal, design, and task artifacts in one step:

```text
/opsx-propose fix-auth-timeout
```

This creates `openspec/changes/fix-auth-timeout/` with:

- `proposal.md` -- What and why
- `design.md` -- Technical approach
- `tasks.md` -- Implementation steps

This creates an `opsx/fix-auth-timeout` branch and checks it out automatically. The `opsx/` prefix distinguishes OpenSpec branches from Speckit branches (`speckit/NNN-<short-name>`) in `git branch` output.

### 2. Implement

Invoke Cobalt-Crush to implement with convention pack adherence:

```text
/uf.cobalt-crush
```

`/uf.cobalt-crush` detects the active OpenSpec change and implements the tasks through the `cobalt-crush-dev` agent, which loads [convention packs](/docs/getting-started/developer/#convention-packs) and applies the project's coding standards. This gives you the quality enforcement that a bare `/opsx-apply` would skip. Before proceeding, it validates that you are on the correct `opsx/<name>` branch.

### 3. Review

Run the review council to validate the fix:

```text
/uf.review-council
```

The Divisor personas review the changes. Address any REQUEST CHANGES findings.

### 4. Archive

After the fix is merged, archive the change:

```text
/opsx-archive
```

Moves the change to `openspec/changes/archive/` with a date prefix for historical reference, then returns to the `main` branch.

## Code Review {#code-review}

The review council brings multiple specialized perspectives to every code review. Each persona has [exclusive ownership boundaries](/docs/team/the-divisor/#exclusive-ownership-boundaries) — a finding like "missing error handling" is raised by exactly one persona, not duplicated across multiple reviewers.

### Invoking the Council

```text
/uf.review-council
/uf.review-council 42    # optionally specify a PR number
/uf.review-council --full    # run every reviewer, whatever its scopes
```

The council discovers Divisor persona agents in `.opencode/agents/divisor-*.md` and runs the ones that apply to the change, in parallel. Two gates decide that. The reviewer manifest, `.uf/reviewer-capabilities.yaml`, must register the agent as a reviewer, and one of its scopes must match the change's categories. The adversary and the guard skip the second gate and review every change, the Curator follows a built-in rule instead of its scopes, and `--full` drops the gate for everyone. Content personas such as the Scribe, Herald, and Envoy never join the panel, and a discovered `divisor-*` agent with no entry in the reviewer manifest stops the review with a message naming the agent. See [Review Council Configuration](/docs/reference/configuration/#review-council-configuration) for the files that decide who reviews. When a PR number is provided, the council posts its consolidated findings as a GitHub PR review after the local review completes. Without a PR number, the review runs locally only. See the [Code Review Tutorial](/docs/getting-started/code-review-tutorial/#optional-post-to-github) for the full GitHub posting workflow.

### What Each Persona Evaluates

| Persona       | Focus Area                                                                               |
| ------------- | ---------------------------------------------------------------------------------------- |
| **Guard**     | Intent drift from the spec, constitution alignment, zero-waste mandate, scope discipline |
| **Architect** | Coding conventions per convention packs, architectural patterns, DRY, documentation      |
| **Adversary** | Security vulnerabilities, error handling, resilience, dependency risks                   |
| **Testing**   | Test architecture, coverage strategy, assertion depth, test isolation                    |
| **SRE**       | Release pipeline, dependency health, configuration, runtime observability                |
| **Curator**   | Documentation gaps, blog/tutorial opportunities, website issue filing                    |

> **Note**: The table above lists the 6 review personas with dedicated code review focus areas. Three additional content personas — Scribe (technical documentation), Herald (blog/announcements), and Envoy (public communications) — exist as agents but never join the review panel: `.uf/reviewer-capabilities.yaml` classifies them as `capability: content`, which review commands never run. The Curator carries documentation and content opportunities into the review instead.

### CI Gate (Phase 1a and 1b)

Before delegating to Divisor agents, the review council runs a two-phase CI gate:

**Phase 1a — CI Soft Gate with Causality Analysis**: Derives build, test, vet, lint, and vulnerability check commands from `.github/workflows/` files and executes them locally. When a check fails, the council determines whether the failure is *new* (introduced by your branch) or *pre-existing* (already broken on `main`):

| Your Branch | `main` Baseline | Classification | Effect |
| ----------- | --------------- | -------------- | ------ |
| Fail | Pass | **New failure** | Blocks the review — fix before proceeding |
| Fail | Fail | **Pre-existing** | Informational only — does not block |
| Fail | No data | **Unknown** | Treated as new (conservative) |

To establish the `main` baseline, the council uses a two-tier strategy:

1. **GitHub CI API** — checks recent CI results for the `main` branch via the GitHub API. This is fast and requires no local work.
2. **Git worktree fallback** — if the API returns no data (no recent runs, no `gh` CLI, private repo restrictions), the council creates a temporary worktree of `main`, runs the same commands locally, and compares results. The worktree is cleaned up automatically.

Pre-existing failures appear in an informational section of the council report. They are visible but do not count toward the verdict. New failures (regressions your branch introduced) remain blocking — the review stops before invoking Divisor agents.

**Phase 1b — Conditional Gaze Quality Analysis**: If Gaze is installed, runs `gaze report` to generate CRAP scores, contract coverage, and quality findings. The results are passed as context to Divisor agents — the Testing persona uses Gaze data as evidence for coverage assessment. If Gaze is not installed, Phase 1b is skipped with an informational note.

### The Review Loop

1. Phase 1a CI gate must pass (only new failures block — pre-existing failures are informational)
2. The registered reviewers run in parallel and return APPROVE or REQUEST CHANGES
3. If any reviewer returns REQUEST CHANGES, the developer addresses the findings
4. The reviewers re-review after fixes
5. This loop repeats up to 3 iterations
6. After 3 iterations without full approval, the issue escalates to human review

### Verdict

The council returns **APPROVE** only when every reviewer that ran approves. A single REQUEST CHANGES means the council verdict is REQUEST CHANGES. When all reviewers approve but one or more include advisory findings (LOW-severity observations), the verdict is **APPROVE WITH ADVISORIES**. A registered reviewer whose agent file is missing is skipped and noted in the report as a stale manifest entry; it doesn't block the verdict. An agent file with no manifest entry is the opposite case, and it stops the review before any reviewer runs (see [Invoking the Council](#invoking-the-council)).

When posting to GitHub via `/uf.review-council N`, the council verdict maps to a GitHub review event: APPROVE maps to `APPROVE`, REQUEST CHANGES maps to `REQUEST_CHANGES`, and APPROVE WITH ADVISORIES maps to `COMMENT` (ensuring advisory findings are visible on the PR without blocking merge).

### GitHub Review Posting

After the council reaches a verdict, it can post the consolidated findings as a GitHub PR review. This bridges local review quality with the PR conversation on GitHub.

```text
/uf.review-council [PR-number]
```

The optional PR number argument targets a specific PR. If omitted, the council auto-detects the open PR for your current branch.

**How it works**:

1. The council completes its normal review (CI gate + Divisor personas)
2. If a PR is detected, the council offers to post findings as a GitHub review
3. All reviewer findings are aggregated into a single review with per-reviewer sections
4. The council asks for **human confirmation** before posting — it never posts automatically

**Verdict mapping**:

| Council Verdict | GitHub Review State | When |
| --------------- | ------------------- | ---- |
| APPROVE | `APPROVE` | All reviewers approve |
| REQUEST CHANGES | `REQUEST_CHANGES` | Any reviewer returns REQUEST CHANGES with HIGH/CRITICAL findings |
| Mixed (LOW/MEDIUM only) | `COMMENT` | Findings exist but none are HIGH or CRITICAL |

**Pre-posting checks**: Before offering to post, the council verifies the PR exists, the branch matches, and you have write permissions to the repository.

**Graceful degradation**: If the `gh` CLI is not installed, the PR is not found, or permissions are insufficient, the review proceeds normally without posting. The council report is still displayed locally — GitHub posting is an optional enhancement, not a requirement.

### Post-PR Review (`/uf.review-pr`)

`/uf.review-pr` is the post-PR counterpart to `/uf.review-council`. Where `/uf.review-council` reviews code locally before a PR exists, `/uf.review-pr` reviews a pull request after it has been created — using CI results, PR metadata, and the full diff.

```text
/uf.review-pr        # auto-detect PR from current branch
/uf.review-pr 42     # review a specific PR by number
```

**Requires**: The `gh` CLI must be installed and authenticated (`gh auth login`).

#### How It Works

1. **Resolve PR** — auto-detects the open PR for the current branch, or accepts a PR number as argument
2. **Fetch metadata** — retrieves PR title, description, changed files, and branch info via `gh`
3. **CI check results** — fetches CI/CD check status and classifies any failures
4. **Local tool pre-flight** — runs project-specific tools (linters, tests) only for checks not already covered by CI
5. **Scoped diff** — fetches the PR diff, skipping lock files, auto-generated code, and binary files
6. **Locate spec** — finds the associated specification (Speckit or OpenSpec) for intent alignment
7. **AI review** — applies judgment to what deterministic tools cannot check: alignment, security, and constitution compliance
8. **Report** — structured output with severity-classified findings

**Verdict posting for all outcomes**: The verdict posting step runs for every review outcome — APPROVE, REQUEST_CHANGES, and COMMENT verdicts are all posted to the PR. Previously, verdict posting was skipped when a review had only MEDIUM/LOW findings or zero findings. Now, clean reviews receive an explicit APPROVE post on the PR, giving the author clear signal that the review passed.

#### CI Causality Analysis

When CI checks fail, `/uf.review-pr` determines whether each failure was caused by the PR or is a pre-existing issue on the base branch:

| Base Branch | PR Check | Classification |
|-------------|----------|----------------|
| Pass | Fail | **PR-caused** — the PR introduced the failure |
| Fail | Fail | **Pre-existing** — failure exists independently of the PR |
| No data | Fail | **Unknown** — treated as PR-caused (conservative) |

**PR-caused failures** are reported as HIGH or CRITICAL findings with the specific change that likely caused the failure.

**Pre-existing failures** are reported separately and do not block the PR verdict. After the review, `/uf.review-pr` offers to create a fix branch (`fix/pr-<N>-<check-name>`) with a proposed resolution for each pre-existing failure. This fix branch is created locally with user confirmation — you must approve the branch creation before it proceeds, then review and push when ready. The fix branch offer includes a dirty-tree guard (won't create if uncommitted changes exist) and a collision check (won't overwrite an existing branch).

See the [Code Review Tutorial](/docs/getting-started/code-review-tutorial/#step-3-post-pr-review-with-review-pr) for a full walkthrough with example output.

#### In-line PR Comments

If HIGH or CRITICAL findings are found, `/uf.review-pr` offers to post them as in-line comments on the PR so the author sees them in context. Comments are always shown for your approval before posting. A cap of 15 in-line comments prevents noisy reviews — findings beyond the cap are consolidated into a summary comment.

#### Re-reviews: Light Check or Full Council

When you run `/uf.review-pr` again after fixes are pushed, it first calls the `resolve_review_mode` tool. The tool picks a **light check** only when all of these hold:

- You reviewed an earlier commit of the PR, and that commit is still an ancestor of the head (no rebase)
- The push is at most 200 changed lines, with no file added, removed, renamed, or copied
- No sensitive path changed: workflows and settings under `.github/`, `AGENTS.md`, the constitution, the convention packs, or any path naming auth, tokens, secrets, or credentials
- The earlier review had no CRITICAL finding, and no check is failing

Anything else, including any input the tool cannot read, gets the full council. The light check dispatches no reviewers: it verifies each earlier CRITICAL, HIGH, and unlabeled finding against the head code, reads only the new commits, and approves when everything is fixed. A new CRITICAL or HIGH problem in the new commits hands the review over to the full council before anything is posted.

Either way, the re-review resolves the threads of earlier inline findings it now judges fixed, or whose rebuttal it accepts. It only resolves threads its own account opened; threads from human reviewers stay open for `/uf.address-feedback`. It ends with `Unresolved threads (all): N` for the whole PR, or `unknown`.

#### `/uf.review-council` vs `/uf.review-pr`

| Aspect | `/uf.review-council` | `/uf.review-pr` |
|--------|-------------------|-------------|
| **When** | Before the PR — during implementation | After the PR — during review |
| **Scope** | Full codebase review against AGENTS.md | Single PR review against spec and PR intent |
| **Agent model** | Up to 6 Divisor review personas in parallel, by default | Single agent with structured phases |
| **CI integration** | Runs CI commands locally (Phase 1a) | Reads CI results from the PR, runs local tools only for gaps |
| **Output** | APPROVE / REQUEST CHANGES verdict | Structured report with severity-classified findings |
| **Fix offering** | Iterates fixes in-session (up to 3 rounds) | Offers fix branches for pre-existing CI failures |
| **Gaze integration** | Phase 1b quality analysis (if available) | Not included — uses CI results instead |

**Decision guide**: Use `/uf.review-council` while developing (before pushing), use `/uf.review-pr` after the PR is open. They complement each other — `/uf.review-council` catches issues early, `/uf.review-pr` validates the PR in context with CI data.

### Address Review Feedback (`/uf.address-feedback`) {#address-review-feedback-ufaddress-feedback}

After reviewers post findings on your PR, `/uf.address-feedback` works through them:

```text
/uf.address-feedback        # auto-detect PR from current branch
/uf.address-feedback 42     # address feedback on a specific PR
```

The command runs four phases:

1. **Ingest** — fetches the unresolved review threads, groups threaded conversations, and identifies each reviewer's authority
2. **Assess** — classifies each item as data-driven or subjective against project conventions. Complex CRITICAL and HIGH items can be escalated to Divisor agents; MEDIUM and LOW items are always assessed directly
3. **Triage** — presents each item for your decision
4. **Execute** — commits fixes, runs the pre-flight checks, pushes, files issues, posts replies, and resolves the addressed threads

#### Severity Sets the Options

The command changes code only for CRITICAL and HIGH findings. Each item's severity comes from the label the reviewer gave it; an item with no label, such as most human comments, counts as HIGH.

| Item | Triage options | Changes code? |
|------|----------------|---------------|
| CRITICAL, HIGH, or no label | Accept, Modify, Reject, Ask | Accept and Modify do |
| MEDIUM or LOW | File issue, Reply, Ask | Never in this run |

**File issue** opens a GitHub issue for the finding and replies with the link. **Reply** acknowledges the finding and says why it is not changed here. After the replies are posted, the command offers to resolve the threads of Accept, Modify, File issue, and Reply items, so they do not start another feedback run. Reject and Ask threads stay open, with one exception: if the same reviewer approves the PR after your reply, the command points out the thread and asks whether to resolve it (the answer defaults to No). The run ends with `Unresolved threads (all): N` for the whole PR, or `unknown` when the thread state can't be fetched.

#### Pre-flight Instead of a Second Council

Before pushing, the command runs the `pre-flight` skill in hard-gate mode, the same checks `/uf.unleash` gates on. A failing check is fixed in a new commit and the checks run again, up to 3 attempts; if they still fail, nothing is pushed. The command does not run `/uf.review-council`: the `/uf.review-pr` re-review that follows is the cycle's one council, or a light check when the push qualifies.

Dewey learnings the command stores stay untracked and reach `main` through a separate `chore/dewey-learnings-*` PR, never on the PR branch.

See [A Converging Review and Feedback Cycle](/docs/tutorials/converging-review-cycle/) for one PR walked through review, feedback, and a light re-review.

## Fix Failing CI (`/uf.fix-ci`) {#fix-failing-ci-fix-ci}

When checks fail on an open PR, `/uf.fix-ci` diagnoses each failure from its logs and carries the repair through, asking before every change:

```text
/uf.fix-ci        # auto-detect PR from current branch
/uf.fix-ci 42     # fix CI on a specific PR
```

It gives each failing check exactly one cause, with an excerpt from the log or the PR's state as evidence:

| Cause | Evidence | Next step |
|-------|----------|-----------|
| Conflict | GitHub reports the PR conflicts with its base | Rebase first |
| Stale branch | The PR is behind its base, or newer base commits explain the errors | Rebase first |
| Code failure | A compile, test, or lint error in code the PR changed | Fix loop |
| Flaky or infra | A runner or network failure, or a test the repository documents as flaky | Offer a rerun |

The causes are tested in that order, except that an error the PR itself introduced is always a code failure, since a rebase won't fix it.

- **Rebase, never merge**: for a conflicted or stale branch it asks before rebasing onto the base branch, and it never offers to merge the base in. After a rebase, every push uses `--force-with-lease`.
- **Gated fix loop**: it shows a fix plan and asks whether to proceed, pause, or abort. Fixes are `fix:` commits that touch only files in the plan, and `/uf.review-council` must approve them before anything is pushed. If the council requests changes, the loop goes again. After 3 attempts, counted across resumed sessions, it stops without pushing; running the command again starts a fresh count.
- **Reruns**: for flaky or infra failures it asks before rerunning just the failed jobs, with no code change.
- **Final check**: it waits for CI to finish (15 minutes by default) and reports either green or the checks still failing, along with what it did.

It never merges, approves, or closes the PR.

## Resolve a Conflicted PR (`/uf.rebase-pr`) {#resolve-a-conflicted-pr-rebase-pr}

`/uf.rebase-pr` resolves a merge conflict on an open PR, so it can be merged with a rebase once approved:

```text
/uf.rebase-pr 42
```

The PR number is required. The command checks out the PR's branch, rebases it onto the base branch, and resolves the conflicts, keeping the author's intent and touching only the conflicted files. If a conflict is ambiguous, it stops and offers to abort the rebase rather than guess. It pushes with `--force-with-lease`, leased on the head commit the PR reported before the rebase, so it stops if someone else pushed in the meantime. Then it checks that GitHub reports the PR as mergeable.

For a PR from a fork, it works out which remote is the base repository and which holds the branch rather than assuming `origin`, and it pushes only to the PR's own branch. It does nothing when the PR has no conflicts, and it never merges, approves, or closes the PR.

Use `/uf.rebase-pr` when the only problem is a conflict. `/uf.fix-ci` also rebases, but as one step in repairing failed checks.

## Project Context Management (`/uf.agent-brief`)

`/uf.agent-brief` manages the AGENTS.md lifecycle — the project briefing that AI coding agents read at the start of every session. AGENTS.md is the API contract between humans and AI agents: it tells agents how to build, test, and lint the project, what conventions to follow, and what constraints to respect.

```text
/uf.agent-brief           # auto-detect: create if missing, audit if exists
/uf.agent-brief create    # force create mode (overwrite existing)
/uf.agent-brief audit     # force audit mode (read-only evaluation)
```

### Create Mode

When no AGENTS.md exists (or forced with `create`), `/uf.agent-brief` analyzes the project and generates a complete AGENTS.md from actual project signals:

**Project signals analyzed**:
- `go.mod`, `package.json`, `Cargo.toml`, `pyproject.toml` — language and dependencies
- `Makefile`, `.github/workflows/` — build, test, lint commands (CI files are the source of truth)
- `.golangci.yml`, `ruff.toml`, `.eslintrc*` — linter configuration
- `README.md`, `LICENSE`, `.git/config` — project description and context
- `.specify/memory/constitution.md`, `specs/`, `openspec/` — governance and spec framework

The generated file has two tiers:
- **Tier 1 sections** (filled from project data): Project Overview, Build & Test Commands, Project Structure, Code Conventions, Technology Stack
- **Tier 1C sections** (context-sensitive, only generated when triggers are detected): Constitution/Governance, Specification Framework
- **Tier 2 sections** (stubs with TODO guidance): Architecture, Testing Conventions, Git & Workflow, Behavioral Constraints

The generated content is always shown for review before writing. Tier 2 stubs include detailed comments explaining what to fill and why it matters.

### Audit Mode

When AGENTS.md already exists, `/uf.agent-brief` evaluates it against a section taxonomy and produces a quality score.

**5-tier scoring rubric**:

| Score | Criteria |
|-------|----------|
| **Excellent** | 5/5 Tier 1 + 4/4 Tier 2 + all applicable Tier 1C |
| **Strong** | 5/5 Tier 1 + 2-3/4 Tier 2 |
| **Adequate** | 4-5/5 Tier 1 |
| **Weak** | 2-3/5 Tier 1 |
| **Missing** | 0-1/5 Tier 1 |

If Tier 1C sections are applicable (triggers detected) but missing, the score is downgraded by one level.

The audit report includes section coverage, quality metrics (line count, build code blocks, staleness checks), and specific improvement suggestions with generated content for missing sections. You can apply suggestions interactively.

### Doctor Integration

`uf doctor` includes 11 deterministic structural checks for AGENTS.md quality as part of its 7-area health check. These checks verify section presence, build code blocks, directory tree accuracy, constitution references, and spec framework documentation — the same checks that `/uf.agent-brief audit` runs, available as a quick pass/warn/fail diagnostic.

## Environment Setup

The one-time setup for a new developer or a new project.

### 1. Install the CLI

Install `uf` (short for `unbound-force`):

```bash
brew install unbound-force/tap/unbound-force
```

### 2. Run Setup

```bash
uf setup
```

This installs the full toolchain in one command:

- **Core tools** -- OpenCode (AI coding environment), Gaze (quality analysis), GitHub CLI
- **Development tools** -- Node.js, OpenSpec CLI, Replicator (multi-agent coordination)
- **Knowledge layer** -- Ollama (local model runtime), Dewey (semantic search), IBM Granite embedding model, Dewey workspace initialization and index build
- **Project scaffolding** -- `uf init` to deploy agents, commands, convention packs, templates, and project configuration

Setup detects your platform and version managers (goenv, nvm, fnm, Homebrew, dnf) and installs through them. On Fedora/RHEL without Homebrew, tools like Podman install via `dnf` and tools without native packages (Ollama, DevPod) fall back to their official curl installers with an interactive confirmation prompt. Use `--dry-run` to preview what would be installed without making changes.

If you previously ran `uf setup` before v0.5.0, re-run it to pick up the new tools (GitHub CLI, OpenSpec CLI, Ollama, and Dewey). Existing installations are detected and skipped.

After setup completes, add these environment variables to your shell profile (e.g., `~/.zshrc` or `~/.bashrc`) for embedding model alignment between the swarm and Dewey:

```bash
export OLLAMA_MODEL=granite-embedding:30m
export OLLAMA_EMBED_DIM=256
```

`uf setup` sets these during installation, but they must be in your shell profile for processes spawned outside of setup (e.g., `dewey serve`, manual `replicator init`).

Dewey is optional -- all heroes function without it. See the [knowledge retrieval guide](/docs/getting-started/knowledge/) for source configuration and OpenCode integration.

As the final step of setup, `uf init` scaffolds your project files and performs sub-tool initialization: it creates `.uf/config.yaml` for [project configuration](/docs/reference/configuration/), runs `dewey init` + `dewey index --no-embeddings` when Dewey is available (embedding generation is deferred for faster initialization — run `dewey index` separately afterward to generate embeddings for semantic search), installs the full Speckit framework through `specify init` when `specify` is available, and configures `opencode.json` with Dewey MCP server and Replicator MCP server entries when those tools are detected.

### 3. Verify

```bash
uf doctor
```

Doctor checks 7 areas and shows pass/warn/fail for each with platform-appropriate install hints (e.g., `dnf install` on Fedora/RHEL, `brew install` on macOS). Fix any failures by copying the suggested command from the output.

### 4. Start Working

Open OpenCode and start with the Speckit pipeline for a new feature:

```text
/speckit.specify
```

Then run the full autonomous pipeline:

```text
/uf.unleash
```

## `uf setup` / `uf init` Lifecycle {#uf-setup-uf-init-lifecycle}

The [Environment Setup](#environment-setup) section above covers the quick path: install, setup, verify, start. This section explains what `uf setup` and `uf init` actually do under the hood -- useful when troubleshooting, re-initializing an existing project, or understanding how the toolchain is assembled.

### `uf setup`: Install Cascade

`uf setup` installs the [four tool categories](#2-run-setup) listed in the Environment Setup section above, in order. As a final step, `uf init` runs automatically to scaffold the project.

Setup detects your platform and adjusts the installation method accordingly:

- **macOS with Homebrew**: installs via `brew install` where packages are available
- **Fedora/RHEL with dnf**: installs via `dnf` for tools available in Fedora repos (e.g., Podman). Tools without native packages (Ollama, DevPod) fall back to their official curl installers with an interactive confirmation prompt
- **Other platforms**: falls back to curl-based installers or version manager installs (goenv, nvm, fnm)

Existing installations are detected and skipped. Use `--dry-run` to preview what would be installed without making changes.

#### RPM Version Resolution (Fedora/RHEL)

On dnf-based systems, `uf setup` resolves companion tool versions (Gaze, Replicator) independently. Rather than using the `uf` binary's own build-time version for all companion RPM URLs -- which could cause 404 errors when tool versions diverge -- each companion tool's latest release is resolved independently via `gh release view`. The resolved tag is validated for repository format, semver format, and length bounds.

This means `gh` CLI must be installed before Gaze and Replicator on dnf-based systems. `uf setup` handles this ordering automatically, but if you see RPM 404 errors during manual installation, verify that `gh` is installed and has network access.

### `uf init`: Project Scaffolding

`uf init` is the final step of `uf setup`. It can also be run independently to initialize or re-initialize a project. It:

- Creates `.uf/config.yaml` for [project configuration](/docs/reference/configuration/)
- Deploys agents, commands, convention packs, and templates into the project
- Refreshes `.opencode/package.json`, keeping runtime dependencies you added (see [Plugin Dependencies](#plugin-dependencies))
- Performs sub-tool initialization (see below)
- Warns about stale command references (see below)

Init is idempotent -- running it multiple times on the same project is safe.

### `/uf.init`: Customizing Other Tools' Files {#uf-init-customizations}

Some customizations edit files that other tools own, such as the Speckit commands `specify init` creates, so the `uf` binary doesn't make them. Run the `/uf.init` slash command in OpenCode after `uf init` to apply them. It adds branch enforcement and Dewey context to the OpenSpec skills and commands, injects guardrails and STOP HERE blocks into the Speckit commands, deduplicates scaffold comments, and cleans up legacy `unbound/packs/` directories. Re-run it after `uf init` or `uf setup`, after updating the OpenSpec CLI, and after upgrading `uf`. It is idempotent too, and branch enforcement and guardrail injection are separate checks, so partial re-runs complete correctly.

#### Guardrail Injection

`/uf.init` injects a `## Guardrails` section into all nine Speckit commands, in four variants:

- **Spec-phase** (`speckit.specify`, `clarify`, `plan`, `tasks`, `analyze`, `checklist`) -- write only spec artifacts in the feature directory, and leave implementation until the plan is reviewed
- **`speckit.implement`** -- writes source code, scoped to the active task group, and runs `/uf.review-council` before completing implementation
- **`speckit.constitution`** -- writes only the constitution and the `.specify/templates/` files
- **`speckit.taskstoissues`** -- creates GitHub issues only in the current repository and writes no local files

Every variant except `taskstoissues` also tells the agent to consult the project constitution (`.specify/memory/constitution.md`) and search Dewey (`dewey_semantic_search`) for prior context first. Only `speckit.implement` calls for the review council.

On re-runs, `/uf.init` self-corrects: if an existing Guardrails section is missing any of its variant's markers, such as the constitution and Dewey references, it replaces the section with the current one. Upgrading `uf` and re-running `/uf.init` updates your guardrails without manual edits.

### Sub-tool Initialization

After scaffolding, `uf init` initializes companion tools concurrently. Five sub-tools -- Dewey, Gaze, Replicator, Specify, and OpenSpec -- are initialized in parallel via independent goroutines, reducing wall-clock time from ~90-120 seconds (sequential) to ~30-60 seconds.

Sub-tools are divided into two groups:

| Group | Tools | Notes |
| ----- | ----- | ----- |
| **Group A** | Dewey | Handles indexing and embedding generation. Receives `--no-embeddings` during init to avoid blocking. |
| **Group B** | Specify, Replicator, OpenSpec, Gaze | Specify runs `specify init --here --integration opencode --offline --force` and OpenSpec runs `openspec init --tools opencode`; Replicator and Gaze take no flags. |

Dewey indexing no longer blocks other tool initialization. When Dewey is available, `uf init` runs `dewey init` + `dewey index --no-embeddings`. For full embedding generation, run `dewey index` separately after init completes.

To decide whether a Group B tool is already set up, `uf init` checks for a sentinel path: a file or directory that only that tool creates. A tool whose sentinel exists is skipped and shows as "already configured" in the init summary. Specify's sentinel is `.specify/scripts`.

- **Fresh project**: `uf init` writes the starter constitution to `.specify/memory/` before the sub-tools run, so `.specify/` already exists. Specify runs with `--force` so that it installs into that directory anyway. uf verified against specify 1.1.0 that `--force` merges into the directory rather than overwriting it, so the constitution is kept and you get the full Speckit framework (scripts, templates, and commands) alongside it. Older specify releases weren't tested, so upgrade specify first, or check `.specify/memory/constitution.md` after init.
- **Existing Speckit install**: `.specify/scripts` exists, so Specify is skipped and reported as "already configured". Your files are untouched unless you run `uf init --force`.

Before v0.21.0 the sentinel was `.specify/` itself, so the starter constitution alone counted as an install and Speckit was silently skipped. To keep a constitution-only `.specify/`, set `setup.tools.specify.method: skip` in `.uf/config.yaml`.

### Re-initialization (`--force`)

`uf init --force` re-initializes all sub-tools across both Group A and Group B. This is useful when a tool's configuration has become corrupted, or after upgrading `uf` to pick up new init steps.

Without `--force`, init only initializes tools that have not been initialized before. With `--force`:

- All sub-tools are re-initialized regardless of current state
- Tools that support `--force` receive the flag via their CLI
- The init summary shows "re-initialized" vs. "initialized" for each tool to distinguish fresh vs. forced initialization

Prior to v0.16.0, `--force` only re-initialized Group A (Dewey), silently skipping Group B tools. This was fixed so that `--force` now covers all sub-tools.

### Stale Command Warnings

After the `uf.*` namespace migration, `uf init` scans the agent files in `.opencode/agents/` and the root `AGENTS.md` for old command names, and lists each one with its replacement:

```text
⚠  Stale command references in project files:
    <file>: /<old command> → /<new command>
```

For example, a pre-migration `review-council` reference in `AGENTS.md` maps to its `/uf.review-council` replacement.

The check only warns. The root `AGENTS.md` is yours, so neither `uf init` nor `uf init --force` changes it, and a plain `uf init` leaves agent files alone too. `uf init --force` does reset the agent files uf ships to uf's versions, which clears their old names but discards any edits you made; agent files uf doesn't ship are never touched. Otherwise, update the flagged references by hand. Names already migrated, such as `/uf.review-council`, are not flagged.

### Plugin Dependencies {#plugin-dependencies}

`.opencode/package.json` is tool-owned, but `uf init` merges its `dependencies` instead of replacing them, so a runtime dependency you add for a repo-local plugin survives a re-run:

- Packages uf ships are added if missing and reset to uf's pinned version if they have drifted.
- Packages uf doesn't ship are kept exactly as written. The block is sorted, so re-running changes nothing.
- `devDependencies` you declare are kept as well.
- Every other field, including `overrides`, `engines`, and `name`, follows uf's shipped `package.json`, so an override you add is dropped.
- A `package.json` that isn't valid JSON is replaced with uf's.

`uf doctor` compares only the packages uf ships against what is installed, so your own packages are never reported as drift. A package uf stops shipping in a later release stays in your `package.json` until you remove it.

### Troubleshooting

**Dewey indexing hangs on `uf init --force`**: The `--force` flag passes `--no-embeddings` to Dewey's index command, so Dewey should not trigger full embedding generation during init. If Dewey appears to hang, it may be performing the initial workspace indexing on a large repository (~2300+ pages). Wait for it to complete, or cancel and run `dewey index` separately with `--no-embeddings` to skip the embedding generation pass. For full embedding generation (required for semantic search), run `dewey index` independently after init completes -- this runs Ollama with the Granite embedding model and can take several minutes depending on workspace size.

**Stale command references after upgrade**: After upgrading `uf`, run `uf init` to trigger the stale command reference scan. If warnings appear, update the referenced files to use the `uf.*` namespace. Each warning names the file, the old command, and its replacement.

**RPM 404 errors on Fedora/RHEL**: If `uf setup` fails to download companion tool RPMs, verify that `gh` CLI is installed and has network access. Each companion tool's version is resolved independently via `gh release view`, so a missing or unauthenticated `gh` CLI will cause resolution failures. Run `gh auth status` to check authentication, and `gh release view --repo unbound-force/<tool>` to test version resolution manually.

## Next Steps

- [Developer Guide](/docs/getting-started/developer/) -- Daily workflow, Speckit, Replicator, and Cobalt-Crush
- [Tester Guide](/docs/getting-started/tester/) -- Gaze quality analysis and CI integration
