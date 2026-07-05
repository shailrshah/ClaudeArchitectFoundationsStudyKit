# Domain 2: Tool Design & MCP Integration
*(≈18% of the Claude Certified Architect – Foundations exam)*

This domain tests whether you can design tool interfaces an LLM can select reliably, return errors an agent can recover from, distribute tools so agents stay on-task, wire MCP servers into Claude Code correctly, and use the built-in tools appropriately. The exam heavily favors **correct-pattern vs anti-pattern** discrimination — memorize the pairs.

---

## 2.1 Effective Tool Interfaces

### Why it matters
The tool **description is the primary mechanism Claude uses to decide which tool to call and how to call it.** Anthropic states this explicitly: *"Provide extremely detailed descriptions. This is by far the most important factor in tool performance."* The API assembles your tool definitions into a system prompt; the model has nothing else to go on. Minimal descriptions produce unreliable selection — especially when several tools do similar things.

### The tool definition shape (Messages API)
| Field | Requirement |
|---|---|
| `name` | Must match `^[a-zA-Z0-9_-]{1,64}$` |
| `description` | Detailed plaintext: what it does, **when to use it (and when not)**, what each param means, what it returns/doesn't return, caveats |
| `input_schema` | JSON Schema object defining parameters |
| `input_examples` | *(Optional)* array of schema-valid example inputs — best for complex/nested/format-sensitive inputs |

### Correct pattern — rich, bounded description
```json
{
  "name": "get_stock_price",
  "description": "Retrieves the current stock price for a given ticker symbol. The ticker symbol must be a valid symbol for a publicly traded company on a major US stock exchange like NYSE or NASDAQ. The tool will return the latest trade price in USD. It should be used when the user asks about the current or most recent price of a specific stock. It will not provide any other information about the stock or company.",
  "input_schema": {
    "type": "object",
    "properties": {
      "ticker": { "type": "string", "description": "The stock ticker symbol, e.g. AAPL for Apple Inc." }
    },
    "required": ["ticker"]
  }
}
```
This says **what** it does, **when** to use it, **what it returns** (price in USD), and its **boundaries** (nothing else about the company).

### Anti-pattern — minimal description
```json
{ "name": "get_stock_price", "description": "Gets the stock price for a ticker.",
  "input_schema": { "type": "object", "properties": { "ticker": { "type": "string" } }, "required": ["ticker"] } }
```
Too brief; leaves the model guessing about behavior, inputs, and boundaries → unreliable selection.

**Rule of thumb:** aim for **3–4+ sentences** per description. Include input formats, example queries, edge cases, and explicit boundaries. For complex inputs, add `input_examples` (each must validate against `input_schema`; not supported for server-side tools).

### Ambiguous / overlapping descriptions cause misrouting
The classic exam scenario: `analyze_content` vs `analyze_document`. If both descriptions are vague and overlapping, Claude cannot tell which to pick and **misroutes**. Anthropic engineering guidance: *"When tools overlap in function or have a vague purpose, agents can get confused about which ones to use."*

**Fixes the exam expects:**
- **Split generic tools into purpose-specific ones** with clearly defined I/O contracts (e.g., splitting a generic `analyze_document` into `extract_data_points`, `summarize_content`, and `verify_claim_against_source`).
- **Rename to eliminate overlap** — e.g., renaming `analyze_content` to `extract_web_results` with a web-specific description.
- **Namespacing** — prefix by service or resource: `github_list_prs`, `slack_send_message`, `jira_search`.

### Consolidation vs splitting — know both directions
Both appear on the exam and are **not contradictory**:
- **Consolidate** when you have many near-identical action tools on one resource: replace `create_pr`/`review_pr`/`merge_pr` with one tool taking an `action` enum. Fewer, more capable tools reduce selection ambiguity.
- **Split** when one generic tool has a **fuzzy, overlapping purpose** (`analyze_content`) — break into purpose-specific tools with distinct I/O.

The unifying principle: **each tool has one clear, distinct purpose; the surface has no ambiguous overlap.**

### System-prompt keyword sensitivity can override tool descriptions
Tool descriptions live in the constructed system prompt, so **strong keywords elsewhere in the system prompt can bias or override tool selection.** If the system prompt says "always search the knowledge base first," Claude may over-prefer a search tool even when a more specific tool fits. Keep tool descriptions factual and neutral, and review the system prompt for keyword-sensitive instructions that might override well-written tool descriptions.

### High-signal responses
*"Tool implementations should take care to return only high-signal information back to agents."* Return **semantic, stable identifiers** (slugs, readable names) rather than opaque UUIDs. Consider a `response_format` enum (`concise`/`detailed`); apply pagination/filtering/truncation with sensible defaults. (Claude Code defaults to a ~25,000-token response cap.)

