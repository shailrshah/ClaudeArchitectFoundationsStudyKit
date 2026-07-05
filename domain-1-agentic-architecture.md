# Domain 1: Agentic Architecture & Orchestration
### Claude Certified Architect – Foundations — Study Guide (27% of exam — largest domain)

This domain tests whether you can reason about *how agentic systems are wired together*: the loop that drives a single agent, how a coordinator delegates to isolated subagents, how workflows are enforced deterministically, and how session state is persisted, resumed, and forked. The exam heavily rewards knowing **correct patterns vs. anti-patterns**, and it tests exact API/SDK details (stop_reason values, the `AgentDefinition` shape, hook return fields, the Task/Agent tool). Study those specifics, not just the concepts.

> Terminology note (important for exam-current material): the SDK is the **Claude Agent SDK** (renamed from "Claude Code SDK"). The subagent-spawning tool was **renamed from `Task` to `Agent`** in Claude Code v2.1.63. Current SDK releases emit `"Agent"` in `tool_use` blocks but still surface `"Task"` in the `system:init` tools list and in `permission_denials`. The exam guide phrases this topic as "the Task tool" — treat **Task and Agent as the same tool** and check for both names in code.

---

## 1. The Agentic Loop Lifecycle

### The concept
An agent is, in Anthropic's words, "just an LLM using tools based on environmental feedback in a loop." The loop is a deterministic, code-controlled cycle:

1. **Send** the conversation (`messages`) plus `tools` to Claude via the Messages API.
2. **Inspect `response.stop_reason`** to decide what to do next.
3. If Claude wants a tool, **execute the tool(s)** and append the results.
4. **Return the results** to Claude as the next `user` turn and loop again.
5. **Terminate** only when Claude signals it is done (`stop_reason == "end_turn"`).

### Why it matters
`stop_reason` is the **single machine-readable, load-bearing signal** for loop control. Anthropic designed it precisely so you never have to interpret Claude's natural-language output to decide whether to keep going. Getting this right is the difference between a robust agent and one that loops forever or terminates early.

### `stop_reason` values (memorize these)

| Value | Meaning | Loop action |
|---|---|---|
| `end_turn` | Claude finished its response naturally | **Terminate the loop** |
| `tool_use` | Claude wants to call one or more tools | Execute tools, append `tool_result`s, loop again |
| `max_tokens` | Hit the `max_tokens` cap you specified | Increase `max_tokens` / stream; do not treat as "done" |
| `model_context_window_exceeded` | Hit the **model's context window** limit (distinct from `max_tokens`) | The context is full — compact/trim history or start fresh; not "done" |
| `stop_sequence` | Hit a custom stop sequence | Handle per your app |
| `pause_turn` | A **server-side tool** loop (web search, code execution) hit its iteration cap and paused | Re-send the assistant turn to resume — do **not** inject a "Continue" message |
| `refusal` | Model declined for safety reasons | Surface it; `stop_details` carries the category. Don't blindly retry |

> **`max_tokens` vs `model_context_window_exceeded`** (both are truncation, but different causes): `max_tokens` = you set the output cap too low. `model_context_window_exceeded` = the *whole window* filled up. On Sonnet 4.5+ the API returns `model_context_window_exceeded` without a beta header (letting you request max tokens without knowing exact input size); older models need the `model-context-window-exceeded-2025-08-26` beta header, and the value is currently typed only in the SDKs' `beta` namespace.

### Correct loop (pseudocode)

