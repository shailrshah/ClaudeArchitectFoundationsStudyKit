# Domain 4: Prompt Engineering & Structured Output

*Claude Certified Architect – Foundations — 20% of the exam*

This domain tests how you design prompts and output contracts that produce **consistent, machine-parseable, trustworthy** results from Claude — and how you validate, batch, and cross-check that output at scale. The unifying theme: precision comes from being explicit (criteria, examples, schemas), and reliability comes from layering structural guarantees (schemas, validation) on top of the model, not from hoping the model behaves.

> **Important currency note (verified against platform.claude.com, 2026):** The exam guide frames structured output primarily around `tool_use` + JSON schemas. Anthropic has since shipped **native structured outputs** — the `output_config.format` parameter (constrained decoding) — which guarantees schema-compliant *response* output, separate from `strict: true` on tools. Both are covered below. Know both for the exam, and know that the native feature now exists (it's newer than the guide).

---

## 4.1 Explicit Criteria: Precision Over Vagueness

### Why it matters
A model given a vague instruction ("check that the comments are accurate") applies its own fuzzy, shifting interpretation on every run. This produces inconsistent output and — worse — **high false-positive rates**. In a review/flagging pipeline, false positives are the silent killer: once users see the tool flag things that are fine, they stop trusting *every* flag. A single high-false-positive category can undermine confidence in the accurate categories.

### Correct pattern: specific, categorical criteria
Replace judgment-laden adjectives with a concrete, testable condition.

| Anti-pattern (vague) | Correct pattern (explicit categorical criterion) |
|---|---|
| "Check that comments are accurate." | "Flag a comment **only when the behavior it claims contradicts the actual behavior of the code it describes**." |
| "Be conservative — only flag high-confidence issues." | "Flag an issue **only if it falls into one of these categories:** (1) a null dereference reachable from a public method, (2) an unhandled exception on the documented happy path, (3) a resource opened and never closed." |
| "Report important bugs." | "Report any bug that could cause **incorrect output, a test failure, or a crash**. Do not report pure style or naming preferences." |

**Write specific review criteria that define which issues to report (bugs, security) versus skip (minor style, local patterns)** rather than relying on confidence-based filtering.

### Why "be conservative" / "only high-confidence" fail
These are **meta-instructions about the model's own certainty**, not criteria about the content. They fail two ways:
- The model has no calibrated, stable notion of its own "confidence," so the bar drifts between runs.
- On recent Claude models, the model follows such instructions *more literally* — it silently suppresses genuine findings it judges "not high-confidence enough," which **lowers recall**.

**The fix:** define explicit categorical criteria. If filtering is needed, report everything with a `confidence`/`severity` field and filter/rank in a separate downstream stage.

### Explicit severity criteria with concrete code examples
Anchor each severity level to a concrete example the model can pattern-match against:
```
Severity levels:
- CRITICAL: causes data loss or security exposure.
  Example: query = "SELECT * FROM users WHERE id = " + user_input  (SQL injection)
- HIGH: causes a crash or wrong result on a normal input.
  Example: return items[0]  without checking items is non-empty
- LOW: works correctly but is fragile or unclear.
Do NOT assign a severity above LOW to style, formatting, or naming issues.
```

### High-false-positive categories: disable them temporarily
If one category produces mostly noise, **temporarily disable that category entirely** to restore developer trust, then re-enable it after you've tightened its criteria and improved the prompts for those categories. A flag category that's wrong more often than right is net-negative.

---

## 4.2 Few-Shot Prompting (Multishot)

### Why it matters
Few-shot prompting (a handful of worked examples in the prompt) is the **single most effective technique** for getting consistent, correctly-formatted, actionable output when detailed instructions *alone* produce inconsistent results. (The **exam guide says "2–4" examples** — use that number for exam answers; Anthropic's current prompt-engineering docs suggest **3–5**. Same technique, minor count difference.) What examples buy you:
- **Consistency** — the model matches the demonstrated format.
- **Generalization to novel patterns** — well-chosen examples teach the *principle*, so the model handles inputs you didn't explicitly show, rather than matching only pre-specified cases.
- **Reduced hallucination in extraction** — showing "when the field is absent, output `null`" teaches the model not to fabricate. Effective for informal measurements and varied document structures.
- **Ambiguous-case handling** — the highest-value examples are the tricky ones, and the ones that show *reasoning* for choosing one action over plausible alternatives.

### What to demonstrate (2–4 targeted examples)
1. **Reasoning examples** — show *why* one action was chosen over the alternatives (e.g., tool selection for ambiguous requests, branch-level test coverage gaps).
2. **Format-demonstrating examples** — show the exact desired output shape (location, issue, severity, suggested fix).
3. **Acceptable-vs-genuine-issue examples** — show a pattern that *looks* like a problem but is fine, next to a real problem, to reduce false positives while enabling generalization.
4. **Varied document structures** — inline citations vs bibliographies, methodology sections vs embedded details; documents with varied formats to address empty/null extraction of required fields.

### Example structure (reasoning-bearing few-shot)
```xml
<examples>
<example>
  <input>// Returns the user's age in years
  int getAgeMonths(User u) { return u.ageMonths; }</input>
  <reasoning>The comment claims the return is in YEARS, but the code returns
  ageMonths (months). Claimed behavior contradicts actual behavior — flaggable.</reasoning>
  <output>{"flag": true, "category": "comment_contradicts_code", "severity": "HIGH"}</output>
</example>
<example>
  <input>// Fetch the config
  Config loadConfig() { return readConfigFromDisk(); }</input>
  <reasoning>Terse but does not contradict the code. Incompleteness ≠ contradiction.</reasoning>
  <output>{"flag": false}</output>
</example>
</examples>
```
The **reasoning** block generalizes the decision boundary; the **output** block demonstrates the format. Wrap examples in tags so they're clearly delimited from the live input.

---

## 4.3 Structured Output: Native Structured Outputs, `tool_use`, and Schemas

There are now **three** ways to get schema-compliant output. Know all three and when each applies.

### (A) Native structured outputs — `output_config.format` (GA — newer than the exam guide)
Constrains **Claude's response** to a JSON schema via constrained decoding.
```python
response = client.messages.create(
    model="claude-opus-4-8", max_tokens=16000,
    messages=[{"role": "user", "content": "Extract contact info: ..."}],
    output_config={
        "format": {
            "type": "json_schema",
            "schema": {
                "type": "object",
                "properties": {
                    "name":  {"type": "string"},
                    "email": {"type": "string", "format": "email"},
                    "plan":  {"type": "string", "enum": ["free","pro","enterprise","other"]},
                    "plan_detail": {"type": ["string", "null"]},
                },
                "required": ["name", "email", "plan"],
                "additionalProperties": False
            }
        }
    }
)
```

### (B) Strict tool use — `strict: true` (guarantees tool *input* validity)
Put `strict: true` on the **tool definition** (a sibling of `name`/`description`/`input_schema`) — **not** on `tool_choice`.
```python
tools=[{
    "name": "extract_metadata",
    "description": "Extract document metadata. Call this FIRST before enrichment.",
    "strict": True,
    "input_schema": {
        "type": "object",
        "properties": {
            "title":     {"type": "string"},
            "doc_type":  {"type": "string", "enum": ["invoice","contract","memo","other"]},
            "type_detail": {"type": ["string","null"]},
        },
        "required": ["title", "doc_type"],
        "additionalProperties": False
    }
}]
```

### (C) Classic `tool_use` for structured output (the exam-guide framing)
Defining a tool with a JSON schema and having the model "call" it is the traditional, reliable way to get structured output — the SDK hands you a parsed `input` object, eliminating manual JSON-string parsing. This is **the exam guide's primary framing** — "tool_use with JSON schemas as the most reliable approach for guaranteed schema-compliant structured output, eliminating JSON syntax errors."

### `tool_choice` values — memorize these
| Value | Behavior |
|---|---|
| `{"type": "auto"}` | **Default.** Model decides whether to use a tool (may return text instead). |
| `{"type": "any"}` | Model **must** use *some* tool (its choice which). Use to guarantee structured output when the document type is unknown. |
| `{"type": "tool", "name": "extract_metadata"}` | Model **must** use that **specific named** tool. Use to force `extract_metadata` before enrichment steps. |
| `{"type": "none"}` | Model **cannot** use tools. |

### The critical limitation: syntax ≠ semantics
> **Strict schemas / native structured outputs eliminate JSON *syntax* and *structure* errors — they do NOT eliminate *semantic* errors.**

A schema **guarantees**: valid JSON, correct field types, required fields present, enum values respected.
A schema does **not** guarantee: that line items actually **sum** to the stated total; that the model put the right **value** in the right field; factual correctness.

### Schema design patterns
- **Required vs optional/nullable.** Design fields as **optional (nullable)** when source documents may not contain the info — this **prevents the model from fabricating values to satisfy required fields.** The primary defense against hallucinated extraction.
- **enum + "other" + detail string.** For extensible categories: `enum: [...known values..., "other"]` plus a nullable `..._detail` string. Add `"unclear"` for ambiguous cases. Captures the long tail without inventing new enum values.
- **Include format-normalization rules in the prompt** alongside strict output schemas to handle inconsistent source formatting.

---

## 4.4 Validation, Retry & Feedback Loops

### Why it matters
Schemas catch structural errors *at generation time*. **Semantic** errors — wrong totals, mismatched fields, values that violate business rules — must be caught by your own validation *after* generation (e.g., Pydantic).

### Retry-with-error-feedback
When validation fails, **append the specific validation errors to the prompt and ask the model to correct them** — the error text guides the model toward correction. Implement follow-up requests that include the original document, the failed extraction, and the specific validation errors for model self-correction.
```python
messages = [{"role": "user", "content": prompt}]
for attempt in range(3):
    resp = client.messages.create(model="claude-opus-4-8", max_tokens=4096, messages=messages, tools=tools)
    try:
        invoice = Invoice.model_validate(extract_tool_input(resp)); break
    except ValidationError as e:
        messages.append({"role": "assistant", "content": resp.content})
        messages.append({"role": "user",
            "content": f"Validation failed:\n{e}\nPlease correct and re-emit."})
```

### The limit of retry — know this distinction cold
> Retry-with-feedback is **effective for format/structural errors** the model can fix by re-emitting.
> Retry is **ineffective when the information is simply absent** from the source (vs a format or structural error). If a field isn't in the document, retrying just pushes the model to **hallucinate** a value. The correct design is a **nullable field**, not a retry loop. (Retries can't invent info that exists only in an external document not provided.)

### Self-correction flows
Bake the check into the schema so the model surfaces its own conflicts:
- Extract **both** `stated_total` and `calculated_total` as separate fields to flag discrepancies; add a `conflict_detected` boolean for inconsistent source data.
- Use `detected_pattern` fields to track which code constructs trigger findings — enabling systematic analysis of dismissal patterns when developers dismiss findings.

---

## 4.5 Batch Processing — Message Batches API

### Key facts to memorize
- **50% cost discount** on all usage vs standard prices.
- **Up to 24-hour processing window**, **no latency SLA.** Most finish in under 1 hour, but only the 24h ceiling is guaranteed; requests that don't complete in 24h expire.
- **Limits:** up to **100,000 requests** OR **256 MB** per batch, whichever comes first. Results available **29 days**.
- **`custom_id`** correlates each request with its response. **Results come back in ANY order; match by `custom_id`, never by position.**
- Supports most Messages API features (vision, tools, system prompts, multi-turn, extended thinking, prompt caching). **Not supported:** `stream: true`, `speed` (fast mode).
- **Server-side tools DO run the full agentic loop in a batch** — all server tools (web search, web fetch, code execution, MCP connectors) work, and the batch worker runs the same server-side loop as the synchronous API (in fact *more* iterations per turn, since there's no open connection). If a batch result returns `stop_reason: "pause_turn"`, continue it in a follow-up request.
- **The limit is client-side round-trips:** you can't have your *own* code execute a tool mid-request and feed the result back within one batched request — each batched request is one independent Messages call from your side. *(The exam guide's blanket "no multi-turn tool calling" claim is now only accurate for client-side tools.)*

### When batch is appropriate — vs not
| Appropriate (latency-tolerant / non-blocking) | Inappropriate (blocking / latency-sensitive) |
|---|---|
| Overnight reports, weekly audits, nightly test generation | **Pre-merge** checks (block the developer) |
| Large-scale evals / bulk classification | Interactive chat responses |

**Rule of thumb:** if a human or pipeline is *blocked waiting* on the result → **not** batch. Fire-and-collect-later → batch it for the 50% discount.

> **Sample Q11:** manager proposes switching (1) a blocking pre-merge check *and* (2) an overnight technical-debt report both to batch. **Correct answer: batch the overnight report only; keep real-time for the pre-merge check.** Batch's 24h window / no SLA makes it unsuitable for blocking workflows. ("Often faster" isn't acceptable for a blocking workflow; batch results *can* be correlated via `custom_id`.)