---

## 2.2 Structured Error Responses for MCP Tools

### Why it matters
An agent can only recover from a failure it understands. A uniform `"Operation failed"` gives the model nothing to act on. Anthropic engineering guidance: *"you can prompt-engineer your error responses to clearly communicate specific and actionable improvements, rather than opaque error codes or tracebacks."*

### MCP's two error mechanisms — the key distinction
MCP tools use **two different** error channels:

1. **Protocol errors** — standard JSON-RPC `error` object. For *unknown tool*, *invalid arguments (malformed request)*, *server errors*.
   ```json
   { "jsonrpc": "2.0", "id": 3,
     "error": { "code": -32602, "message": "Unknown tool: invalid_tool_name" } }
   ```
2. **Tool execution errors** — returned as a **normal successful JSON-RPC result** with the **`isError: true`** flag inside `result`. For API failures, invalid input data, business-logic errors. This is the flag the exam tests.
   ```json
   { "jsonrpc": "2.0", "id": 4,
     "result": {
       "content": [ { "type": "text", "text": "Failed to fetch weather data: API rate limit exceeded" } ],
       "isError": true
     } }
   ```

**Critical exam point:** execution errors are reported *in the result with `isError: true`*, **not** as a JSON-RPC `error`. This is so the error text is fed back to the model, which can then read it and adapt. A JSON-RPC protocol `error` is for the client/transport layer.

### Distinguish error categories so the agent recovers correctly
| Category | Example | Retryable? |
|---|---|---|
| **Transient** | timeout, service unavailable, rate limit | Yes — retry (often with backoff) |
| **Validation** | bad/missing input, wrong format | No as-is — fix input, then retry |
| **Business/policy** | policy violation, rule failure | **No** — must not retry; needs different action |
| **Permission** | not authorized, missing scope | No — escalate / obtain access |

### Correct pattern — structured, categorized error payload
Put machine-readable metadata *and* a human-readable message in the `text` content so the model can branch:
```json
{
  "content": [
    { "type": "text", "text": "{\"errorCategory\":\"business\",\"isRetryable\":false,\"message\":\"Refund denied: order older than 90-day window. Do not retry; offer store credit instead.\"}" }
  ],
  "isError": true
}
```
- `errorCategory` — transient | validation | business | permission
- `isRetryable` — boolean; **`false` for business-rule violations** (retrying just wastes turns and can loop)
- human-readable `message` — states the cause *and the corrective action*. Include **customer-friendly explanations** for business-rule violations so the agent can communicate appropriately.

### Anti-pattern — opaque uniform failure
```json
{ "content": [ { "type": "text", "text": "Operation failed" } ], "isError": true }
```
Prevents recovery: the agent can't tell retryable from terminal, can't fix input, can't escalate. It may blindly retry a non-retryable business error.

### Two subtler exam points
- **Local recovery in subagents:** a subagent should attempt recovery from recoverable (transient/validation) errors *locally* and only propagate to the coordinator errors it cannot resolve — along with partial results and what was attempted. Keep failure noise out of the parent context.
- **Access failure ≠ valid empty result:** an empty list because "no records match" (success, `isError:false`, empty array) is fundamentally different from "could not read the datastore" (`isError:true`, permission/transient). Conflating them makes the agent treat an outage as "nothing found." Return them distinctly.

---

## 2.3 Tool Distribution & `tool_choice`

### Why it matters
*"More tools don't always lead to better outcomes."* Too many tools degrades selection reliability by increasing decision complexity, and agents given tools outside their specialization will **misuse** them (e.g., a synthesis agent attempting web searches). (The exam guide's illustrative figure is **18 vs. 4–5**; Anthropic's sourced guidance flags **~20+ tools** as the point where you should add a tool-search mechanism. Either way: scope tightly.) Anthropic recommends *"building a few thoughtful tools targeting specific high-impact workflows … and scaling up from there."*

### Scoped tool access
Give each agent only the tools its role needs, with **limited cross-role tools for specific high-frequency needs**. A research subagent gets read/search tools; a deploy agent gets deploy tools. Replacing a broad generic tool with a **constrained alternative** (e.g., replacing `fetch_url` with `load_document` that validates document URLs) is a recommended remedy when an agent misuses a powerful tool. In Claude Code this maps to per-agent `tools`/`disallowedTools`.

