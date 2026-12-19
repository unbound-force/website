---
title: "Constitution"
description: "The 6 principles governing all Unbound Force heroes — Autonomous Collaboration, Composability First, Observable Quality, Testability, Security by Default, and Deterministic Execution."
lead: "The foundational principles that govern every hero in the Unbound Force swarm."
date: 2026-03-29T00:00:00+00:00
draft: false
weight: 85
toc: true
---

## What the Constitution Is

The Unbound Force constitution is the highest-authority document in the organization. It defines six constitutional principles that every hero must follow and every hero constitution must align with. All development practices, pull request reviews, specification pipelines, and quality gates operate within the boundaries set by these principles.

This page presents the constitution in plain language. The canonical text is [`.specify/memory/constitution.md`](https://github.com/unbound-force/unbound-force/blob/main/.specify/memory/constitution.md) in `unbound-force/unbound-force`; where the two differ, the canonical text governs.

The constitution exists because an AI agent swarm that generates code rapidly needs structural constraints to prevent collapse. Without shared principles, heroes would make incompatible assumptions about communication, quality, and testability. The constitution makes those assumptions explicit, enforceable, and versioned.

Contributors working with the swarm need to understand these principles because:

- Every hero constitution must align with the org constitution (hero-specific rules may add to, but never contradict, these principles)
- Every specification and plan passes a [Constitution Check](#constitution-check) before implementation begins
- Every [OpenSpec](/docs/getting-started/common-workflows/#bug-fix-tactical) proposal includes a constitution alignment assessment

## Principle I: Autonomous Collaboration

Heroes collaborate through well-defined [artifacts](/docs/getting-started/artifacts/) -- files, reports, and schemas -- rather than runtime coupling or synchronous interaction.

### MUST Rules

- Every hero MUST be able to complete its primary function without requiring synchronous interaction with another hero. A hero MAY consume another hero's artifacts, but MUST NOT block waiting for a response.
- Hero outputs MUST be self-describing: each artifact MUST contain enough metadata (producer identity, version, timestamp, artifact type) for any consumer to interpret it without consulting the producing hero.
- Inter-hero communication MUST use the [artifact envelope format](/docs/getting-started/artifacts/#envelope-format) defined by the Hero Interface Contract. Heroes MUST NOT invent ad-hoc exchange formats.

### SHOULD Rules

- Heroes SHOULD publish artifacts to a well-known location within the project repository so other heroes can discover them without explicit coordination.

**Rationale**: Artifact-based communication makes collaboration asynchronous, auditable, and resilient to individual hero unavailability. When heroes communicate through files rather than runtime calls, every interaction is recorded, versioned, and inspectable.

## Principle II: Composability First

Every hero MUST be independently installable and usable without any other hero being present. Combining heroes MUST produce additive value without introducing mandatory dependencies.

### MUST Rules

- A hero MUST deliver its core value when deployed alone. No hero MAY require another hero as a hard prerequisite for installation or primary operation.
- Heroes MUST expose well-defined extension points (configuration, artifact consumption, convention packs) for integration rather than requiring modification of their internals. No hero MAY require patching or forking another hero to integrate.
- When two or more heroes are deployed together, their combination MUST produce value greater than the sum of their individual capabilities. This additive value MUST NOT come at the cost of standalone functionality.

### SHOULD Rules

- Heroes SHOULD auto-detect the presence of other heroes and activate enhanced functionality when peers are available, without requiring manual configuration.

**Rationale**: Adoption friction kills tools. Composability ensures each hero earns its place independently. A team can start with just Gaze for quality analysis, add Cobalt-Crush for implementation, and later bring in the full swarm -- each addition is useful on its own and more useful together.

## Principle III: Observable Quality

Every hero MUST produce machine-parseable output alongside any human-readable output. All quality claims MUST be backed by automated, reproducible evidence.

### MUST Rules

- Every hero that produces output MUST support at minimum a JSON format. Human-readable output is recommended but MUST NOT be the only format available.
- All artifacts MUST include provenance metadata: which hero produced the output, which version, when, and against what input (branch, commit, backlog item).
- Quality claims MUST be backed by automated regression tests or benchmarks that can be re-run by any contributor.
- Metrics MUST be comparable across runs. Output formats MUST be stable enough that tooling built on a hero's output does not break between minor versions.

### SHOULD Rules

- Heroes SHOULD produce artifacts that conform to registered schemas in the shared data model, enabling cross-hero analysis without bespoke parsing.

**Rationale**: Machine-parseable output enables heroes to make data-driven decisions, and [The Divisor](/docs/team/the-divisor/) to ground reviews in evidence rather than opinion.

## Principle IV: Testability

Every component built within the Unbound Force ecosystem MUST be testable in isolation without requiring external services, network access, or shared mutable state.

### MUST Rules

- Test contracts MUST verify observable side effects (return values, state mutations, I/O operations) rather than implementation details.
- Coverage strategy (unit vs. integration vs. e2e, with specific targets) MUST be defined in the implementation plan for all new code.
- Coverage ratchets MUST be enforced by automated tests; any coverage regression MUST be treated as a test failure and block the build.
- Missing coverage strategy in a spec or plan is a CRITICAL-severity finding and MUST be resolved before implementation begins.

**Rationale**: AI agents generate code rapidly. If that code is not structurally testable, the resulting system will quickly collapse under its own unverified complexity. The Testability principle ensures that velocity never comes at the cost of verifiability.

## Principle V: Security by Default

Every component built within the Unbound Force ecosystem MUST treat security as a structural property, not a review-time afterthought. Supply chain integrity, input validation, and least privilege MUST be enforced by design.

### MUST Rules

- Dependencies MUST be verified by content hash (SHA256 or equivalent) when downloaded outside a package manager's built-in verification. CI pipelines MUST pin actions and reusable workflows by commit SHA, not mutable tags.
- All external inputs (user input, API payloads, file contents, environment variables used as data) MUST be validated and sanitized before reaching any security-sensitive operation.
- Components MUST operate with the minimum permissions necessary. Secrets MUST be scoped to the narrowest context needed. File permissions MUST default to restrictive values (0o644 for files, 0o755 for executables and directories).
- Before adding an external dependency, the adopter MUST justify that the project's existing toolchain cannot cover the same use case. Every dependency is attack surface; the default answer is "do not add."

**Rationale**: AI agents make adding dependencies and generating code trivially fast. Without structural security guardrails, the attack surface of the system grows with each generation cycle.

## Principle VI: Deterministic Execution

Agent context is a scarce shared resource. Deterministic procedures MUST execute in tools rather than be re-reasoned from prose. Judgment (decisions, evaluation, and human interaction) belongs in instruction prose.

### MUST Rules

- Mechanical procedures added to commands, agents, or skills (parsing, existence checks, git choreography, output template rendering, enumeration loops) MUST be extracted to executable tools that ship with tests.
- Prescribed terminal output MUST be rendered by tools, not reconstructed from instructed templates. Behavioral guards such as re-read rules and emit-time verification are interim mitigations, not the mechanism of record.

### SHOULD Rules

- When instruction is extracted to a tool, one or two examples of the tool's output format SHOULD be preserved near the decision points that consume them.
- Change records SHOULD include measurable line or token deltas when instruction text changes, so efficiency claims rest on evidence rather than assertion.

**Rationale**: Behavioral guards mitigate the symptoms of prompt drift but can't cure the cause: prescribed procedures and output formats living as prose in conversation content. Tool-rendered output can't drift after context compression, and extraction saves tokens while eliminating re-reasoning errors. Without codification, the practice regresses with every new command template and leaves reviewers no rule to cite.

The rules and rationale above follow the constitution's wording. A few of their terms come from instruction tooling:

- **Re-read rules** tell an agent to re-read a template before it writes output, and **emit-time verification** tells it to check its output before printing it. Both are prose, so the principle treats them as stopgaps; the **mechanism of record** is the tool that renders the output.
- **Change records** are the commit messages, pull request descriptions, and spec changes that describe an instruction edit.
- The token savings in the rationale are a claim, and the line and token deltas that the SHOULD rule asks change records to carry are the evidence for it. In `unbound-force/unbound-force`, `instruction-lint --base` reports those deltas for a change, so its change record can state them. [Verifying Deterministic Instruction](/docs/tutorials/verifying-deterministic-instruction/) walks through those tools, which are repo-local to `unbound-force/unbound-force`.

## Hero Constitution Alignment

Each hero repository maintains its own constitution that extends the organizational constitution:

- Hero constitutions MUST include a `parent_constitution` reference indicating which version of the org constitution they align with.
- Hero constitutions MAY add principles beyond the org principles, provided they do not contradict any org-level MUST rule.
- When the org constitution is amended, all hero constitutions MUST be reviewed for continued alignment. If a MUST rule is added or changed, each hero repository MUST open an alignment issue within one release cycle and resolve it before its next major version. Contradictions MUST be resolved by amending the hero constitution.

This creates a hierarchy: the org constitution sets the floor, and hero constitutions can raise the bar but never lower it.

## Governance

### Supremacy

When a hero constitution and the org constitution conflict, the org constitution prevails. The hero constitution MUST be amended to resolve the conflict.

### Amendments

Any change to the constitution MUST be proposed via pull request, reviewed, and approved before merge. The amendment MUST include a migration plan if it alters or removes existing principles. All hero constitutions MUST be reviewed for continued alignment after any amendment.

### Versioning

The constitution follows semantic versioning:

| Change Type                                                   | Version Bump | Example                               |
| ------------------------------------------------------------- | ------------ | ------------------------------------- |
| Principle removal or incompatible redefinition of a MUST rule | MAJOR        | Removing Testability principle        |
| New principle added or materially expanded guidance           | MINOR        | Adding Deterministic Execution        |
| Clarifications, wording, or non-semantic refinements          | PATCH        | Rewording a rationale paragraph       |

### Compliance Review

At each planning phase, the Constitution Check gate MUST verify alignment with all active org principles. Constitution violations are automatically CRITICAL severity and non-negotiable.

### Conflict Resolution

When two org principles appear to conflict, the tradeoff MUST be explicitly documented. No principle has implicit priority over another; resolution is context-dependent and requires written justification.

## Constitution Check

The Constitution Check is a mandatory gate at the planning phase. Before implementation begins, every plan must pass a check against all active principles. The check verifies:

- Each principle's MUST rules are satisfied or explicitly justified
- No principle is violated without documented rationale
- The proposed work aligns with the constitutional intent, not just the letter

Violations are CRITICAL severity and non-negotiable -- they must be resolved before implementation proceeds.

The `/uf.constitution-check` command automates this assessment. OpenSpec proposals also include a Constitution Alignment section where each principle is evaluated against the proposed change.

The constitution is versioned (v1.4.0, last amended 2026-10-14) and the check validates against the version referenced in the project's `parent_constitution` field. See the [contributing guide](/docs/contributing/) for how this fits into the specification pipeline.

## Governance Hierarchy

The constitution sits at the top of a layered governance model. Each layer constrains the layers below it:

1. **Constitution** — constitutional principles (this document)
2. **Convention packs** — portable coding standards (MUST/SHOULD/MAY rules)
3. **Agent personas** — individual hero configurations and behavioral constraints
4. **Commands** — workflow orchestration (`/uf.unleash`, `/uf.review-council`, `/speckit.*`)
5. **CI pipelines** — automated deterministic checks

A convention pack cannot override a constitutional principle. A command cannot bypass a convention pack rule. This layered model ensures that organizational intent flows consistently from principles to implementation. The constitution and governance model are decay-resistant — they encode organizational values and process rules that persist regardless of how AI model capabilities evolve.

## Next Steps

- Read [Hero Artifacts](/docs/getting-started/artifacts/) to understand the envelope format and artifact types referenced in Principle I
- See [Common Workflows](/docs/getting-started/common-workflows/) for how the constitution gates the specification pipeline
- Read about [convention packs](/docs/reference/convention-packs/) — the constitution sets the floor; convention packs raise the bar with specific, severity-classified coding standards
- Explore the [Team](/docs/team/) pages to see how each hero implements these principles