### Calculating submission frequency for an SLA
Always size to the **24h worst-case ceiling**, not the "usually <1h" typical. To guarantee a 30-hour SLA with 24-hour batch processing, submit in windows (e.g., every ~4–6 hours) so any batch's 24h ceiling still lands before the deadline with margin.

### Result types & resubmitting only failures
Each result has a `type`: `succeeded`, `errored`, `canceled`, `expired`. You're **not billed** for non-succeeded results. Collect the `custom_id`s of anything not `succeeded` and **resubmit only those** with appropriate modifications (e.g., chunking documents that exceeded context limits). **Use prompt refinement on a sample set before batch-processing large volumes** to maximize first-pass success and reduce iterative resubmission costs.

---

## 4.6 Multi-Instance & Multi-Pass Review

### Why it matters
A single model instance reviewing its own work is a weak check — it **retains its own reasoning context from generation** and tends to confirm its earlier conclusions rather than genuinely re-examine them.

### Patterns
- **Self-review limitation.** The same instance carries over the reasoning that produced the original answer — low marginal value, even with extended thinking.
- **Independent review instances catch more.** A *fresh* instance (no prior reasoning context) reviewing the first instance's output catches subtle issues the author missed.
- **Multi-pass review to avoid attention dilution.** For large reviews, split into **per-file local analysis passes** (local issues) plus a **separate cross-file integration pass** (cross-file data flow) — one giant pass dilutes attention across too much context and produces contradictory findings.
- **Confidence self-reports for calibrated routing.** Run verification passes where the model self-reports confidence alongside each finding, then **route** on it (high-confidence auto-applies, low-confidence escalates).

