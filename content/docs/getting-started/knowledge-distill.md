---
title: "Distilling Knowledge with Dewey"
slug: "knowledge-distill"
description: "Turn stored learnings into reviewed knowledge articles with Dewey's distill pipeline — interactively with /dewey-distill, or on a schedule with /dewey-distill-auto."
lead: "Agents store learnings every session. Distilling turns them into compiled articles a human has reviewed — interactively, or as rolling review PRs on a schedule."
date: 2026-12-10T00:00:00+00:00
draft: false
weight: 81
toc: true
---

> This page reflects Dewey v3.16.4. It builds on [Knowledge Retrieval with Dewey](/docs/getting-started/knowledge/), which covers learnings, `dewey compile`, and [trust tiers](/docs/getting-started/knowledge/#trust-tiers).

## Two Ways to Distill

Learnings stored with `store_learning` are an append-only log, always at the `draft` tier. Distilling compiles them into articles under `.uf/dewey/compiled/` and gets a human to vouch for the result. Dewey offers two commands for it:

| Command               | Runs                         | Agent       | Ends with                                                        |
| --------------------- | ---------------------------- | ----------- | ---------------------------------------------------------------- |
| `/dewey-distill`      | Interactively, in OpenCode   | `curator`   | Pages you chose promoted to `validated` on your branch, for a PR |
| `/dewey-distill-auto` | Unattended, from a scheduler | `distiller` | Rolling per-theme review PRs at `tier: draft`                    |

Both talk to the running Dewey MCP server, and neither command writes a `validated` tier that git hasn't vouched for: an article becomes `validated` only after a promotion merges to the default branch.

Both commands and both agents are scaffolded into `.opencode/` by `dewey init` (see [Scaffolded Commands and Agents](/docs/getting-started/knowledge/#scaffolded-commands-and-agents)).

## Interactive Distill: `/dewey-distill`

`/dewey-distill` runs lint → compile → curate → verify → promote through the running MCP server, stopping twice for a human decision.

```text
/dewey-distill
```

### Stages

1. **Startup gate.** Runs `dewey gate auto-answer` and stops on anything but a pass. The gate refuses when an auto-answer plugin is configured to answer the `curator` agent's questions, or when that configuration can't be verified, so the two decisions below always reach a human.
2. **Lint.** Reports quality findings, including [anchor drift](/docs/getting-started/knowledge/#dewey-lint).
3. **Inventory.** Lists tags, learnings, and knowledge stores.
4. **Scope gate.** Asks which tags to compile, whether compilation is full or incremental, and which knowledge store to curate (one, all, or none).
5. **Compile and curate.** With a [synthesis provider](/docs/tutorials/dewey-provider-configuration/) configured, the server synthesizes the articles (`status: compiled`). Without one, `compile` returns `prompts_ready`: the agent synthesizes and saves each article with `store_compiled`. Recompiled articles are written as `draft`, and `store_compiled` refuses to overwrite a `validated` article.
6. **Verify.** `verify_candidates` checks each candidate's evidence and reports `anchors_ok`, `drifted`, `missing`, `no_anchors`, or `skipped` with a reason. A skipped or failed check is reported as such, never as clean.
7. **Review gate.** Asks which draft pages to promote and which proposed supersessions to confirm.
8. **Apply.** Confirmed supersessions are applied with `supersede_learning` first; if any of them errors or warns, promotion is aborted. Then the chosen pages are promoted, which edits their frontmatter on your current branch. Batch promotion is all-or-nothing, and an ambiguous page name is refused.

Both gate questions carry a `HUMAN_GATE:` marker, which auto-answer plugins that honor the convention leave for a person.

Promotion writes `tier: validated` into each page's frontmatter on the current branch. Open a pull request with those changes: the pages read as `validated` once it merges.

### The `curator` Agent

`/dewey-distill` runs as the `curator` agent, a least-privilege identity enforced by its frontmatter, not by prompt instructions:

- It can read files, but `write`, `edit`, `webfetch`, and spawning subagents are denied.
- Of Dewey's MCP tools it may call only eight: `lint`, `list_pages`, `compile`, `curate`, `store_compiled`, `verify_candidates`, `supersede_learning`, and `promote`. Every other Dewey tool, and the other MCP servers in `opencode.json`, are denied.
- Its only shell command is `dewey gate auto-answer`. The bash permission map ends with seven catch-all denies (`*>*`, `*<*`, `*|*`, `*;*`, `*&*`, `*$(*`, ``*`*``). They come last, so under last-match-wins they beat every allow, and no chained, redirected, or substituted command can ride on the allowed one.

The tool globs use the MCP server key `dewey` from `opencode.json`. If you registered Dewey under another key, adjust the agent's frontmatter to match.

## Unattended Distill: `/dewey-distill-auto`

`/dewey-distill-auto` takes the learnings no compiled article cites yet, groups them into themes, and opens or updates one rolling pull request per theme. Articles stay at `tier: draft`; by default the vouch is a human merging the PR (with [`merge: auto`](#citation-audit-and-merge-mode), tooling may merge it).

### Enable It

1. **Scaffold.** Run `dewey init` with `.opencode/` present. It writes the `/dewey-distill-auto` command and the `distiller` agent.
2. **Add a supervisor profile.** Unattended runs need a profile for the command in your **global** opencode-supervisor config (opencode-supervisor v2.9.1 or later): `$XDG_CONFIG_HOME/opencode/supervisor/config.json` when `XDG_CONFIG_HOME` is a non-blank absolute path, otherwise `~/.config/opencode/supervisor/config.json`. The file is strict JSON:

   ```json
   {
     "profiles": [
       {
         "name": "distill",
         "match": { "command": "dewey-distill-auto" },
         "traceCheck": { "exemptTools": ["dewey_*", "read", "grep", "glob"] }
       }
     ]
   }
   ```

   Profiles in a repository's own config are never honored, so a repository can't widen the distiller's privileges.

3. **Create the review label** once per repository:

   ```bash
   gh label create human-gate --color D93F0B --description "Requires code-owner review"
   ```

   The run creates each distill label the first time it needs it (`dewey-distill`, `human-gate`, `hold`, and `needs-human-resolution`), so this step is optional. Creating `human-gate` up front lets you reference it in rulesets before the first run.

4. **Require code-owner review.** Make `CODEOWNERS` own `.uf/dewey/compiled/**` and have the default branch's ruleset require code-owner review. Without that, the PRs still open, but nothing enforces the human gate.

5. **Configure synthesis.** A real run needs a [synthesis provider](/docs/tutorials/dewey-provider-configuration/): `rolling_pr` refuses to run without one, because its PRs carry synthesized articles. A `--dry-run` works without one.

### Schedule It

Dewey ships no scheduler, workflow, or trigger issue. Run the command from whatever you already use (cron, a CI job, a task runner, an agent dispatcher) in a clean checkout of the knowledge repository, on a machine that has the global supervisor profile. Weekly suits a steady flow of learnings.

```text
/dewey-distill-auto                           # normal run
/dewey-distill-auto --dry-run                 # preview each theme's would-create / would-update; changes nothing
/dewey-distill-auto --backlog-from 2026-10-25 # one-time bootstrap of an existing backlog
```

The command takes no other argument; a stray one, such as an old `#N` trigger issue, is ignored.

### Startup Gates

Two gates run before anything else, and both fail closed:

- **`dewey gate auto-answer`** keeps curator questions human, as in the interactive command.
- **`dewey gate distill-unattended`** reads exactly the global supervisor config above and passes only if it holds a profile whose `match.command` is `dewey-distill-auto` (a leading `/` is ignored). If the file is missing, has no matching profile, or isn't valid JSON, the gate records a no-op run (`no_op_reason: supervisor command profile unavailable`), prints the file it checked and how to fix it, and exits 1. Nothing is distilled.

### What a Run Does

A run is three MCP tool calls, chained by a `run_id`:

1. **`scope`** computes the deterministic scope from git: learning identities minus those cited by compiled articles (with a filesystem fallback for a vault that isn't a git repository). It records the scope as a run and returns its `run_id`. An empty scope records a no-op and stops.
2. **`group_learners`** takes only the `run_id`. It groups the scoped learnings into themes: learnings linked by `supersedes` stay together, each group goes to the closest compiled article by embedding similarity (or by tag when embeddings are unavailable), and close calls are broken deterministically and logged. Every assignment decision is recorded with its source and confidence. If the vault's HEAD or the scope changed since `scope` ran, it reports the run as stale; call `scope` again and continue with the new `run_id`.
3. **`rolling_pr`** takes the same `run_id` and, per theme, synthesizes the article and creates or updates a `dewey-distill/<theme>` branch and PR. All git and `gh` work runs server-side; the agent can't run those commands itself.

The older `in_scope` and `themes` inputs are still accepted but deprecated, and can't be combined with `run_id`.

`group_learners` and `rolling_pr` can run for a long time. When the client sends a progress token, they report progress every 30 seconds, and `rolling_pr` also reports each theme as it finishes, so clients that reset their timeout on progress (OpenCode does) don't cancel them.

Learnings with critical or high [sanitization](/docs/getting-started/knowledge/#content-sanitization) findings are dropped from the synthesis prompt, and the PR body says so.

### The Review PRs

Each theme gets one rolling PR, labeled `dewey-distill`:

- **New theme:** a new branch and PR with the article at `tier: draft`.
- **Existing open PR:** rebased onto the latest default branch, keeping any human commits, then regenerated and force-pushed with a lease. If a human edited a file the run would regenerate, the run leaves that file alone and labels the PR `needs-human-resolution`; so do rebase conflicts.
- **Closed PR for the theme:** a fresh PR is opened; a closed one is never reopened.
- **No new learnings for the theme:** the open PR is left untouched.

The PR body is a review queue: for each article, what changed, the newly cited learnings, supersessions, lint findings, and assignment confidence. Learnings over the theme's `max_new_per_theme` cap are listed under "Held for a later run" and stay uncited, so the next run picks them up.

Generated articles carry `tier: draft`, `compiled_at`, `compiled_by: dewey-distill-auto`, and `synthesis_model` in their frontmatter.

### Citation Audit and Merge Mode

Each run audits a sample of the new cited sentences per theme (`audit_sample`, default 4): a blind judge rates each one SUPPORTED, PARTIAL, or UNSUPPORTED, and the PR body lists the results. An UNSUPPORTED verdict, or an audit that fails to run, labels the PR `hold`; a later passing audit lifts it.

`merge` controls who merges:

- **`human`** (default): every PR also carries `human-gate`, which tooling never approves or merges.
- **`auto`**: no `human-gate` label, and tooling may merge any PR without `hold`. Merged articles still stay `tier: draft`. If `audit_sample` is `0`, nothing could ever hold a PR, so Dewey warns and falls back to `human`.

### Run Records

Every run, including no-op runs, writes `.uf/dewey/distill-runs/<timestamp>.json` (schema version 3): `run_at`, `run_id`, `status`, `scope_size`, `themes`, `themes_completed`, `prs_touched`, and when relevant `no_op_reason`, `error`, `merge`, and `audits`. It is written before the first theme and after each one, so a run that fails part-way records `status: incomplete` and the themes it finished. A dry run records nothing. The run's working state lives in `.uf/dewey/distill-state/<run_id>.json`.

### Excluding Content

An optional `.uf/dewey/distill-policy.yaml` excludes tags or knowledge stores from the scope; without it, every uncited learning is in scope. Invalid entries are warned about and skipped, never fatal, and an overly broad `["*"]` exclusion is ignored with a warning.

### The `distiller` Agent

`/dewey-distill-auto` runs as the `distiller` agent. Like the curator, its limits are in its frontmatter: no `question` tool, no file writes, no subagents, a Dewey tool allowlist that adds `get_page`, `scope`, `group_learners`, and `rolling_pr` to the curator's tools minus `promote`, and a shell allowlist of just the two startup gates, ending with the same seven catch-all denies. The server rejects and logs any attempt to ask a question or write `tier: validated`.

## Configuration

Distill settings live in a `distill:` section of `.uf/dewey/config.yaml`. Each field resolves on its own: the per-vault file first, then the global `~/.config/dewey/config.yaml`, then the default. An out-of-range value is logged as a warning and falls back to the default.

```yaml
distill:
  similarity_threshold: 0.5 # minimum cosine similarity to join an existing article, in (0,1)
  tie_margin: 0.05 # top two candidates within this margin tie, in [0,0.5)
  min_theme_size: 1 # fewest learnings a new theme needs to open a PR, 1-10000
  max_new_per_theme: 40 # most new learnings synthesized into one article per run, 1-10000
  merge: human # human or auto
  audit_sample: 4 # cited sentences audited per theme, 0-1000
```

| Field                  | Default | What it does                                                                                                                                                                                             |
| ---------------------- | ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `similarity_threshold` | `0.5`   | Minimum similarity for a learning to join an existing article. Depends on the embedding model; see [calibration](/docs/tutorials/dewey-provider-configuration/#distill-grouping-calibration).            |
| `tie_margin`           | `0.05`  | How close the top two candidates must be to count as a tie. `0` means only identical similarities tie.                                                                                                   |
| `min_theme_size`       | `1`     | A **new** theme with fewer learnings opens no PR; its learnings stay uncited for a later run. Themes that add to an existing article are never deferred. A run where every theme is deferred is a no-op. |
| `max_new_per_theme`    | `40`    | Caps how many new learnings one run synthesizes into an article; the rest are held for the next run.                                                                                                     |
| `merge`                | `human` | `human` labels every PR `human-gate`; `auto` lets tooling merge PRs the citation audit didn't hold.                                                                                                      |
| `audit_sample`         | `4`     | How many new cited sentences per theme the citation audit judges. `0` turns the audit off and forces `merge: human`.                                                                                     |

`dewey doctor` shows the resolved values and where each came from, in two lines of its Embedding Layer section:

```text
distill grouping  similarity_threshold=0.5 (default), tie_margin=0.05 (default), min_theme_size=1 (default), max_new_per_theme=40 (default)
distill merge     merge=human (default), audit_sample=4 (default)
```

## Next Steps

- Tune grouping for your embedding model with [Distill Grouping Calibration](/docs/tutorials/dewey-provider-configuration/#distill-grouping-calibration)
- Review the lifecycle commands the distill runs in [Knowledge Lifecycle](/docs/getting-started/knowledge/#knowledge-lifecycle) and what a promotion means in [Trust Tiers](/docs/getting-started/knowledge/#trust-tiers)
- Read [How Dewey Became a Knowledge Curator](/blog/dewey-curator/) for the story behind compilation, linting, and trust tiers
