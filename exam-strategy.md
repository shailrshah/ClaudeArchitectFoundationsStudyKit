# Exam Strategy — How to Pick the Right Answer

The Claude Certified Architect – Foundations exam is scenario-based and rewards a **consistent decision philosophy** more than memorized trivia. Working through all 12 sample questions, the "correct" answer follows the same principles every time, and the three distractors are engineered from the same predictable failure modes. Internalize these and you can often eliminate 2–3 options before reasoning about the details.

---

## The 7 principles the exam rewards

### 1. Deterministic enforcement beats probabilistic prompting (when consequences are real)
When a requirement is *hard* — identity verification before a financial op, a policy check before an external action, guaranteed compliance — use **hooks / prerequisite gates in code**, not "tell the model to always…". Prompt instructions have a non-zero failure rate.
- *Correct:* programmatic prerequisite gate (PreToolUse hook returning `deny`).
- *Trap:* "enhance the system prompt to state X is mandatory" / "add few-shot examples showing X." (Both are probabilistic.)
- Sample **Q1** exact hit.

### 2. Fix the root cause with the lowest-effort, highest-leverage change
The right answer is usually the *proportionate first step* that targets the actual root cause — not the most elaborate solution.
- *Correct:* improve the **tool descriptions** (root cause of misrouting).
- *Trap:* add few-shot examples (adds tokens, doesn't fix bad descriptions), build a routing classifier (over-engineered), consolidate tools (bigger change than a "first step" warrants).
- Sample **Q2** exact hit.

### 3. Reject over-engineering
Options that "deploy a separate trained classifier," "implement sentiment analysis," "switch to a higher-tier model with a larger context window," or add ML infrastructure are almost always distractors — chosen *before* simpler prompt/architecture fixes have been tried.
- Sample **Q3** (separate classifier), **Q12** (larger context window).

### 4. Least privilege / scoped tools; route the rare complex case through the coordinator
Don't over-provision an agent. Give it what it needs for the common case; route the exceptional case through the existing coordination pattern.
- *Correct:* give the synthesis agent a **scoped `verify_fact` tool** for the 85% simple case; keep complex verification going through the coordinator.
- *Trap:* give it access to *all* web-search tools (over-provisioning, violates separation of concerns).
- Sample **Q9** exact hit.

### 5. Structured error context beats generic status strings
Propagate **failure type + what was attempted + partial results + alternatives** so the coordinator can make an intelligent recovery decision. Never a bare "operation failed" / "search unavailable."
- *Traps:* generic status after retries (hides context), empty result marked successful (silent suppression), propagate-and-terminate the whole workflow.
- Sample **Q8** exact hit. See also Domain 2 (`isError`, `errorCategory`, `isRetryable`) and Domain 5.

### 6. In multi-agent coverage failures, suspect the coordinator's decomposition — not the working subagents
If each subagent "completed successfully" but the aggregate output has gaps, the culprit is **narrow task decomposition by the coordinator.** Distractors blame the (correctly-working) search/analysis/synthesis subagents.
- Sample **Q7** exact hit.

### 7. Match the tool/API to the workflow's latency and structure requirements
- **Blocking / latency-sensitive** (pre-merge, interactive) → **synchronous API**. **Non-blocking / latency-tolerant** (overnight, weekly) → **Message Batches API** (50% cheaper, ≤24h, no SLA).
- **Non-interactive CI** → `claude -p`. **Independent review** → a fresh instance, not self-review. **Attention dilution on big reviews** → split into per-file + cross-file passes.
- Sample **Q10** (`-p` flag), **Q11** (batch the overnight report only), **Q12** (split passes).

---

## Distractor archetypes (learn to spot and eliminate)

| Archetype | What it looks like | Why it's wrong |
|---|---|---|
| **Probabilistic control for a hard requirement** | "Enhance the system prompt to require…" / "Add few-shot examples so it always…" | Non-zero failure rate; unacceptable when errors have financial/security consequences → use a hook/gate |
| **Over-engineering** | "Train a separate classifier," "sentiment analysis," "larger context window / higher-tier model," "routing layer that parses every input" | Adds infra/cost before simpler prompt/arch fixes; often solves the *wrong* problem |
| **Blame the wrong component** | Faults a subagent that "completed successfully" | Coverage gaps trace to the coordinator's decomposition |
| **Silent suppression / total termination** | "Return empty results as success" / "propagate the exception to terminate the workflow" | Both destroy recoverability; propagate structured error context instead |
| **Over-provisioning** | "Give the agent access to all the tools so it can handle anything" | Degrades tool selection, invites misuse; scope to role |
| **Confidence/sentiment as a proxy** | "Route on the model's self-reported confidence" / "escalate on negative sentiment" | Poorly calibrated; sentiment ≠ complexity. Use explicit criteria + few-shot |
| **Non-existent feature** | `CLAUDE_HEADLESS=true`, `--batch` flag, `.claude/config.json` commands array | Made-up; know the real flags (`-p`, `--output-format json`, `--json-schema`) |
| **Heuristic guess on ambiguity** | "Pick the most likely matching customer record" | Multiple matches → ask for another identifier, never guess |
| **Larger context window "fixes" attention** | "Use a model with a bigger window to review all files at once" | Bigger window ≠ better attention quality ("lost in the middle") → split passes |

---

## A quick mental checklist per question

1. **What's the actual root cause?** (Not the symptom.) Eliminate options that treat the symptom.
2. **Is this a hard requirement?** If yes → prefer the deterministic (hook/gate) option; eliminate prompt-only options.
3. **Is there a simpler option that fully addresses the root cause?** Prefer it; distrust the most elaborate option.
4. **Does an option over-provision, over-engineer, or add ML/infra prematurely?** Likely a distractor.
5. **For multi-agent gaps:** is the fault really in a "successful" subagent, or in the coordinator's decomposition/routing?
6. **For errors:** does the option preserve structured, recoverable context — or silently suppress / hard-terminate?
7. **For latency/CI:** does the tool match the workflow (batch↔non-blocking, `-p`↔CI, independent instance↔review, split passes↔big review)?
8. **Is any option citing a feature that doesn't exist?** Eliminate it.

---

## Logistics reminders
- **60 questions / 120 minutes** = 2 min/question. Scenario intros are shared across their questions — read the scenario once, carefully.
- **Every question must be answered to advance** — no blanks; flag-and-return isn't available, so commit and move on.
- **Distractors are designed to be plausible to someone with incomplete knowledge.** If two options look right, one is the *proportionate root-cause* fix and the other is the over-engineered/probabilistic version — pick the former.
- **Pass = 720 / 1000**, scaled.

---

## Scope boundary — what's tested vs. what's a trap

The exam guide (v0.2, June 2026) publishes explicit **in-scope** and **out-of-scope** topic lists. This is a distractor-elimination tool, not trivia: the "non-existent feature" archetype above catches *made-up* features (`--batch`, `CLAUDE_HEADLESS`) — this catches *real Anthropic features that are deliberately untested*. If an option's correctness hinges on an out-of-scope topic, it's almost always a trap planted for someone who knows the broader platform but not the exam boundary.

### In scope (the whole exam lives here)
Agentic loop control (`stop_reason`) · coordinator–subagent orchestration, decomposition, parallel `Task` calls, iterative refinement · subagent context passing, structured state persistence, crash-recovery manifests · tool-interface design (descriptions, split-vs-consolidate, naming) · MCP tools/resources, `isError`, `.mcp.json` scoping + env-var expansion, multi-server access · structured error responses (transient/business/permission, local recovery before escalation) · escalation decision-making (explicit criteria, honor customer preference, policy-gap detection) · CLAUDE.md hierarchy, `@import`, `.claude/rules/` globs · custom commands & skills (`context: fork`, `allowed-tools`, `argument-hint`) · plan mode vs. direct execution · iterative refinement (I/O examples, test-driven, interview pattern) · structured output via `tool_use` + JSON schemas, `tool_choice`, nullable fields · few-shot prompting · Message Batches API (appropriateness, `custom_id` failure handling) · context-window optimization (trim tool outputs, structured-fact extraction, position-aware ordering) · human-review workflows (confidence calibration, stratified sampling, accuracy by document-type/field) · information provenance (claim-source mappings, temporal data, conflict annotation, coverage-gap reporting).

### Out of scope — eliminate options that depend on these
- **Fine-tuning / training custom models** (RLHF, Constitutional AI, safety-training methods, model weights, Claude's internal architecture)
- **API auth / billing / account management** (OAuth, API-key rotation, auth-protocol details)
- **Rate limits, quotas, or pricing calculations** — you must know the Batch API is *50% cheaper*, but never compute a bill
- **Prompt-caching implementation details** (know it *exists*; internals are out of scope)
- **Token-counting algorithms / tokenization specifics**
- **Streaming API / server-sent events** implementation
- **Vision / image analysis** capabilities
- **Computer use** (browser automation, desktop interaction)
- **Embedding models / vector-DB implementation** details
- **Deploying or hosting MCP servers** (infra, networking, containers) — you design tool/resource *interfaces*, not the ops
- **Specific cloud-provider configs** (AWS/GCP/Azure) and **performance benchmarking / model-comparison metrics**
- **Deep language/framework implementation** beyond what tool + schema config requires

> Rule of thumb: if picking an answer requires reasoning about *how a model is trained, billed, authenticated, streamed, or hosted* — or about *vision/computer-use/embeddings* — you're outside the exam's world. Prefer the option that stays within the in-scope list above.

---

*Cross-references: Domain 1 (hooks/gates, decomposition, coordinator), Domain 2 (tool descriptions, `isError`, scoping, `tool_choice`), Domain 3 (`-p`/CI, plan mode, independent review), Domain 4 (few-shot, structured output, batch, multi-pass), Domain 5 (escalation criteria, structured errors, confidence calibration).*