> **Sample Q12:** a 14-file PR reviewed in a single pass produces inconsistent depth, missed bugs, and contradictory feedback. **Correct answer: split into focused per-file passes + a separate cross-file integration pass** (addresses attention dilution). Not: forcing developers to split PRs (shifts burden), a larger context window (doesn't fix attention *quality*), or 3-run consensus (would suppress real bugs caught intermittently).

---

## Key Exam Takeaways

- **Specific categorical criteria beat vague adjectives.** "Flag only when claimed behavior contradicts actual code behavior" > "check comments are accurate." Anchor severity to **concrete code examples**.
- **"Be conservative" / "only high-confidence" backfire** — meta-instructions about certainty drift and *suppress recall*. Instead: explicit categorical criteria; report-everything-then-filter downstream.
- **A high-false-positive category erodes trust in the whole tool** — temporarily disable it, tighten criteria, re-enable.
- **Few-shot (2–4 examples) is the top technique** for consistency, format, generalization, and reduced extraction hallucination. Demonstrate **ambiguous cases** and the **reasoning** for choosing one action over alternatives.
- **Three routes to structured output:** native **`output_config.format`** (GA — constrains the *response*), **`strict: true`** on a tool (constrains tool *input*; on the tool, not `tool_choice`), and classic **`tool_use`** + JSON schema (the exam guide's primary framing). Native structured outputs is newer than the guide — know it exists.
- **Schemas eliminate JSON *syntax*/structure errors, NOT *semantic* errors** — line items can still fail to sum; values can land in the wrong field. Validate semantics yourself.
- **`tool_choice`:** `auto` (default, may return text) · `any` (must use some tool — guarantee output when doc type unknown) · `{type:tool,name}` (force that tool — run `extract_metadata` first) · `none`.
- **Schema design:** **nullable/optional** fields prevent fabrication when info may be absent; **`enum` + "other" + detail string** (and `"unclear"`) for extensible categories; include format-normalization rules in the prompt.
- **Retry-with-feedback** (append validation errors) fixes **format/structural** errors; it is **useless when info is genuinely absent** — that induces hallucination, so use a nullable field instead. Self-correction fields: `calculated_total` alongside `stated_total`, `conflict_detected` boolean, `detected_pattern` for dismissal analysis.
- **Message Batches API:** **50% cheaper**, **up to 24h window**, **no latency SLA**, **`custom_id`** correlates request↔response (**results unordered — match by `custom_id`**), **100k requests / 256 MB**, results kept **29 days**, **no `stream`/`speed`**, **no in-request multi-turn tool calling**. Overnight/non-blocking only; **never** pre-merge/blocking. Size to the **24h ceiling**; **resubmit only failed `custom_id`s** (chunk oversized docs); refine on a sample first.
- **Multi-instance > self-review** (self-review retains its own reasoning). **Multi-pass** = per-file local + cross-file integration to avoid attention dilution. Use **confidence self-reports for calibrated routing.**

---

## References
- Prompt engineering overview — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview
- Claude prompting best practices (clarity, examples, consistency, long-context) — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Tool use overview (incl. `tool_choice`, strict tools) — https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
- Structured outputs (`output_config.format`, strict tools, schema limits) — https://platform.claude.com/docs/en/build-with-claude/structured-outputs
- Message Batches API / batch processing (incl. server-tool agentic loop in batches) — https://platform.claude.com/docs/en/build-with-claude/batch-processing
- Handling stop reasons (refusal, max_tokens, model_context_window_exceeded) — https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons

*Key correction vs the exam guide: **native structured outputs (`output_config.format`) is now GA** — the guide's structured-output section is framed almost entirely around `tool_use` + JSON schemas, which is still correct but no longer the only schema-guaranteed path.*
