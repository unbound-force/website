---
title: "Adding a Custom Reviewer"
description: "Register your own Divisor reviewer with the review council, give it a model, and keep it across uf init re-runs."
lead: "The review council finds any Divisor agent in your project. Three files decide whether it reviews, which changes it looks at, and which model it runs on."
slug: "custom-reviewer"
date: 2026-12-16T00:00:00+00:00
draft: false
weight: 75
toc: true
---

## What You'll Build

You'll add a `divisor-perf` reviewer that looks at dependency and CI changes for performance problems, then run it on a model of your choosing. Along the way you'll touch the three files that register a reviewer:

| File                               | Decides                                         | Owner |
| ---------------------------------- | ----------------------------------------------- | ----- |
| `.opencode/agents/divisor-perf.md` | What the reviewer checks                        | You   |
| `.uf/reviewer-capabilities.yaml`   | Whether it reviews, and which changes it covers | Team  |
| `.uf/review-matrix.yaml`           | Which runs it gets, on which profiles           | Team  |

Plain `uf init` re-runs leave all three alone. Only `uf init --force` resets the two `.uf/` files to uf's versions, and it never touches an agent file uf doesn't ship.

You need a project that has been through `uf init`. The [review council configuration reference](/docs/reference/configuration/#review-council-configuration) describes every field used here.

## 1. Write the Agent

Create `.opencode/agents/divisor-perf.md`. The name must start with `divisor-`. Reviewers read code but don't change it, so deny edits, shell, and web access:

```markdown
---
description: "Performance reviewer — flags slow paths, heavy dependencies, and CI time regressions."
mode: subagent
temperature: 0.1
permission:
  edit: deny
  bash: deny
  webfetch: deny
---

# Role: The Perf Reviewer

You review changes for performance regressions: new dependencies that add
startup cost, hot loops that allocate, and CI steps that add minutes.
Report each finding with a severity (CRITICAL, HIGH, MEDIUM, or LOW),
the file and line, and a suggested fix.
```

Copy the review-mode structure from one of the shipped agents, such as `divisor-guard.md`, to match the output format the council expects.

## 2. Register It

Run `/uf.review-council` now and the review stops before any reviewer runs:

```text
discovered agent divisor-perf has no reviewer-manifest entry.
Remediation: add an entry for divisor-perf to .uf/reviewer-capabilities.yaml ...
```

The reviewer manifest in that message is `.uf/reviewer-capabilities.yaml`. The council refuses to guess what an unknown reviewer covers, so add an entry there:

```yaml
- agent: divisor-perf
  capability: review
  scopes: [dependencies, ci-cd]
```

`capability: review` makes it a reviewer. `content` agents never review. `scopes` decides when it runs: only for changes whose categories include `dependencies` or `ci-cd`, unless you ask for a full-panel review with `/uf.review-council --full`. The allowed scopes are `security`, `cli-ux`, `test-quality`, `documentation`, `ci-cd`, `dependencies`, and `standard`. The file is validated when it loads, so a misspelled scope stops the review with a schema error.

Change a `go.mod` or a workflow file and run the council again. `divisor-perf` now joins the panel. It runs once on your session's model, because the matrix doesn't mention it yet.

## 3. Give It a Model

To run `divisor-perf` on a profile, list it in `advisor` for each mode where it should, in `.uf/review-matrix.yaml`, and optionally give it its own profile in `always`:

```yaml
always:
  divisor-adversary: heavy
  divisor-sre: lightweight
  divisor-perf: lightweight

advisor:
  code:
    - divisor-adversary
    # ...the other shipped agents...
    - divisor-perf
```

Profiles in the tracked matrix usually carry no model. That keeps model choices out of the team's file. Each developer sets their own models in the gitignored `.uf/review-matrix.override.yaml`:

```yaml
profiles:
  lightweight:
    model: provider/small-model-id
```

The override accepts only `profiles.<name>.model` and `profiles.<name>.variant`, so it can't change who reviews.

## 4. Run It Twice (Optional)

For a second opinion on a different model, give `divisor-perf` explicit runs. Explicit runs replace the advisor run for that mode and execute in the order listed:

```yaml
runs:
  code:
    divisor-perf:
      - profile: lightweight
      - model: provider/other-model-id
        variant: high
```

An explicit run never falls back to the session's model. If `lightweight` has no model in the matrix or your override, the review comes back inconclusive instead of running on the wrong model. The `limits` block still applies: at most 3 runs per persona, 24 in total, and 16 personas.

## 5. Check That It Survives

Run `uf init` again. Your agent file, capability entry, and matrix changes are all still there, because plain re-runs never overwrite these files.

`uf init --force` is different: it resets `.uf/review-matrix.yaml` and `.uf/reviewer-capabilities.yaml` to uf's versions. Your agent file stays, so the next review stops with the missing-entry message from step 2 until you add the entry back. The override file is never touched.

One trade-off of owning these files: when a uf release changes the shipped capability list, plain re-runs don't bring the change into your copy. Compare against the release notes after upgrading.

## Next Steps

- [Review Council Configuration](/docs/reference/configuration/#review-council-configuration) -- every matrix and capability field
- [Common Workflows: Code Review](/docs/getting-started/common-workflows/#code-review) -- how the council runs and reports
- [A Converging Review and Feedback Cycle](/docs/tutorials/converging-review-cycle/) -- the review commands on a real PR