### `tool_choice` — the four values (Messages API)
| Value | Behavior |
|---|---|
| `{"type":"auto"}` | Claude decides whether to call any tool. **Default when `tools` are provided.** |
| `{"type":"any"}` | Claude **must** use one of the tools, but not a specific one. Guarantees a tool call rather than conversational text. |
| `{"type":"tool","name":"get_weather"}` | **Forces** that specific tool. |
| `{"type":"none"}` | Prevents all tool use. **Default when no `tools` provided.** |

**Exam-critical caveats:**
- With `any` or `tool`, the API **prefills the assistant turn to force a tool call**, so Claude **won't emit natural-language text before the `tool_use` block.** If you want commentary *and* a specific tool, use `auto` + an instruction in the user message.
- **Forcing a tool first** (e.g., `{"type":"tool","name":"extract_metadata"}` to ensure metadata extraction runs before enrichment tools) is the pattern for ordered pipelines — then process subsequent steps in follow-up turns.
- With **extended thinking**, only `auto` and `none` are supported; `any` and `tool` **error**.
- Changing `tool_choice` **invalidates the cached *messages* portion** under prompt caching (the cached tool definitions and system prompt stay cached).

---

## 2.4 MCP Server Integration into Claude Code

### The three configuration scopes
| Scope | Stored in | Visibility | Shared via git? |
|---|---|---|---|
| **local** *(default)* | `~/.claude.json` (under this project's path) | Current project, you only | No |
| **project** | **`.mcp.json`** in the project root | Anyone who checks out the repo | **Yes** |
| **user** | `~/.claude.json` (global entry) | All your projects | No |

`.mcp.json` = **project scope**, meant to be committed so the team shares server config. User-level `~/.claude.json` = personal/experimental servers. Precedence when names collide (highest→lowest): local → project → user.

Add servers via CLI:
```bash
claude mcp add --transport http github --scope project https://api.githubcopilot.com/mcp/
claude mcp add --transport stdio db --scope local -- npx -y @bytebase/dbhub --dsn "$DSN"
# --scope values: local | project | user
```

### `.mcp.json` format + environment-variable expansion
Tools from **all connected servers are discovered at connection time** (`tools/list`) and are available simultaneously to the agent. Env-var expansion lets you commit `.mcp.json` **without hardcoding secrets**:

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "${GITHUB_MCP_URL:-https://api.githubcopilot.com/mcp/}",
      "headers": { "Authorization": "Bearer ${GITHUB_TOKEN}" }
    },
    "local-db": {
      "type": "stdio",
      "command": "${CLAUDE_PROJECT_DIR}/bin/db-server",
      "args": ["--config", "${CONFIG_PATH:-/etc/default.conf}"],
      "env": { "DB_URL": "${DB_CONNECTION_STRING}" }
    }
  }
}
```
**Expansion syntax:**
- `${VAR}` — expands to the env var; if unset, config **fails to parse**.
- `${VAR:-default}` — expands to `VAR`, or the literal `default` if unset.

**Supported fields:** `command`, `args`, `env`, `url`, `headers`.

### Transports
- **stdio** — `"type":"stdio"`, local process, uses `command` + `args` (+ `env`). In `claude mcp add`, separate server command with `--`.
- **HTTP (streamable)** — `"type":"http"`, remote, uses `url` + `headers`.
- **SSE** — `"type":"sse"`, remote (legacy; prefer HTTP).

### MCP Resources — reduce exploratory tool calls
Resources expose **content catalogs** (issue summaries, doc hierarchies, DB schemas) that Claude can read directly instead of making many exploratory tool calls to discover state. In Claude Code, reference a resource with an `@` mention: **`@server:protocol://path`** (e.g., `@github:issue://123`, `@postgres:schema://users`). Because the model reads the resource directly, it skips the list→read→list loop, saving turns and context.
- **Tools** = executable actions (`tools/call`).
- **Resources** = readable data/context (`resources/read`).

### Enhancing MCP tool descriptions & choosing community servers
- **Enhance MCP tool descriptions** to explain capabilities and outputs in detail — otherwise the agent may prefer a built-in tool (like `Grep`) over a more capable MCP tool.
- **Prefer a maintained community/official MCP server** (GitHub, Sentry, Notion, Postgres, Jira, etc.) over building your own for standard integrations — reserve custom servers for team-specific workflows.

---

## 2.5 Built-in Tools (Read, Write, Edit, Bash, Grep, Glob)

