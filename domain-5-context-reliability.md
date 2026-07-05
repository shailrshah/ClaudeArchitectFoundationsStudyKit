# Domain 5: Context Management & Reliability

*Claude Certified Architect – Foundations | ~15% of exam*

This domain is about keeping an agent **accurate and trustworthy over long, tool-heavy, multi-step, or multi-agent work**. The recurring theme: a context window is *working memory*, not a filing cabinet. More context is not automatically better — Anthropic (adopting the term **"context rot"**, originally from Chroma's research) warns that "as token count grows, accuracy and recall degrade," which "makes curating what's in context just as important as how much space is available." Reliability comes from deliberately curating high-signal tokens, persisting facts outside the window, escalating when appropriate, and propagating errors as structured, recoverable context.

---

## 5.1 Managing conversation context across long interactions

### The mechanics you must know (verified, current)
- **Everything counts toward the window**: the system prompt, every message (including tool results, images, documents), **tool definitions**, and the model's own output including extended-thinking tokens.
- **Context window sizes (current)**: Claude Opus 4.8/4.7/4.6, Sonnet 5, and Sonnet 4.6 have a **1M-token** window — and for these models **1M is the default, no beta header needed**. **Sonnet 4.5 and most other models are 200K.** (This is a *change* from the older `context-1m-2025-08-07` beta.)
- **Prompt caching** changes *what you pay* for repeated prefixes — cached tokens **still occupy the window and still count toward it.** Caching is a cost/latency optimization, **not** a context-management strategy.

### The "lost in the middle" effect
Background research (Liu et al., *Lost in the Middle*, TACL): performance is **highest when relevant information is at the beginning or end of the input**, and **degrades significantly when the model must use information in the middle of long contexts** — a U-shaped curve. Anthropic attributes the root cause to a finite **attention budget** (transformers produce n² pairwise relationships for n tokens).

**Why it matters:** a 40-turn conversation or a 30-document aggregation can silently drop a middle-buried refund amount, date, or policy exception — producing a confident but wrong answer.

### Progressive summarization risks
Naïve rolling summaries condense **numbers, percentages, dates, and customer-stated expectations into vague prose**, losing exactly the transactional facts a downstream turn needs. Tool results are the worst offenders: an order lookup may return **40+ fields when only ~5 are relevant**, and these accumulate disproportionately to their relevance.

### Patterns vs anti-patterns
| Anti-pattern | Correct pattern |
|---|---|
| Roll the whole history into a vague summary | Extract transactional facts into a **persistent "case facts" block** kept *outside* summarized history, included in each prompt |
| Bury the key finding in the middle of a long aggregated input | Place key-findings summaries **at the beginning** with explicit section headers; put the **query at the end** |
| Pass raw 40-field tool payloads forward | **Trim** verbose tool outputs to the ~5 return-relevant fields; return **structured data** not verbose prose |
| Verbose content + reasoning chains to a downstream agent | Modify upstream agents to return **structured data (key facts, citations, relevance scores)** when downstream context budgets are limited |

Official long-context guidance: **put longform data at the top** (queries at the end can improve response quality by **up to ~30%** on complex multi-doc inputs); structure documents with **XML + metadata** (`<document>`, `<source>`); ground responses in extracted **quotes** first.

**Case-facts block (persist outside summarized history):**
```xml
<case_facts>
  <customer id="C-84120" name="Dana Ruiz" verified="email+order_id"/>
  <order id="ORD-55019" date="2026-06-14" total_usd="429.98" currency="USD"/>
  <issue type="refund_request" amount_usd="120.00" reason="damaged_item"/>
  <commitments>Agent promised refund decision by 2026-07-06.</commitments>
</case_facts>
```
Because these are discrete typed facts, later summarization cannot dilute the $120.00, the dates, or the promised deadline. Also **require subagents to include metadata** (dates, source locations, methodological context) in structured outputs to support accurate downstream synthesis.

### Native features that manage context automatically (verify — recently shipped, newer than the guide)
- **Server-side compaction** (beta header **`compact-2026-01-12`**): automatically summarizes earlier conversation on the server near the limit. Anthropic positions it as the **primary** context-management strategy for long-running/agentic work. *(Note: compaction and context editing are separate features with separate beta headers — don't conflate them.)*
- **Context editing** (beta header **`context-management-2025-06-27`**): server-side clearing of old tool results (default `trigger` 100K input tokens, `keep` 3 recent pairs) or thinking blocks, applied before the prompt reaches Claude — **your client keeps the full history.**
- **Memory tool** (GA, `memory_20250818`): client-side file ops in a `/memories` directory that persist **across conversations**; pairs with context editing (Claude is warned near the clearing threshold so it can save context first).

---

## 5.2 Escalation & ambiguity resolution

### Appropriate escalation triggers
Escalate on:
1. **Customer explicitly requests a human** — escalate *immediately*, don't try to resolve first.
2. **Policy exceptions or gaps** — not merely "complex" cases, but situations policy doesn't cover or that require an exception (e.g., competitor price matching when policy only addresses own-site adjustments).
3. **Inability to make meaningful progress** — stuck/looping/can't resolve with available tools.

**Escalate immediately when explicitly demanded** vs **offer to resolve when the issue is straightforward** (acknowledge frustration, offer resolution within capability, escalate only if the customer reiterates their preference).

### Unreliable proxies (common exam trap)
- **Sentiment is NOT a reliable proxy for case complexity** — an angry customer may have a one-click fix; a calm one may hit a genuine policy gap.
- **Self-reported model confidence is NOT reliable** — models are poorly calibrated at introspecting their own certainty.

Use **explicit, enumerated escalation criteria plus few-shot examples** instead of these soft signals.

### Multiple customer matches
When a lookup returns **multiple matches, request additional identifiers** (order ID, email, last 4 digits) rather than **heuristically selecting** "the most likely" one. Guessing risks acting on the wrong account.

> **Sample Q3 (Customer Support):** 55% first-contact resolution (below 80% target); the agent escalates easy cases while attempting complex policy-exception cases. **Correct answer: add explicit escalation criteria + few-shot examples** demonstrating when to escalate vs resolve. Not: self-reported confidence routing (poorly calibrated), a separate trained classifier (over-engineered before prompt optimization is tried), or sentiment analysis (sentiment ≠ complexity).

**Escalation criteria block:**
```xml
<escalation_policy>
  <escalate_immediately>
    - Customer explicitly asks for a human/manager/supervisor.
    - Request requires a policy exception or falls outside documented policy.
    - Two failed resolution attempts, or no progress possible with available tools.
  </escalate_immediately>
  <clarify_first>
    - Multiple customer records match — ask for an additional identifier. NEVER select heuristically.
  </clarify_first>
  <offer_to_resolve>
    - Issue is straightforward, fully covered by policy, AND single verified customer.
  </offer_to_resolve>
  <do_not_use_as_triggers>Customer sentiment/tone. The model's own confidence estimate.</do_not_use_as_triggers>
</escalation_policy>
```

---

## 5.3 Error propagation across multi-agent systems

Anthropic's multi-agent research: **"Agents are stateful and errors compound."** Rather than restart, build systems that **resume from where the agent was**, combining model adaptability with **deterministic safeguards like retry logic and regular checkpoints.** The system must inform the agent when a tool fails so it can adapt.

### Structured error context enables coordinator recovery
A subagent that fails should return **structured error context** — failure type, the query attempted, any partial results, and alternatives — so the coordinator can retry, route around, or degrade gracefully.
```json
{
  "status": "error",
  "failure_type": "timeout",           // vs "empty_result", "auth_error", "rate_limited"
  "attempted_query": "Q2 2026 refund rate by region",
  "partial_results": [ {"region": "NA", "refund_rate_pct": 3.1, "as_of": "2026-06-30"} ],
  "alternatives": ["retry with 60s timeout", "query cached daily snapshot"],
  "retryable": true
}
```

### Critical distinctions
- **Access failure ≠ empty result.** A timeout / 503 / auth error means "retry or route around" (retryable). A *valid empty result* ("no orders match") is a legitimate answer, **not** an error — retrying it wastes budget and can loop.
- **Generic statuses hide context.** "Search unavailable" tells the coordinator nothing actionable — was it a timeout (retry) or a genuinely empty query (accept)? Always emit the *type* and *what was attempted*.

### Two symmetric anti-patterns
1. **Silently suppressing errors** (returning empty results as success) — the coordinator synthesizes a confident answer over missing data.
2. **Terminating the whole workflow on a single subagent failure** — one flaky tool call kills an otherwise-recoverable multi-agent run.

The correct middle path: subagents **implement local recovery for transient failures** and **only propagate errors they cannot resolve** (including what was attempted and partial results); the coordinator decides. Structure synthesis output with **coverage annotations** indicating which findings are well-supported vs which topic areas have gaps due to unavailable sources.

> **Sample Q8 (Multi-Agent Research):** web-search subagent times out. **Correct answer: return structured error context to the coordinator (failure type, attempted query, partial results, potential alternatives).** Not: a generic "search unavailable" after retries (hides context), an empty result marked successful (suppresses the error), or propagating the exception to terminate the whole workflow.

---

## 5.4 Context in large codebase exploration

### Context degradation in extended sessions
In long sessions, models begin **giving inconsistent answers and referencing "typical patterns" instead of the specific classes/files discovered earlier** — a symptom of context rot. Guiding principle: **find the smallest set of high-signal tokens that maximize the likelihood of your desired outcome.**

### Techniques
- **Scratchpad / note files** — have agents maintain files recording key findings, referencing them for subsequent questions to counteract degradation.
- **Subagent delegation for verbose exploration** — spawn subagents to investigate specific questions ("find all test files," "trace refund flow dependencies") while the **main agent preserves high-level coordination**; a subagent may burn tens of thousands of tokens but **returns only a condensed 1,000–2,000-token summary.**
- **Structured state persistence for crash recovery** — each agent **exports state to a known location; the coordinator loads a manifest on resume** and injects it into agent prompts. (Memory-tool guidance: "ASSUME INTERRUPTION… you risk losing any progress not recorded in your memory directory.")
- **Summarize between phases** — summarize key findings from one exploration phase before spawning sub-agents for the next, injecting summaries into initial context.
- **`/compact`** (Claude Code) — reduce context by summarizing history during extended exploration when context fills with verbose discovery output; **`/clear`** between *unrelated* tasks. Recommendation: tune compaction by **maximizing recall first, then precision.**

**Multi-session manifest pattern:**
```
/memories/
  progress.md      # what's done, what's next (updated at end of every session)
  checklist.md     # feature scope / definition of done
```
Initializer session sets these up → each new session reads them to restore state without re-exploring → end-of-session update keeps the next start accurate. **Work one feature at a time; mark complete only after end-to-end verification.**

---

## 5.5 Human review workflows & confidence calibration

- **Aggregate accuracy hides failures.** A model at **97% overall** can be near-random on a specific document type or field. A single top-line number is not evidence a workflow is safe to automate.
- **Stratified random sampling** — sample *within each stratum* (doc type, field, source) to measure error rates and detect novel error patterns, so rare-but-critical categories are actually measured.
- **Field-level confidence must be calibrated against a labeled validation set** — a raw "confidence" score is meaningless until you've shown "0.9 confidence" ≈ ~90% empirical accuracy for *that field*.
- **Validate accuracy by doc type and field before automating** high-confidence extractions. Route extractions with **low model confidence or ambiguous/contradictory source documents** to human review, prioritizing limited reviewer capacity.

> **Exam framing:** when someone says "our extractor is 97% accurate, let's automate," the correct move is **stratify and validate per doc-type/field first** — never automate on an aggregate.

---

## 5.6 Information provenance & uncertainty in multi-source synthesis

- **Source attribution is lost during summarization** unless preserved deliberately. Require subagents to output **structured claim-source mappings** (source URLs, document names, relevant excerpts) that downstream agents **preserve and merge** through synthesis.
- **Conflicting statistics from credible sources**: **annotate conflicts with source attribution** rather than arbitrarily selecting one value. Complete document analysis with conflicting values included and explicitly annotated, letting the coordinator decide how to reconcile before synthesis.
- **Temporal data prevents false contradictions**: require **publication/collection dates** in structured outputs so temporal differences aren't misread as contradictions.
- **Render content types appropriately** in synthesis: **financial data as tables, news as prose, technical findings as structured lists** — rather than converting everything to a uniform format.
- **Structure reports** with explicit sections distinguishing **well-established findings from contested ones**, preserving original source characterizations and methodological context.

**Structured claim-source mapping:**
```json
{
  "claim": "NA refund rate", "value_pct": 3.1, "source": "orders_db", "collected_at": "2026-06-30",
  "conflicts_with": {"value_pct": 4.4, "source": "vendor_report", "published": "2025-Q4"},
  "note": "Discrepancy likely temporal (6-month gap), not contradictory."
}
```

---

## Key exam takeaways
- **More context ≠ better.** "Context rot" — accuracy/recall degrade as tokens grow; curate for the **smallest set of high-signal tokens.**
- **"Lost in the middle"** = U-shaped recall. Put **long data + key-findings summaries at the top with headers, query at the end** (up to ~30% better on multi-doc tasks).
- **Everything counts toward the window**: system prompt + messages + tool results + **tool definitions** + output + thinking. **Prompt caching changes cost, not window occupancy.**
- **Current sizes**: **1M is default (no beta header)** on Opus 4.8/4.7/4.6, Sonnet 5, Sonnet 4.6; **200K** for Sonnet 4.5 and most others.
- **Native context management shipped** (newer than the guide): **server-side compaction** (primary; beta header `compact-2026-01-12`), **context editing** (clears old tool results, `trigger` 100K / `keep` 3; beta header `context-management-2025-06-27` — a *separate* header from compaction), **memory tool** (GA, cross-session).
- **Preserve transactional facts** (numbers/dates/%/commitments) in a **case-facts block outside summarized history**; **trim 40-field tool outputs to the ~5 relevant**; return **structured data, not prose**, when downstream budgets are tight; require subagent metadata.
- **Escalate immediately** on explicit human request, policy exception/gap, or inability to progress; **offer to resolve** only straightforward, in-policy, single-customer cases. **Sentiment and self-reported confidence are unreliable proxies** — use explicit criteria + few-shot examples (Q3).
- **Multiple customer matches → ask for more identifiers**, never heuristically pick one.
- **Errors: propagate structured context** (failure_type, attempted query, partial results, alternatives). **Access failure (retry) ≠ valid empty result (accept).** Both **silent suppression** and **whole-workflow termination on one failure** are anti-patterns; recover locally, propagate only unresolvable errors, **annotate coverage** (Q8).
- **Long codebase sessions degrade** into vague "typical pattern" answers → **scratchpad files, subagent delegation (distilled 1–2K summaries), structured state export + manifest-on-resume, `/compact`, `/clear`.**
- **Human review**: aggregate 97% **masks per-type/field failure**; use **stratified sampling**, **field-level confidence calibrated on labeled data**, **validate by doc-type/field before automating**; route low-confidence/ambiguous to humans.
- **Provenance**: keep **claim→source→date** mappings; **annotate conflicts with attribution** (don't arbitrarily choose); use **dates to distinguish temporal difference from contradiction**; render **financials as tables, news as prose**; separate well-established from contested findings.

---

## References
- Context windows (sizes, 1M default, overflow, extended-thinking accounting): https://platform.claude.com/docs/en/build-with-claude/context-windows
- Long context prompting tips (data-at-top, query-at-end ~30%, XML+source metadata, quote grounding): https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Context editing (tool-result / thinking-block clearing, thresholds, memory integration): https://platform.claude.com/docs/en/build-with-claude/context-editing
- Compaction (server-side summarization): https://platform.claude.com/docs/en/build-with-claude/compaction
- Memory tool (GA; multi-session pattern; interruption/recovery): https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- Effective context engineering for AI agents (context rot, attention budget, note-taking, sub-agents): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Building a multi-agent research system (orchestrator-worker, error compounding & recovery, CitationAgent): https://www.anthropic.com/engineering/multi-agent-research-system
- Claude Code — Manage costs (`/compact`, `/clear`, subagent delegation): https://code.claude.com/docs/en/costs
- Liu, N. F., et al. *Lost in the Middle: How Language Models Use Long Contexts* (TACL 2024): https://arxiv.org/abs/2307.03172

*Currency flags: **1M context is now the default with no beta header** on Opus 4.8/4.7/4.6, Sonnet 5, Sonnet 4.6 (Sonnet 4.5 remains 200K); Anthropic has shipped a real **context-management stack** — server-side compaction (now the primary strategy), context editing (`context-management-2025-06-27`), and a GA memory tool (`memory_20250818`) — which instantiate this domain's abstract case-facts / scratchpad / manifest-on-resume concepts.*
