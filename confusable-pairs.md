# Confusable Pairs — When to Pick X vs Y

The exam is built on **near-identical option pairs**: two answers that both look plausible, where one is the proportionate root-cause fix and the other is its over-engineered / probabilistic / mis-scoped twin. This table collects every such pair the study files contrast, with a one-line decision rule. Drill these until the distinction is automatic — recognizing *which pair a question is testing* is often faster than reasoning from scratch.

Facts condensed from `domain-1`…`domain-5` and `exam-strategy.md`; section refs point back for detail. See also `cheatsheet.md` for the flat fact list.

---

## Domain 1 — Agentic Architecture

| A vs B | Pick **A** when… | Pick **B** when… |
|---|---|---|
| **`end_turn` vs `max_tokens`/`pause_turn` as "done"** (§1) | `end_turn` — the only true completion | The others are NOT done: `max_tokens`=raise cap; `pause_turn`=re-send assistant turn |
| **`max_tokens` vs `model_context_window_exceeded`** (§1) | Your output cap was too low → raise it / stream | The whole window filled → compact/trim history or start fresh |
| **`stop_reason` branch vs parsing assistant text** (§1) | Always — `stop_reason` is the machine signal | Never parse text / count iterations as the *primary* stop (cap = safety net only) |
| **Programmatic gate vs prompt instruction** (§6, Q1) | Hard requirement w/ financial/safety/legal stakes → deterministic hook/gate | Only for *soft* preferences where probabilistic compliance is acceptable |
| **`PreToolUse` hook vs `canUseTool`** (§7) | You must gate **every** tool call | Only when the permission flow already resolves to a prompt (auto-approved calls skip `canUseTool`) |
| **`fork_session` vs `resume`** (§4) | Branch to explore an alternative from a shared baseline (new session id; original untouched) | Continue/build on the *same* line of work (mutates that session) |
| **fork branches history vs branches files** (§4) | Fork isolates **conversation history** only | It does NOT isolate filesystem edits — use file checkpointing for that |
| **Resume vs start-fresh-with-summary** (§5) | Prior context mostly valid → resume + inform of specific file changes | Prior tool results are **stale** → start fresh with an injected structured summary |
| **`tools` omitted vs specified in AgentDefinition** (§3) | Omitted → subagent inherits **all** parent tools | Specified → restrict to that exact set (least privilege) |
| **Blame coordinator vs blame subagent** (§2, Q7) | Coverage gap though each subagent "succeeded" → coordinator's narrow **decomposition** | (trap) Never blame a subagent that completed its assigned scope correctly |
| **Fixed pipeline vs dynamic decomposition** (§8) | Steps are **predictable** → prompt chaining (cheaper, controllable) | Subtasks depend on runtime findings → orchestrator-workers |

## Domain 2 — Tool Design & MCP