| Tool | Use it for | Key rules |
|---|---|---|
| **Grep** | Searching file **contents** (regex, ripgrep) | Content search: function names, error messages, import statements; supports `glob`/`type` scoping |
| **Glob** | Finding files by **path/name pattern** | `**/*.ts`, `**/*.test.tsx`; sorted by mtime |
| **Read** | Reading a whole file (also images/PDFs/notebooks) | Returns line-numbered content; paginates large files |
| **Write** | Creating a file or **full overwrite** | Must have Read'd an existing file first; no append/merge |
| **Edit** | **Targeted** change via exact string replacement | Requires prior Read; `old_string` must match **exactly** and be **unique** (or `replace_all:true`) |
| **Bash** | Running shell commands | Timeouts; use for git/build/etc. |

**Decision heuristics the exam tests:**
- Searching *inside* files for a symbol/string → **Grep**. Finding files *by name/path* → **Glob**. (Do not use Bash `grep`/`find` when these dedicated tools apply.)
- Small, precise change to a unique spot → **Edit**.
- **Read+Write fallback:** when Edit can't find a **unique anchor** (`old_string` appears multiple times), Read the file, then Write the full modified content. This is the sanctioned escape hatch for non-unique-anchor edits.
- **Incremental codebase understanding:** start with **Grep** to find entry points, then use **Read** to follow imports and trace flows — rather than reading all files upfront. To trace function usage across wrapper modules, first identify all exported names, then search for each name across the codebase.

---

## Key Exam Takeaways
- **Tool descriptions are the #1 driver of tool selection.** Detailed (3–4+ sentences): what it does, when/when-not, params, returns, boundaries. Minimal descriptions = unreliable selection.
- **Ambiguous/overlapping descriptions cause misrouting** (`analyze_content` vs `analyze_document`). Fix by **splitting into purpose-specific tools** with distinct I/O and/or **renaming + namespacing** (`github_list_prs`).
- **Consolidate near-duplicate action tools** (one tool + `action` enum); **split fuzzy generic tools**. Every tool = one clear, distinct purpose.
- **System-prompt keywords can override tool descriptions** — keep both neutral and aligned.
- **MCP execution errors → `isError: true` inside `result`** (a *successful* JSON-RPC result). Protocol issues (unknown tool, bad args) → JSON-RPC `error`.
- **Return structured errors**: `errorCategory` (transient/validation/business/permission), `isRetryable` boolean (`false` for business rules), human-readable actionable message. **"Operation failed" blocks recovery.**
- **Distinguish access failure from a valid empty result;** recover locally in subagents, propagating only unresolvable errors + partial results.
- **Too many/overlapping tools degrade selection** (18 vs 4–5). Scope tool access per agent; replace generic tools with constrained ones (`fetch_url` → `load_document`).
- **`tool_choice`: `auto` (default w/ tools), `any` (must use one — guarantees a call), `{"type":"tool","name":...}` (force one — use to run `extract_metadata` first), `none`.** `any`/`tool` prefill and suppress pre-text; unsupported with extended thinking.
- **`.mcp.json` = project scope, committed to git;** local & user scopes live in `~/.claude.json`. Add with `claude mcp add --scope local|project|user`.
- **Env expansion in `.mcp.json`: `${VAR}` (fail if unset) and `${VAR:-default}`**, in `command`, `args`, `env`, `url`, `headers`. Keeps secrets out of the repo.
- **Tools discovered at connection time; MCP Resources (`@server:protocol://path`) expose catalogs/schemas to cut exploratory tool calls.** Enhance MCP descriptions so the agent doesn't fall back to Grep. Prefer community MCP servers over custom.
- **Built-ins: Grep = content, Glob = paths, Read/Write = full ops, Edit = unique-anchor targeted change, Read+Write = fallback when Edit has no unique anchor.** Build understanding incrementally (Grep → Read → follow imports).

---

## References
- MCP spec — Tools (isError, content shape, protocol vs execution errors): https://modelcontextprotocol.io/docs/concepts/tools
- Anthropic — Define tools / tool_choice / descriptions / input_examples: https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools
- Anthropic engineering — Writing effective tools for agents (overlap, consolidation, error steering, high-signal responses, namespacing): https://www.anthropic.com/engineering/writing-tools-for-agents
- Claude Code — MCP configuration (scopes, `.mcp.json`, env-var expansion, transports, `claude mcp add`): https://code.claude.com/docs/en/mcp
- Claude Code — Built-in tools reference (Read/Write/Edit/Bash/Grep/Glob): https://code.claude.com/docs/en/tools-reference
- Anthropic — Manage tool context (limiting tool count, tool search at ~20+ tools): https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context

*Currency note: Anthropic docs host is now `platform.claude.com` (formerly `docs.anthropic.com`, which 301-redirects); Claude Code docs at `code.claude.com`. The current MCP result shape adds optional `structuredContent`/`outputSchema` alongside `content`, but the `isError` execution-error pattern is unchanged.*
