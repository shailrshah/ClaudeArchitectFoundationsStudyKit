# Cheat-Sheet — Claude Certified Architect (Foundations)

One-page rapid recall. Every fact here is condensed from the fact-checked domain files (`domain-1`…`domain-5`) and `exam-strategy.md`; section refs in parentheses point back for detail. Read this last, the night before. Pass = **720/1000 (~72%)**; **60 Q / 120 min** (~2 min each); 4 of 6 scenarios.

---

## Domain 1 — Agentic Architecture & Orchestration (27%)

**`stop_reason` — the loop control signal (memorize all 7):**
| Value | Loop action |
|---|---|
| `end_turn` | **Terminate** (the ONLY correct stop) |
| `tool_use` | Execute tools, append `tool_result`s, loop |
| `max_tokens` | Output cap hit — raise cap / stream; **not "done"** |
| `model_context_window_exceeded` | Whole window full (≠ max_tokens) — compact/trim |
| `pause_turn` | Server-tool paused — **re-send assistant turn** (no "Continue" msg) |
| `stop_sequence` | Custom stop hit |
| `refusal` | Safety decline — surface, don't blind-retry |

- **Never** parse Claude's text to decide to stop; an iteration cap is a *safety net*, not the stop logic. (§1)
- Append **full `response.content`** (keep `tool_use` blocks); each `tool_result` needs matching **`tool_use_id`**; return **all parallel results in ONE user message**. (§1, §3)
- **Coordinator–subagent = orchestrator-workers hub-and-spoke.** Coordinator: decompose → delegate → route → handle errors → aggregate. (§2)
- **Subagents have ISOLATED context** — no coordinator history/tool-results/system-prompt. **The Agent-tool `prompt` string is the ONLY parent→child channel — pass all context explicitly.** Only the subagent's **final message** returns. (§2)
- **Coverage gap → blame the coordinator's narrow decomposition, not the working subagents.** (§2, Q7)
- Spawn subagents via **Task/Agent tool**; **`allowedTools` MUST include `"Task"`/`"Agent"`** or delegation silently won't happen (renamed Task→Agent v2.1.63; check both). (§3)
- **`AgentDefinition` requires only `description` + `prompt`.** `tools` omitted → inherits ALL; specify to restrict. `model` can downgrade a subagent. (§3)
- **Parallel subagents = multiple Agent `tool_use` blocks in one response.** (§3)
- **`fork_session`** = branch from a shared baseline into a NEW session id; original untouched. Branches **conversation history, not the filesystem.** `resume` = continue same session; `continue` = most recent. (§4, §5)
- Sessions persist to `~/.claude/projects/<encoded-cwd>/<id>.jsonl`; **`cwd` must match on resume** (#1 cause of "got a fresh session"). Local to the machine. (§5)
- **Hard requirement → programmatic gate/hook, not a prompt.** Identity-before-refund = deterministic gate. (§6, Q1)
- **`PreToolUse`** blocks/modifies: `hookSpecificOutput.permissionDecision` = `allow`/`deny`/`ask`/`defer`; precedence **`deny > defer > ask > allow`**. `updatedInput` must sit *inside* `hookSpecificOutput` with `permissionDecision:"allow"`. (§7)
- **`PostToolUse`** intercepts/normalizes: `updatedToolOutput` replaces output before Claude sees it (normalize timestamps/status codes); `additionalContext` appends. (§7)
- To gate **every** call use a `PreToolUse` hook — **not** `canUseTool` (only fires on permission prompts). (§7)
- **Fixed pipeline (prompt chaining)** for predictable steps; **dynamic decomposition (orchestrator-workers)** when subtasks can't be predicted. Simplicity first. (§8)

## Domain 2 — Tool Design & MCP Integration (18%)

- **Tool description = #1 driver of selection.** 3–4+ sentences: what/when/when-not/params/returns/boundaries. Minimal descriptions → misrouting. (§2.1)
- **Ambiguous/overlapping descriptions misroute** (`analyze_content` vs `analyze_document`). Fix: **split** a fuzzy generic tool into purpose-specific tools; **rename/namespace** to fix overlap; **consolidate** near-duplicate actions into one tool + `action` enum. (§2.1)
- **Execution error → `isError: true` inside the `result`** (so the model reads it and adapts). **JSON-RPC `error`** = protocol layer (unknown tool, bad args), may never reach the model. (§2.2)
- **Error categories:** transient (retryable) · validation (retryable after fix) · business (NON-retryable) · permission (NON-retryable). Return `errorCategory`, `isRetryable`, human-readable message — never bare "Operation failed". (§2.2)
- **Empty result ≠ access failure.** "No matches" = success + empty array; "datastore down" = `isError:true` transient. Don't conflate. (§2.2)
- **Subagent recovers transient/validation errors locally; propagates only unrecoverable ones + partial results + what-was-attempted.** (§2.2)
- **`tool_choice`:** `auto` (default; may return text) · `any` (must call some tool) · `{type:"tool",name:"X"}` (force specific — ordered pipelines) · `none`. `any`/forced prefill & suppress pre-text; incompatible with extended thinking. (§2.3)
- **Too many tools degrade selection** (18 vs 4–5). Scope per role; replace generic tools with constrained ones (`fetch_url` → `load_document` w/ URL validation). Cross-role high-frequency need → scoped tool (e.g. `verify_fact`), route rare complex cases through coordinator. (§2.3, Q9)
- **`.mcp.json` = project scope (commit to git, team-shared); `~/.claude.json` = user/local (personal).** Precedence local > project > user. (§2.4)
- **Env-var expansion in `.mcp.json`:** `${VAR}` (fail if unset) or `${VAR:-default}`; in `command`/`args`/`env`/`url`/`headers` — keeps secrets out of repos. (§2.4)
- **MCP resources = readable catalogs** (`@server:protocol://path`, e.g. `@github:issue://123`) → skip exploratory tool-call loops. **MCP tools = actions.** All servers' tools discovered at connection time, available simultaneously. (§2.4)
- **Built-ins:** **Grep** = search *inside* files (regex/content) · **Glob** = find files *by path/name* (`**/*.test.tsx`) · **Read** = whole file · **Write** = full overwrite · **Edit** = unique-anchor change · **Read+Write** = fallback when Edit has no unique anchor. (§2.5)

## Domain 3 — Claude Code Configuration & Workflows (20%)

- **CLAUDE.md hierarchy (concatenated, last-loaded wins):** managed policy → `~/.claude/CLAUDE.md` (user, not VCS) → `./CLAUDE.md` or `./.claude/CLAUDE.md` (project, VCS) → `./CLAUDE.local.md` (gitignored). Files above cwd load full at launch; below cwd load on-demand. (§3.1)
- **New teammate missing instructions → they're in user-level, not project-level.** (§3.1)
- **`@import`** (`@path`, ≤4 hops) organizes but **does NOT reduce token cost** (common trap). (§3.1)
- **`.claude/rules/*.md`** with `paths:` glob frontmatter → **loads only when matching files are touched** (token savings, spans many dirs). No `paths:` → loads at launch. Prefer glob rules over per-directory CLAUDE.md for conventions spread across the tree. (§3.2)
- **`.claude/commands/` (project, shared) vs `~/.claude/commands/` (user, personal).** Skills recommended; take precedence on name clash; name comes from file/dir name. (§3.3)
- **SKILL.md frontmatter:** **`context: fork`** = run in isolated subagent context (no history, no pollution — for verbose output) · **`allowed-tools`** = restrict/pre-approve · **`argument-hint`** = prompt for params. (§3.3)
- **Skills vs CLAUDE.md vs rules:** CLAUDE.md = always-loaded universal standards; `.claude/rules/` = file/dir-scoped, lazy-load; skills = on-demand task workflows (zero token cost until invoked). (§3.3)
- **Plan mode** (read-only; Shift+Tab / `--permission-mode plan`) for multi-file/architectural/multiple-approach work; **direct execution** for single-file, clearly-scoped changes. Complexity is stated up front → plan mode (don't "switch later"). (§3.4, Q5)
- **`.claude/rules/` glob** (not per-dir CLAUDE.md) is the maintainable way to auto-apply conventions to files by type regardless of location. (§3.3, Q6)
- **Explore subagent** isolates verbose discovery in a separate context window, returns summaries → prevents exhaustion. (§3.4)
- **`/memory`** lists loaded CLAUDE.md/rules → diagnose cross-session inconsistency. (§3.1)
- **CI:** **`-p`/`--print`** = non-interactive (prevents hangs); **`--output-format json` + `--json-schema`** = machine-parseable findings. Fake flags: `--batch`, `CLAUDE_HEADLESS`. (§3.6, Q10)
- **Independent review instance > self-review** (generator is biased to its own work); include prior findings on re-run to avoid dup comments. (§3.6)
- **Iterative refinement:** 2–3 concrete I/O examples > prose · test-driven (share failures) · interview pattern (surface considerations first) · **single detailed message for interdependent fixes, sequential for independent.** (§3.5)

## Domain 4 — Prompt Engineering & Structured Output (20%)

- **Explicit categorical criteria beat vague adjectives** ("flag only when claimed behavior contradicts code" > "be conservative"/"only high-confidence" — those drift and suppress recall). (§4.1)
- **High-false-positive category → temporarily disable, tighten, re-enable.** Report with confidence/severity, filter downstream — not via vague meta-instructions. (§4.1)
- **Few-shot (2–4 examples) is the top technique** for consistency/format/generalization when instructions alone drift; show reasoning + acceptable-vs-genuine-issue contrasts + varied doc structures. (§4.2)
- **Schemas (tool_use + JSON) eliminate SYNTAX/structure errors, NOT SEMANTIC ones** (line items still may not sum; values in wrong field). (§4.3)
- **`tool_choice`:** `auto` (may return text) · `any` (guarantee *some* structured output when doc type unknown) · forced `{type:"tool",name}` (guarantee a specific extractor runs first) · `none`. (§4.3)
- **Nullable/optional fields prevent fabrication** when the source may lack info; add `enum` + `"other"`+detail for extensible categories and `"unclear"` for ambiguous. (§4.3)
- **Retry-with-error-feedback fixes FORMAT errors; useless when info is genuinely ABSENT** (then it hallucinates — use nullable fields + self-correction fields like `stated_total`/`calculated_total`/`conflict_detected`). (§4.4)
- **Message Batches API: 50% cheaper, ≤24h window, no latency SLA, `custom_id` correlates unordered results;** runs the full server-side agentic loop; resubmit only failed by `custom_id`. **Never for blocking/pre-merge work.** (§4.5, Q11)
- **Independent review instance > self-review** (self carries its own reasoning, won't challenge itself). (§4.6)
- **Multi-pass review** (per-file + cross-file integration pass) beats one giant pass → avoids attention dilution & contradictory findings. A bigger context window does NOT fix attention. (§4.6, Q12)

## Domain 5 — Context Management & Reliability (15%)

- **1M-token context default** (no beta header) on Opus 4.8/4.7/4.6, Sonnet 5, Sonnet 4.6; Sonnet 4.5 = 200K. **Bigger window ≠ better attention.** (§5.1)
- **Lost-in-the-middle:** models process start/end reliably, may drop middle-buried facts. Put key summaries at the **top**, query at the **end**, use explicit section headers. (§5.1)
- **Progressive summarization risk:** rolling summaries dilute numbers/dates/percentages. Keep a **case-facts / scratchpad block of typed facts OUTSIDE summarized history.** (§5.1)
- **Trim verbose tool outputs to the ~5 relevant fields; return structured data, not prose** (40+-field payloads waste context). (§5.1)
- **Server-side compaction** = *primary* strategy (beta `compact-2026-01-12`); **context editing** is separate (`context-management-2025-06-27`); **memory tool** GA (`memory_20250818`). (§5.1)
- **Escalate immediately** on: explicit human request · policy exception/gap · inability to make progress — don't attempt to resolve first. (§5.2)
- **Sentiment & self-reported confidence are unreliable escalation proxies** (angry ≠ complex; confidence poorly calibrated). Use **explicit enumerated criteria + few-shot.** (§5.2, Q3)
- **Multiple record matches → ask for another identifier; never heuristically guess.** (§5.2)
- **Structured error context** (failure_type + attempted_query + partial_results + alternatives + retryable) lets the coordinator recover intelligently. Bare "search unavailable" hides context. (§5.3, Q8)
- **Access failure (retryable) ≠ valid empty result (accept).** Propagate only unresolvable errors + what-was-attempted + partials. (§5.3)
- **Stratified random sampling by doc-type/field** — aggregate 97% accuracy can mask per-type failure; validate per segment before automating. (§5.5)
- **Field-level confidence must be calibrated on a labeled set** before routing review attention. (§5.5)
- **Preserve claim-source mappings** (URLs, doc names, excerpts) through synthesis. **Conflicting credible sources → annotate with attribution, don't arbitrarily pick one.** Include **publication/collection dates** so temporal gaps aren't read as contradictions. (§5.6)
- **Crash recovery:** each agent exports state to a known location; coordinator loads a **manifest** on resume. (§5.4)

---

## Cross-cutting answer philosophy (from `exam-strategy.md`)

1. **Hard requirement → deterministic hook/gate**, not a prompt (100% vs >90%).
2. **Lowest-effort root-cause fix** wins; distrust the most elaborate option.
3. **Reject over-engineering** — trained classifier, sentiment analysis, "bigger model/window" are usually distractors.
4. **Least privilege / scoped tools**; route rare complex cases through the coordinator.
5. **Structured error context** beats generic status strings.
6. **Coverage gap → coordinator's decomposition**, not the working subagents.
7. **Match tool/API to latency:** blocking → sync API / `-p` in CI; overnight → batch; review → independent instance; big review → split passes.

**Out-of-scope = likely trap:** fine-tuning/training, auth/billing, rate limits/**pricing math**, prompt-caching internals, tokenization, streaming/SSE, vision, computer-use, embeddings/vector-DB, MCP hosting/infra, cloud-provider configs, benchmarking. If an answer hinges on one of these, eliminate it. (See `exam-strategy.md` → *Scope boundary*.)