```python
messages = [{"role": "user", "content": user_input}]
while True:
    response = client.messages.create(
        model="claude-opus-4-8", max_tokens=16000,
        tools=tools, messages=messages,
    )

    if response.stop_reason == "end_turn":
        break                                    # ← the ONLY correct termination signal

    if response.stop_reason == "max_tokens":     # output cap hit — resume with higher cap / stream
        raise TruncatedError("increase max_tokens")
    if response.stop_reason == "model_context_window_exceeded":  # whole window full (≠ max_tokens)
        raise ContextFullError("compact/trim history or start fresh")

    if response.stop_reason == "pause_turn":     # server-side tool paused
        messages.append({"role": "assistant", "content": response.content})
        continue                                  # re-send to resume; no "Continue" text

    # stop_reason == "tool_use": execute every tool_use block
    messages.append({"role": "assistant", "content": response.content})  # preserve tool_use blocks
    tool_results = []
    for block in response.content:
        if block.type == "tool_use":
            result = execute_tool(block.name, block.input)
            tool_results.append({
                "type": "tool_result",
                "tool_use_id": block.id,          # MUST match the tool_use block's id
                "content": result,
            })
    messages.append({"role": "user", "content": tool_results})  # ALL results in ONE user turn
```

### Correct patterns
- **Branch on `stop_reason`** — it is the control signal.
- **Append the full `response.content`** (not just text) so `tool_use` blocks are preserved for the next request.
- **Every `tool_result` carries the matching `tool_use_id`**; a failed tool returns a `tool_result` with `is_error: true` (don't drop it).
- **Return all parallel tool results in a single `user` message** (see §3).
- **Include a stopping-condition safety cap** (max iterations) as a *guardrail against runaways*, not as the primary termination mechanism.

### Anti-patterns (exam loves these)
- ❌ **Parsing Claude's natural-language text** to decide whether to stop ("if the reply contains 'done'/'finished', break"). Text is not a control signal; `stop_reason` is.
- ❌ **Checking assistant text as a completion indicator** instead of `end_turn`.
- ❌ **Using an arbitrary iteration cap as the *primary* termination logic** (e.g., "always loop exactly 5 times"). A cap is a safety net; `stop_reason == "end_turn"` is the real stop.
- ❌ Treating `max_tokens` or `pause_turn` as "the agent is finished."
- ❌ Injecting a "Continue." user message to resume a `pause_turn` — the API detects the trailing `server_tool_use` block and resumes automatically; an extra message corrupts the flow.
- ❌ Dropping `tool_use` blocks from history, or mismatching `tool_use_id`.

---

## 2. Multi-Agent Coordinator–Subagent (Hub-and-Spoke) Patterns

### The concept
A **coordinator** (orchestrator/lead) agent decomposes a task, **delegates** subtasks to **subagents**, manages inter-subagent communication, routing, and error handling, then **aggregates** the results. This is the hub-and-spoke topology: the coordinator is the hub; subagents are the spokes. It maps directly to Anthropic's **orchestrator-workers** pattern.

### Why it matters — context isolation is the whole point
Each subagent runs in its **own fresh conversation / context window**. Subagents **do NOT inherit the coordinator's conversation history, tool results, or system prompt.** Only the subagent's **final message** returns to the coordinator (as the Agent-tool result). Benefits:

- **Context isolation** — a research subagent can read dozens of files without polluting the coordinator's context; the coordinator gets a concise summary, not every file.
- **Parallelization** — independent subtasks finish in the time of the slowest, not the sum.
- **Specialized instructions** — each subagent has a tailored system prompt.
- **Tool restrictions** — a doc-reviewer can be limited to `Read`/`Grep` so it can never modify anything.

### What a subagent inherits (exam-precise)

| Subagent **receives** | Subagent **does NOT receive** |
|---|---|
| Its own system prompt (`AgentDefinition.prompt`) | The coordinator's conversation history or tool results |
| **The Agent tool's `prompt` string** (the only parent→child channel) | The coordinator's system prompt |
| Tool definitions (inherited, or the `tools` subset) | Preloaded skill content (unless listed in `skills`) |
| Project `CLAUDE.md` (if `settingSources` loads it) | |

**Consequence:** because the *only* channel from coordinator to subagent is the Agent tool's prompt string, you **must explicitly pass all needed context** (file paths, error messages, prior decisions) into that prompt. This is the most-tested subagent fact.

### The coordinator's responsibilities
- **Task decomposition** — split the goal into subtasks.
- **Delegation** — invoke subagents (via the Task/Agent tool) with fully-specified prompts.
- **Routing & communication** — decide which subagent handles what; relay results between them (subagents can't talk to each other directly — they route through the coordinator).
- **Error handling** — a subagent that ends early on an API error (rate limit, overload) returns partial text (if any) with a note it didn't finish, or an `Agent terminated early due to an API error` message. The coordinator must handle incomplete subagent results.
- **Result aggregation** — synthesize subagent outputs into the final answer.

### Key risk (exam calls this out)
**Overly narrow decomposition causing incomplete coverage.** If the coordinator splits the task too finely or misses a dimension, the aggregate result has gaps — each subagent did its slice correctly, but the union doesn't cover the whole problem. Mitigation: give the coordinator explicit decomposition guidance, and ensure subtask boundaries collectively cover the goal.

> **Sample Q7 (Multi-Agent Research):** reports covered only visual arts, missing music/writing/film; the coordinator decomposed "creative industries" into only "digital art / graphic design / photography." **Root cause = the coordinator's narrow decomposition**, NOT the (correctly-working) search/analysis/synthesis subagents. Blaming a downstream subagent is the trap.

### Correct patterns
- Pass **all** required context explicitly in each subagent prompt (they start blank).
- Use the coordinator for **task decomposition + aggregation**, not for doing the leaf work itself.
- Restrict subagent tools to the minimum needed (read-only for analysis agents).
- Delegate to a **cheaper model** for sub-tasks (e.g., `sonnet`/`haiku`) via the `model` field — this also avoids invalidating the main loop's prompt cache (which switching models mid-conversation would do).

### Anti-patterns
- ❌ Assuming subagents can see the coordinator's history "because they're part of the same run." They can't — context is isolated.
- ❌ Expecting subagents to communicate peer-to-peer. Communication is mediated by the coordinator.
- ❌ Decomposition so narrow that combined subagent output misses parts of the task.
- ❌ Treating a subagent's *intermediate* tool calls as visible to the coordinator (only the final message returns).

---

## 3. Subagent Invocation: the Task/Agent Tool & `AgentDefinition`

### The Task/Agent tool
Claude spawns subagents by calling the **Task tool (now named `Agent`)**. Critical requirement:

> **`allowedTools` must include `"Task"` / `"Agent"`.** Without it, subagent invocations fall through to the permission prompt (or are denied in non-interactive modes) instead of auto-approving. This is a frequently tested "why isn't my agent delegating?" gotcha.

Even with no custom subagents defined, Claude can always spawn the built-in **`general-purpose`** subagent via the Agent tool.

**Detecting delegation:** look for `tool_use` blocks where `name` is `"Agent"` (or legacy `"Task"`). Messages produced *inside* a subagent carry a `parent_tool_use_id`.

### `AgentDefinition` shape (memorize the required fields)

```typescript
type AgentDefinition = {
  description: string;      // REQUIRED — natural-language "when to use this agent"; Claude uses it to auto-delegate
  prompt: string;          // REQUIRED — the subagent's system prompt (role, expertise, constraints)
  tools?: string[];        // allowed tool names; OMITTED → inherits ALL parent tools
  disallowedTools?: string[]; // remove tools (supports mcp__server / mcp__* patterns)
  model?: string;          // 'fable'|'opus'|'sonnet'|'haiku'|'inherit'|full ID; default = main model
  skills?: string[];       // skills to preload into context
  mcpServers?: (string | object)[];
  maxTurns?: number;
  effort?: 'low'|'medium'|'high'|'xhigh'|'max'|number;
  permissionMode?: PermissionMode;
  background?: boolean;    // run as non-blocking background task
  memory?: 'user'|'project'|'local';
  initialPrompt?: string;  // first user turn when run as MAIN agent (ignored as subagent)
};
```

- `description` and `prompt` are the **only required fields.**
- `tools` **omitted → inherits all tools;** specified → restricted to that set.
- `model` accepts aliases (`opus`, `sonnet`, `haiku`, `fable`, `inherit`) or a full ID.
- **Two ways to define subagents:** (1) **programmatically** via the `agents` option on `query()` — recommended for SDK apps; (2) **filesystem-based** as markdown files with YAML frontmatter in `.claude/agents/`. Programmatic definitions **take precedence** over filesystem agents of the same name.

**Example (programmatic, TypeScript):**
```typescript
for await (const message of query({
  prompt: "Review the authentication module for security issues",
  options: {
    allowedTools: ["Read", "Grep", "Glob", "Agent"],   // ← Agent enables delegation
    agents: {
      "code-reviewer": {
        description: "Expert code review specialist. Use for security/quality reviews.",
        prompt: "You are a code review specialist... be thorough but concise.",
        tools: ["Read", "Grep", "Glob"],   // read-only: cannot modify files
        model: "sonnet",
      },
    },
  },
})) { /* ... */ }
```

### Parallel subagents
> **Multiple subagents run concurrently when Claude emits multiple Agent `tool_use` blocks in a single response.** Independent subtasks then finish in the time of the slowest rather than the sum. This is the SDK expression of the **parallelization** pattern (e.g., run `style-checker`, `security-scanner`, and `test-coverage` simultaneously).

*(Version note: since Claude Code v2.1.198 subagents run in the background by default; Claude sets `run_in_background: false` when it needs the result before continuing. The `background` field forces background execution. Since v2.1.172 subagents can spawn their own subagents up to a depth limit.)*

### Explicit vs. automatic invocation
- **Automatic:** Claude matches the task to a subagent using its `description`. Write clear, specific descriptions.
- **Explicit:** name it in the prompt — "Use the code-reviewer agent to…" — bypassing automatic matching.

### Correct patterns
- Always add `"Agent"` (and/or `"Task"`) to `allowedTools`.
- Write a `description` that says *when* to use the agent, not just what it does.
- Pass all context in the invocation prompt (subagents start blank).
- Emit multiple Agent calls in one turn to parallelize independent work.

### Anti-patterns
- ❌ Forgetting `"Task"`/`"Agent"` in `allowedTools` — then wondering why Claude answers directly instead of delegating.
- ❌ Assuming the subagent shares the parent's context — always pass it explicitly.
- ❌ Vague `description` fields that prevent Claude from matching the right subagent.

---

## 4. `fork_session` — Divergent Exploration from a Shared Baseline

### The concept
A **session** is the persisted conversation history (prompt, every tool call, every result, every response) the SDK writes to disk. **Forking** creates a **new session that starts with a copy of the original's history but diverges from that point.** The original's ID and history are unchanged; the fork gets its own session ID. You end up with **two independent sessions** you can resume separately.

Set it with `resume: <sessionId>` **plus** `forkSession: true` (TS) / `fork_session=True` (Python).

```python
# Fork from a shared baseline to explore an alternative
async for message in query(
    prompt="Instead of JWT, outline how OAuth2 would work",
    options=ClaudeAgentOptions(resume=session_id, fork_session=True, max_turns=5),
):
    if isinstance(message, ResultMessage):
        forked_id = message.session_id   # distinct from the original session_id
# Original session_id is untouched — resuming it continues the JWT thread
```

### Why it matters
Fork lets you try a different direction (a second design approach, a "what-if") **from a common baseline** without losing or contaminating the original thread. Contrast with plain **resume**, which *adds to* the same session. The exam's use case: "comparing two testing strategies or refactoring approaches from a shared codebase analysis."

> **Important nuance the exam may probe:** forking branches the **conversation history, not the filesystem.** If a forked agent edits files, those edits are real and visible to any session in the same directory. To branch/revert *file* changes, use file checkpointing, not fork.

### Correct patterns
- Use **fork** to explore alternatives while preserving the ability to return to the original.
- Use **resume** to continue/build on the same line of work.
- Use **continue** when you just want the most recent session and don't want to track an ID.

### Anti-patterns
- ❌ Expecting a fork to isolate filesystem changes (it doesn't — it isolates conversation history only).
- ❌ Using resume when you meant to branch (resume mutates the original session).

---

## 5. Session State, Persistence & Resumption

### The concept
The Messages API itself is **stateless** — you resend full history each turn. The **Agent SDK** adds persistence: it writes each session to disk as a `.jsonl` transcript. Returning to a session restores full context (files read, analysis done, decisions made).

| Goal | Mechanism |
|---|---|
| One-shot task, no follow-up | A single `query()` call — nothing extra |
| Multi-turn chat in one process | `ClaudeSDKClient` (Python) / `continue: true` (TS) — SDK tracks the ID for you |
| Resume most recent session (even after restart) | `continue`/`continue_conversation=True` — no ID needed |
| Resume a **specific** past session | Capture the `session_id`, pass it to `resume` |
| Branch to try an alternative | `resume` + `fork_session` (see §4) |
| Stateless, nothing on disk (TS only) | `persistSession: false` |

- **CLI:** `claude --resume <session-name>` resumes a specific session; `--continue` resumes the most recent.
- **Capture the ID** from the result message's `session_id` field (present on success and error).
- Transcripts live at `~/.claude/projects/<encoded-cwd>/<session-id>.jsonl`. **The `cwd` must match on resume** — a mismatched working directory is the #1 cause of "resume returned a fresh session." Session files are **local to the machine** that created them; to resume across hosts, move the transcript file or capture results as application state.
- Subagent transcripts persist **independently** of the main conversation and survive main-conversation compaction; you can resume a subagent by resuming its session and referencing the `agentId` from the Agent tool result.

### Exam nuance: resume with stale tool results vs. inject a fresh summary
The exam guide highlights: *"Why starting a new session with a structured summary is more reliable than resuming with stale tool results."* If files were modified since the session was captured, the persisted tool results (file reads) are now **stale**. Two options:
- **Resume** when prior context is **mostly valid** — and *inform the agent of specific file changes* for targeted re-analysis rather than full re-exploration.
- **Start fresh with an injected structured summary** when prior tool results are **stale**.

### Correct patterns
- Capture `session_id` from the result message when you'll need to resume.
- Match `cwd` when resuming.
- Use `resume` to recover from a `max_turns`/budget limit (resume with a higher limit).
- Inform a resumed session about specific file changes for targeted re-analysis.

### Anti-patterns
- ❌ Resuming from a different working directory and expecting the same history.
- ❌ Assuming session files are portable across machines without moving the transcript.
- ❌ Resuming with stale tool results when the underlying files have changed.

---

## 6. Multi-Step Workflows with Enforcement

### The concept: programmatic enforcement vs. prompt-based guidance
There are two ways to make an agent follow a required sequence:

- **Prompt-based guidance** — you *tell* the model to do X before Y in the system prompt. The model *usually* complies, but it's probabilistic — not guaranteed.
- **Programmatic enforcement** — you *make it structurally impossible* to skip a step, using **hooks** and **prerequisite gates** in code. This gives **deterministic compliance.**

### Why it matters
For anything with a hard requirement — **identity verification before a financial operation**, a policy check before an external action, prerequisite completion before the next stage — prompt guidance is insufficient. A well-crafted prompt has a non-zero failure rate and can be circumvented by prompt injection or model error.

> **Sample Q1 (Customer Support):** the agent skips `get_customer` and calls `lookup_order` on a stated name, causing wrong refunds. **Correct answer = a programmatic prerequisite that blocks `lookup_order`/`process_refund` until `get_customer` has returned a verified customer ID.** Enhancing the system prompt (B) or adding few-shot examples (C) rely on probabilistic compliance — insufficient when errors have financial consequences. A routing classifier (D) addresses tool *availability*, not tool *ordering*.

### Mechanisms
- **Prerequisite gates:** a `PreToolUse` hook that inspects session state and **denies** the financial-operation tool unless the identity-verification step has completed. Because a single hook returning `deny` blocks the call regardless of anything else, the gate is deterministic.
- **Prompt chaining (fixed sequential pipeline):** split the workflow into ordered steps with programmatic "gate" checks between them (see §8).
- **Structured handoff protocols for escalation:** when escalating to a human agent who **lacks access to the conversation transcript**, compile a structured summary — customer ID, root cause, refund amount, recommended action — rather than an ad-hoc natural-language toss-over.

### Correct patterns
- Enforce hard requirements (identity, authorization, safety) with **hooks/gates in code**.
- Use prompt guidance only for *soft* preferences where probabilistic compliance is acceptable.
- Define explicit, structured handoff contracts for escalation paths.
- Decompose multi-concern requests into distinct items, investigate each in parallel using shared context, then synthesize a unified resolution.

### Anti-patterns
- ❌ Relying on "the system prompt says to verify identity first" as your security control.
- ❌ Treating prompt instructions as deterministic guarantees.
- ❌ Ad-hoc, unstructured escalation with no defined state transfer.

---

## 7. Agent SDK Hooks (PostToolUse, PreToolUse) — Interception & Enforcement

### The concept
**Hooks** are callback functions that run *your* code at defined points in agent execution — most importantly **`PreToolUse`** (before a tool runs; can block or modify) and **`PostToolUse`** (after a tool returns; can inject context or replace output). Hooks are how you make behavior deterministic rather than prompt-dependent.

Register them via the `hooks` option, keyed by event name, with optional **matchers** (e.g., `"Write|Edit"`, or regex like `^mcp__`) that filter which tool calls trigger the callback.

### PreToolUse — block or modify a tool call
The callback returns `hookSpecificOutput` with a `permissionDecision`:

| `permissionDecision` | Effect |
|---|---|
| `"allow"` | Auto-approve (skip the permission prompt) |
| `"deny"` | **Block the tool call**; `permissionDecisionReason` tells the model why |
| `"ask"` | Force a user permission prompt |
| `"defer"` | End the query to resume later |

Precedence when multiple hooks/rules apply: **`deny` > `defer` > `ask` > `allow`.** Any `deny` blocks the call.

**Block a policy-violating action (PreToolUse) — e.g. refunds exceeding $500:**
```typescript
const blockLargeRefund: HookCallback = async (input) => {
  const preInput = input as PreToolUseHookInput;
  const amount = (preInput.tool_input as any).amount ?? 0;
  if (preInput.tool_name === "process_refund" && amount > 500) {
    return {
      hookSpecificOutput: {
        hookEventName: preInput.hook_event_name,
        permissionDecision: "deny",                       // ← deterministic block
        permissionDecisionReason: "Refunds over $500 require human escalation.",
      },
    };
  }
  return {};   // {} = allow unchanged
};
```

**Modify/normalize tool input (PreToolUse):** return `updatedInput` inside `hookSpecificOutput` **together with `permissionDecision: "allow"`** (or `"ask"`). `updatedInput` alone at the top level is ignored — a common bug.

### PostToolUse — interception & data normalization
`PostToolUse` fires after a tool returns. The exam's canonical use: **normalize heterogeneous data formats** (Unix timestamps, ISO 8601, numeric status codes) from different MCP tools before the agent processes them. Use it to:
- **Normalize / transform data** — set `updatedToolOutput` to **replace the tool's output before Claude sees it** (works for any tool, both SDKs; the older `updatedMCPToolOutput` is MCP-only and deprecated).
- **Add context** — set `additionalContext` in `hookSpecificOutput` to append information to the tool result.
- **Log / audit / notify** — e.g., POST every tool call to an audit trail (use **async output**, `{ async: true }`, for pure side effects).

### Available hooks (know the tool-lifecycle ones)
`PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `UserPromptSubmit`, `Stop`, `SubagentStart`, `SubagentStop`, `PreCompact`, `PermissionRequest`, `SessionStart`/`SessionEnd` (TS), `Notification`, and more. For the exam, focus on **PreToolUse (block/modify)** and **PostToolUse (intercept/normalize)**.

### `canUseTool` vs. PreToolUse hook (subtle but tested)
`canUseTool` runs **only when the permission flow resolves to a prompt** — not for calls already auto-approved by `allowedTools`/rules/`permissionMode`. **To gate *every* tool call, use a `PreToolUse` hook**, not `canUseTool`.

### Correct patterns
- Enforce policy with a `PreToolUse` hook returning `deny` — deterministic and injection-resistant. Choose hooks over prompt-based enforcement when business rules require **guaranteed** compliance.
- Normalize tool data with `PostToolUse` `updatedToolOutput` / `additionalContext`.
- Catch errors *inside* hooks — an unhandled exception can interrupt the agent.

### Anti-patterns
- ❌ Putting `updatedInput` at the top level instead of inside `hookSpecificOutput` (silently ignored).
- ❌ Using `canUseTool` to gate *all* calls (it only fires on prompts).
- ❌ Relying on prompt instructions when the exam scenario says "guaranteed compliance" or "financial consequences."

---

## 8. Task Decomposition Strategies

Anthropic groups agentic systems into **workflows** (LLMs + tools orchestrated through **predefined code paths** — predictable) and **agents** (LLMs that **dynamically direct their own** process and tool use — flexible). Decomposition strategy follows from which you need:

### Fixed sequential pipelines — prompt chaining
Decompose the task into a **known, ordered sequence** of steps; each LLM call processes the previous output. Add programmatic **gate** checks between steps. **Use when** the subtasks are predictable and can be hardcoded (e.g., analyze each file individually, then run a cross-file integration pass). Trades latency for accuracy and control.

Related fixed workflow patterns to recognize:
- **Routing** — classify input, dispatch to a specialized handler (route easy queries to Haiku, hard ones to Opus). Use when categories are distinct and classification is reliable.
- **Parallelization** — run independent calls concurrently and aggregate (**sectioning**), or run the same task repeatedly for diverse takes (**voting**).

### Dynamic adaptive decomposition — orchestrator-workers
A central LLM **breaks down the task at runtime**, delegates to workers, and synthesizes results. The distinguishing property: **subtasks are NOT predefined** — they're determined by the orchestrator based on the specific input. **Use when you can't predict the subtasks in advance** (e.g., "add comprehensive tests to a legacy codebase" — first map structure, identify high-impact areas, then create a prioritized plan that adapts as dependencies are discovered).

- **Evaluator-optimizer** — one LLM generates, another evaluates and gives feedback in a loop; use when you have clear evaluation criteria and iterative refinement adds value.

### Choosing (exam heuristic)
- **Predictable steps →** fixed pipeline / prompt chaining (simpler, cheaper, more controllable). e.g. a multi-aspect code review broken into sequential passes.
- **Unpredictable, input-dependent steps →** dynamic decomposition / orchestrator-workers. e.g. open-ended investigation tasks.
- **Simplicity first:** the smallest solution that works. Add agentic complexity only when it demonstrably improves outcomes.

### Anti-patterns
- ❌ Using a rigid fixed pipeline for a task whose subtasks vary per input (forces awkward workarounds and misses cases).
- ❌ Reaching for a full multi-agent orchestrator when a single LLM call or a simple chain would do (unnecessary cost, latency, and failure surface).

---

## Key Exam Takeaways

- **`stop_reason` is the loop control signal.** Loop while `tool_use`; terminate on `end_turn`. Never parse natural-language text or use an arbitrary iteration count as the primary termination — a cap is only a safety guardrail.
- **`pause_turn`** (server-side tools) resumes by **re-sending the assistant turn**, not by injecting a "Continue" message. Neither `max_tokens` nor `model_context_window_exceeded` means "done" — the former is your output cap, the latter is the whole window filling up (7 values total). Handle `refusal`.
- **Preserve full `response.content`** (including `tool_use` blocks); every `tool_result` needs the matching **`tool_use_id`**; return **all parallel tool results in one `user` message**.
- **Coordinator–subagent = orchestrator-workers hub-and-spoke.** Coordinator does decomposition, delegation, routing, error handling, aggregation.
- **Subagents have ISOLATED context** — no coordinator history, tool results, or system prompt. **The Agent tool's prompt string is the only parent→child channel — pass all context explicitly.** Only the subagent's final message returns.
- **Risk: overly narrow decomposition → incomplete coverage** (Q7). Blame the coordinator's decomposition, not the correctly-working subagents.
- **Subagents are invoked via the Task/Agent tool; `allowedTools` MUST include `"Task"`/`"Agent"`** or delegation silently won't happen. (Tool renamed `Task` → `Agent` in v2.1.63; check both names.)
- **`AgentDefinition` requires `description` + `prompt`.** `tools` omitted → inherits all; `model` can downgrade per-subagent. Define programmatically (`agents` option, takes precedence) or as `.claude/agents/*.md`.
- **Parallel subagents = multiple Agent `tool_use` blocks in one response.**
- **`fork_session` = branch from a shared baseline** into a new session ID; original untouched. It branches **conversation history, not the filesystem.** `resume` continues the same session; `continue` grabs the most recent.
- **Session state persists to disk** (`~/.claude/projects/<encoded-cwd>/<id>.jsonl`); `--resume <session-name>` / `resume` needs a **matching `cwd`**. Start fresh with an injected summary when prior tool results are stale.
- **Programmatic enforcement (hooks / prerequisite gates) > prompt guidance** for hard requirements (Q1). Identity verification before financial ops must be a **deterministic gate**, not a prompt instruction.
- **`PreToolUse` hook** blocks/modifies via `hookSpecificOutput.permissionDecision` (`allow`/`deny`/`ask`/`defer`); precedence `deny > defer > ask > allow`. `updatedInput` must sit inside `hookSpecificOutput` with `permissionDecision: "allow"`.
- **`PostToolUse` hook** intercepts/normalizes: `updatedToolOutput` replaces output before Claude sees it (normalize timestamps/status codes); `additionalContext` appends to the result.
- **To gate *every* tool call use a `PreToolUse` hook**, not `canUseTool` (which only fires on permission prompts).
- **Fixed sequential pipeline (prompt chaining)** for predictable steps; **dynamic adaptive decomposition (orchestrator-workers)** when subtasks can't be predicted. Keep it simple.

---

## References

- Claude Agent SDK — Subagents (AgentDefinition, Task/Agent tool, context isolation, parallel/dynamic subagents, resume): https://code.claude.com/docs/en/agent-sdk/subagents
- Claude Agent SDK — Work with sessions (persistence, resume, `forkSession`/`fork_session`, `continue`, cross-host): https://code.claude.com/docs/en/agent-sdk/sessions
- Claude Agent SDK — TypeScript reference (`AgentDefinition` type, `agents`/`resume`/`forkSession` options, `canUseTool`): https://code.claude.com/docs/en/agent-sdk/typescript
- Claude Agent SDK — Hooks (PreToolUse/PostToolUse, `permissionDecision`, `updatedToolOutput`, `additionalContext`, matchers): https://code.claude.com/docs/en/agent-sdk/hooks
- Anthropic Engineering — "Building effective agents" (workflows vs. agents; prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer): https://www.anthropic.com/engineering/building-effective-agents
- Claude API — Handling stop reasons / tool use overview (`stop_reason` values incl. `pause_turn`, tool-use loop, `tool_use_id`): https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview and https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons
- Claude Code — Subagents (filesystem `.claude/agents/` definitions, built-in subagents): https://code.claude.com/docs/en/sub-agents
- Claude Code — Hooks reference (JSON output schema, matcher patterns): https://code.claude.com/docs/en/hooks

**Currency flags:** Task→Agent tool rename (v2.1.63); Claude Code SDK → Claude Agent SDK rename; subagents default to background execution (v2.1.198); nested subagents (v2.1.172); removal of the experimental V2 session API (TS SDK 0.3.142) in favor of `query()` + session options.