| A vs B | Pick **A** when… | Pick **B** when… |
|---|---|---|
| **`isError:true` (result) vs JSON-RPC `error` (protocol)** (§2.2) | Execution/business/validation failure — so the **model reads it and adapts** | Protocol issue: unknown tool, invalid arguments (client/transport layer) |
| **Empty result vs access failure** (§2.2) | Query matched nothing → `isError:false`, empty array (a valid answer) | Datastore down/timeout/auth → `isError:true`, transient (don't report as "nothing found") |
| **Transient vs business error** (§2.2) | Timeout/rate-limit → `isRetryable:true`, retry is safe | Policy/rule violation → `isRetryable:false`, retry can't help; explain to user |
| **Local recovery vs propagate to coordinator** (§2.2) | Transient/validation error the subagent can fix itself | Unrecoverable → propagate + partial results + what-was-attempted |
| **`tool_choice: auto` vs `any`** (§2.3) | Output may legitimately be text; Claude decides whether to call a tool | You must **guarantee** a tool call (prefills, suppresses pre-text) |
| **`tool_choice: any` vs forced `{type:"tool",name:"X"}`** (§2.3) | Any tool is fine — just guarantee *a* call | A **specific** tool must run first (ordered pipeline, e.g. `extract_metadata`) |
| **Split vs consolidate tools** (§2.1) | One **fuzzy generic** tool (`analyze_document`) → split into purpose-specific tools | Many **near-duplicate action** tools → consolidate into one + `action` enum |
| **Rename/namespace vs split** (§2.1) | Two tools **overlap/collide** → rename or namespace (`github_list_prs`) | A single tool's scope is fuzzy → split it |
| **Expand description vs add few-shot / classifier** (§2.1, Q2) | Misrouting from thin descriptions → expand them (root cause, low-effort) | (traps) Few-shot adds tokens without fixing it; a routing classifier over-engineers |
| **MCP resource vs MCP tool** (§2.4) | Read a catalog/data directly (`@server:proto://path`) → skip exploratory calls | Perform an action / need branching logic → tool call |
| **`.mcp.json` vs `~/.claude.json`** (§2.4) | Project scope: team-shared, committed to git | User/local scope: personal or experimental servers |
| **`${VAR}` vs `${VAR:-default}`** (§2.4) | Fail hard if the secret/var is unset | Fall back to a default when unset |
| **Grep vs Glob** (§2.5) | Search *inside* file contents (regex, function names, errors) | Find files *by path/name* pattern (`**/*.test.tsx`) |
| **Edit vs Read+Write** (§2.5) | A unique anchor string exists for a targeted change | No unique anchor (string repeats) → read whole file, modify, write back |
| **Scoped cross-role tool vs all tools** (§2.3, Q9) | High-frequency simple need → one scoped tool (`verify_fact`); route complex via coordinator | (trap) "give it all the web-search tools" over-provisions & invites misuse |

## Domain 3 — Claude Code Config

| A vs B | Pick **A** when… | Pick **B** when… |
|---|---|---|
| **Project CLAUDE.md vs user `~/.claude/CLAUDE.md`** (§3.1) | Team standards everyone should get (committed to VCS) | Personal, always-on prefs (not shared). New teammate missing rules? They were user-level. |
| **`.claude/commands/` vs `~/.claude/commands/`** (§3.3, Q4) | Team command shipped via the repo (project, VCS-shared) | Personal command in your home dir (not shared) |
| **CLAUDE.md vs `.claude/rules/` (globs)** (§3.3, Q6) | Universal standards every session needs (always loaded) | Conventions tied to file types spread across dirs → glob rules (auto-apply, lazy-load) |
| **`.claude/rules/` glob vs per-directory CLAUDE.md** (§3.3) | One convention spans many directories (`**/*.test.tsx`) | Convention is truly local to one subtree |
| **Skills vs CLAUDE.md/rules** (§3.3) | On-demand task workflow / verbose procedure (zero cost until invoked) | Always-applicable standards & conventions |
| **`@import` vs path-scoped rules** (§3.1, §3.2) | Organize config into modular files (does NOT save tokens) | Want organization **and** lazy token loading → rules w/ `paths:` |
| **`context: fork` vs default skill context** (§3.3) | Skill produces verbose/exploratory output → isolate it (no pollution) | Skill directly contributes to the conversation / needs history |
| **Plan mode vs direct execution** (§3.4, Q5) | Multi-file, architectural, multiple valid approaches (complexity stated up front) | Single-file, clearly-scoped change with a clear solution |
| **Single detailed message vs sequential fixes** (§3.5) | Fixes **interact** → give all in one message so Claude reconciles them | Problems are **independent** → fix one at a time |
| **`-p`/`--print` vs interactive** (§3.6, Q10) | CI/CD, non-interactive (prevents input hangs) | Local exploration where you'll clarify interactively |
| **Independent review instance vs same session** (§3.6) | Reviewing generated code → fresh instance catches more | (trap) The generating session is biased toward its own work |

## Domain 4 — Prompt Engineering & Structured Output

| A vs B | Pick **A** when… | Pick **B** when… |
|---|---|---|
| **Explicit categorical criteria vs "be conservative"/vague** (§4.1) | Always — concrete, testable criteria give consistent output | (trap) Vague adjectives drift between runs and suppress recall |
| **Few-shot examples vs prose instructions** (§4.2) | Format/consistency/generalization matters & instructions drift | Fully deterministic task where examples add nothing |
| **Schema eliminates syntax vs semantic errors** (§4.3) | Schema/tool_use guarantees valid JSON, types, required fields, enums | It does NOT guarantee sums, right-field placement, or factual correctness |
| **Required vs nullable/optional field** (§4.3) | The source **always** has the value | Source may lack it → nullable prevents fabrication |
| **Retry-with-feedback vs nullable field** (§4.4) | Validation failed on **format/structure** the model can re-emit | Info is genuinely **absent** from source → retry just hallucinates |
| **`tool_choice: auto` vs `any`** (§4.3) | Output may legitimately be text | Must guarantee structured output regardless of input |
| **Batch API vs synchronous API** (§4.5, Q11) | Non-blocking, latency-tolerant (overnight report, bulk) → 50% cheaper | Blocking/interactive (pre-merge check) → sync; batch has no latency SLA |
| **Independent review vs self-review** (§4.6) | Catching subtle bugs matters → fresh instance | (trap) Self-review retains its own reasoning, won't challenge itself |
| **Multi-pass vs single-pass review** (§4.6, Q12) | Large multi-file PR → per-file + cross-file passes (avoid attention dilution) | (trap) "Bigger context window / one pass" doesn't fix attention quality |
| **Confidence field + downstream routing vs hard prompt filter** (§4.1, §4.6) | Emit confidence/severity, filter or route downstream | (trap) Hard prompt filtering ("only high-confidence") suppresses recall |

## Domain 5 — Context Management & Reliability

| A vs B | Pick **A** when… | Pick **B** when… |
|---|---|---|
| **Case-facts block vs rolling summary** (§5.1) | Preserve numbers/dates/commitments → typed facts OUTSIDE summarized history | (trap) Progressive summarization dilutes transactional facts |
| **Trim to relevant fields vs pass raw payload** (§5.1) | Downstream context is tight / results accumulate → keep ~5 fields, structured | Only when a human reads it verbatim & budget is ample |
| **Key info at start/end vs buried in middle** (§5.1) | Put summaries at top, query at end, use section headers | (trap) Middle-buried facts get silently dropped (lost-in-the-middle) |
| **Bigger context window vs better curation** (§5.1) | Curate what's in context — accuracy degrades as tokens grow | (trap) A larger window does not improve attention quality |
| **Escalate immediately vs offer resolution first** (§5.2) | Explicit human request, policy gap, or can't make progress | Issue is straightforward & in-policy → resolve, escalate only if they reiterate |
| **Explicit escalation criteria vs sentiment/confidence proxy** (§5.2, Q3) | Enumerated criteria + few-shot examples | (trap) Anger ≠ complexity; self-confidence is poorly calibrated |
| **Ask for another identifier vs heuristic guess** (§5.2) | Multiple record matches → request order ID / email / last-4 | (trap) Never guess "most likely" account — risks acting on the wrong one |
| **Structured error context vs generic status** (§5.3, Q8) | failure_type + attempted + partial results + alternatives → coordinator can recover | (trap) "search unavailable" hides everything the coordinator needs |
| **Access failure vs valid empty result** (§5.3) | Timeout/503/auth → retryable, retry or route around | "No orders match" → legitimate answer, accept without retry |
| **Stratified per-type sampling vs aggregate accuracy** (§5.5) | Automating extraction → validate per doc-type & field | (trap) A 97% aggregate can mask a failing document type |
| **Annotate conflict w/ attribution vs pick one value** (§5.6) | Conflicting credible sources → keep both + source + dates | (trap) Arbitrarily selecting one value destroys provenance |
| **Preserve claim-source mapping vs summarize to prose** (§5.6) | Downstream needs provenance (URLs, excerpts, dates) to verify/reconcile | Only a final, already-verified, non-technical summary |

---

*Every "(trap)" cell is the option the exam plants for someone with incomplete knowledge — the archetypes catalogued in `exam-strategy.md`. If you can name the pair, you can eliminate the twin.*
