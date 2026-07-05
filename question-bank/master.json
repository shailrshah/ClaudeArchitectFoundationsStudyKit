{
  "meta": {
    "exam": "Claude Certified Architect - Foundations",
    "passScore": 720,
    "total": 263,
    "byDomain": {
      "1": 69,
      "2": 39,
      "3": 60,
      "4": 55,
      "5": 40
    },
    "byDifficulty": {
      "easy": 43,
      "medium": 132,
      "hard": 88
    },
    "answerDistribution": {
      "0": 62,
      "1": 61,
      "2": 65,
      "3": 75
    },
    "byScenario": {
      "Customer Support Resolution Agent": 44,
      "Multi-Agent Research System": 51,
      "Developer Productivity with Claude": 49,
      "Structured Data Extraction": 48,
      "Claude Code for Continuous Integration": 38,
      "Code Generation with Claude Code": 33
    },
    "clusters": 6,
    "provenance": "GenAI-generated (Kiro) from the study files + exam-strategy archetypes; validated for schema, answer balance, and topic/scenario coverage — NOT human-SME reviewed.",
    "disclaimer": "Unofficial and calibration-only. Not affiliated with or endorsed by Anthropic. Verify against Anthropic's official CCA-F material before relying on any answer."
  },
  "questions": [
    {
      "id": "D1-001",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "easy",
      "concept": "pretooluse-gate-verify-before-refund",
      "cluster": "gate-over-prompt",
      "stem": "A customer support agent processes refunds via `process_refund`. During testing, you discover the agent occasionally calls `process_refund` without first calling `get_customer` to verify the caller's identity — relying instead on the customer's stated name. What is the most reliable way to prevent this?",
      "options": [
        "Implement a routing classifier that determines whether identity has been verified before forwarding to the refund handler",
        "Enhance the system prompt to state: 'You MUST always call get_customer before process_refund'",
        "Add a PreToolUse hook that denies `process_refund` unless `get_customer` has returned a verified customer ID in the current session",
        "Add few-shot examples showing the correct verify-then-refund sequence"
      ],
      "answer": 2,
      "explanation": "Hard requirements with financial consequences must use programmatic enforcement (hooks/gates), not probabilistic prompt-based guidance. A PreToolUse hook returning 'deny' is deterministic — it structurally prevents the call regardless of prompt injection or model error.",
      "distractorRationale": [
        "Over-engineering: a routing classifier adds ML infrastructure before simpler deterministic solutions have been tried",
        "Probabilistic-control-for-a-hard-requirement: prompt instructions have a non-zero failure rate and are unacceptable for financial operations (Domain 1 §6, Q1)",
        "correct",
        "Probabilistic-control-for-a-hard-requirement: few-shot examples add tokens but remain probabilistic — the model can still skip them"
      ],
      "ref": "Domain 1 §6, §7; exam-strategy principle 1; confusable-pairs: programmatic gate vs prompt instruction"
    },
    {
      "id": "D1-002",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "stop-reason-not-parsed-text",
      "cluster": "",
      "stem": "Your customer support agent's agentic loop terminates correctly on most requests but occasionally stops mid-conversation when handling complex multi-step refunds. Investigation reveals the loop checks `if 'task complete' in response.content[0].text: break`. What is the root cause?",
      "options": [
        "The model's max_tokens setting is too low, causing truncation that looks like completion",
        "The agent needs a higher iteration cap to handle complex multi-step tasks",
        "The system prompt should include explicit instructions about when to signal completion",
        "The loop parses natural-language text as its termination signal instead of branching on `stop_reason == 'end_turn'`"
      ],
      "answer": 3,
      "explanation": "stop_reason is the single machine-readable control signal for the agentic loop. Parsing assistant text to decide whether to stop is the #1 anti-pattern — text is not a reliable control signal. The fix is to branch on stop_reason == 'end_turn' as the only termination condition.",
      "distractorRationale": [
        "Blame-the-wrong-component: max_tokens truncation would produce stop_reason='max_tokens', not text containing 'task complete' — the root cause is the text-parsing logic itself",
        "Over-engineering: an iteration cap is a safety guardrail, not a primary termination mechanism — using it as primary logic is itself an anti-pattern",
        "Probabilistic-control-for-a-hard-requirement: adding prompt instructions about signaling completion doubles down on text-parsing rather than fixing the architectural flaw",
        "correct"
      ],
      "ref": "Domain 1 §1; confusable-pairs: stop_reason branch vs parsing assistant text"
    },
    {
      "id": "D1-003",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "posttooluse-updatedtooloutput-placement",
      "cluster": "",
      "stem": "The support agent uses a PostToolUse hook on `lookup_order` to normalize timestamps from Unix epoch to ISO 8601. However, the agent still sees raw Unix timestamps. The hook code sets `updatedToolOutput` at the top level of the return object. What is the fix?",
      "options": [
        "Add `additionalContext` with the normalized timestamps alongside the raw output",
        "Switch from PostToolUse to PreToolUse to transform the data before it reaches the model",
        "Register the hook with a matcher pattern targeting `lookup_order` specifically",
        "Move `updatedToolOutput` inside `hookSpecificOutput` in the return object"
      ],
      "answer": 3,
      "explanation": "In PostToolUse hooks, `updatedToolOutput` must be placed inside `hookSpecificOutput` — placing it at the top level of the return object is silently ignored. This is a common bug explicitly called out in Domain 1 §7.",
      "distractorRationale": [
        "Over-engineering: additionalContext appends info but doesn't replace the raw output — the agent would see both raw and normalized, which is confusing rather than a fix",
        "Blame-the-wrong-component: PreToolUse fires before the tool runs and cannot transform the tool's output — it can only modify input or block the call",
        "Non-existent-feature: matcher patterns are for filtering which tools trigger the hook — if the hook is already firing (which it is, since it's registered on lookup_order), matchers aren't the issue",
        "correct"
      ],
      "ref": "Domain 1 §7; PostToolUse updatedToolOutput placement"
    },
    {
      "id": "D1-004",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "hard",
      "concept": "decompose-multi-concern-before-escalation",
      "cluster": "",
      "stem": "A customer contacts support with three issues: a missing package, a billing discrepancy, and a product return. The agent resolves the missing package but then calls `escalate_to_human` citing 'complex multi-issue request.' Logs show the billing and return issues are both straightforward and within policy. What architectural change best improves first-contact resolution?",
      "options": [
        "Train a separate classifier to determine which combinations of issues require human intervention",
        "Add sentiment analysis to detect customer frustration and only escalate when negative sentiment exceeds a threshold",
        "Increase the agent's max_turns limit so it has more iterations to address all three issues sequentially",
        "Decompose multi-concern requests into distinct items, investigate each using shared context, and synthesize a unified resolution before considering escalation"
      ],
      "answer": 3,
      "explanation": "The correct pattern from Domain 1 §6 is to decompose multi-concern requests into distinct items, investigate each in parallel using shared context, then synthesize a unified resolution. The agent escalated prematurely because it treated the multi-issue request as inherently complex rather than decomposing it.",
      "distractorRationale": [
        "Over-engineering: training a separate classifier adds ML infrastructure before fixing the agent's decomposition logic — a simpler architectural fix addresses the root cause",
        "Confidence/sentiment-as-proxy: sentiment is not a reliable proxy for complexity; anger ≠ needs human help. Use explicit escalation criteria instead",
        "Over-engineering: more iterations don't address the architectural flaw — the agent decided to escalate, it didn't run out of turns",
        "correct"
      ],
      "ref": "Domain 1 §6; exam-strategy principle 3; confusable-pairs: escalate vs offer resolution first"
    },
    {
      "id": "D1-005",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "easy",
      "concept": "structured-handoff-for-escalation",
      "cluster": "",
      "stem": "When escalating a complex case to a human agent who does NOT have access to the conversation transcript, which approach ensures the human can act effectively?",
      "options": [
        "Tell the human agent to ask the customer to re-explain their issue",
        "Forward the full conversation history as a text file attachment",
        "Compile a structured summary containing customer ID, root cause, attempted resolutions, and recommended next action",
        "Include only the customer's original message and the agent's final response"
      ],
      "answer": 2,
      "explanation": "Domain 1 §6 specifies structured handoff protocols for escalation: when the human lacks transcript access, compile a structured summary with customer ID, root cause, refund amount, recommended action — not an ad-hoc toss-over.",
      "distractorRationale": [
        "Silent-suppression: forcing the customer to re-explain destroys context and degrades CX — the agent already gathered the information",
        "Blame-the-wrong-component: the premise states the human doesn't have transcript access — forwarding full history doesn't help if they can't access it, and even if they could, unstructured transcripts are hard to parse quickly",
        "correct",
        "Silent-suppression: only the first and last message drops all intermediate investigation, tool results, and context — the human can't make an informed decision"
      ],
      "ref": "Domain 1 §6; structured handoff protocols"
    },
    {
      "id": "D1-006",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "hard",
      "concept": "pause-turn-resume-no-inject",
      "cluster": "",
      "stem": "Your support agent's agentic loop receives `stop_reason: 'pause_turn'` after a server-side web search tool hits its iteration cap. The current code injects a user message containing 'Continue searching.' and re-sends. Agents report incomplete search results. What is wrong?",
      "options": [
        "The code should increase max_tokens to give the server-side tool more room to complete",
        "The agent should catch pause_turn and terminate the loop, treating it as a graceful completion signal",
        "The 'Continue searching' message should be replaced with a more specific instruction like 'Resume from where you left off'",
        "The code should re-send the assistant turn as-is without injecting any user message — the API resumes automatically when it detects the trailing server_tool_use block"
      ],
      "answer": 3,
      "explanation": "pause_turn means a server-side tool loop paused at its iteration cap. The correct handling is to re-send the assistant turn — the API detects the trailing server_tool_use block and resumes automatically. Injecting a 'Continue' user message corrupts the flow (Domain 1 §1).",
      "distractorRationale": [
        "Blame-the-wrong-component: max_tokens controls output generation length, not server-side tool iteration caps — they're independent limits",
        "Silent-suppression: treating pause_turn as completion terminates a search that's mid-progress, guaranteeing incomplete results",
        "Heuristic-guess-on-ambiguity: the wording of the injected message isn't the problem — ANY injected user message corrupts the pause_turn resumption flow",
        "correct"
      ],
      "ref": "Domain 1 §1; stop_reason pause_turn handling"
    },
    {
      "id": "D1-007",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "pretooluse-deny-financial-gate",
      "cluster": "gate-over-prompt",
      "stem": "You want to enforce that refunds over $500 always require human approval. Which mechanism guarantees this regardless of prompt injection or model behavior?",
      "options": [
        "A system prompt instruction stating 'Never process refunds over $500 without explicit human approval'",
        "A PostToolUse hook that reverses any refund over $500 after it has been processed",
        "A `canUseTool` callback that checks the refund amount before allowing process_refund",
        "A PreToolUse hook on `process_refund` that checks the amount field and returns `permissionDecision: 'deny'` with a reason when amount > 500"
      ],
      "answer": 3,
      "explanation": "A PreToolUse hook returning deny is deterministic — it blocks the tool call before execution regardless of what the model was told or tricked into doing. The deny decision has highest precedence (deny > defer > ask > allow).",
      "distractorRationale": [
        "Probabilistic-control-for-a-hard-requirement: system prompt instructions have a non-zero failure rate and can be circumvented by prompt injection — unacceptable for financial controls",
        "Over-engineering: reversing after execution is reactive rather than preventive — the money has already moved, and reversal may fail or have side effects; prevention is always preferred over correction",
        "Blame-the-wrong-component: canUseTool only fires when the permission flow resolves to a prompt — calls auto-approved by allowedTools/rules skip it entirely, so it doesn't gate every call",
        "correct"
      ],
      "ref": "Domain 1 §7; confusable-pairs: PreToolUse hook vs canUseTool; exam-strategy principle 1"
    },
    {
      "id": "D1-008",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "easy",
      "concept": "iteration-cap-not-primary-termination",
      "cluster": "",
      "stem": "The support agent's loop implementation uses `for i in range(10): ...` as its primary termination mechanism, breaking out after exactly 10 iterations regardless of stop_reason. What is wrong with this approach?",
      "options": [
        "The iteration cap should be configurable via an environment variable rather than hardcoded",
        "An arbitrary iteration cap should be a safety guardrail only — the primary termination signal must be `stop_reason == 'end_turn'`",
        "The loop should also check for 'max_tokens' as a valid completion signal alongside the iteration cap",
        "The cap of 10 is too low; increasing it to 50 would allow the agent to complete most tasks"
      ],
      "answer": 1,
      "explanation": "Using an arbitrary iteration cap as the primary termination logic is an explicit anti-pattern in Domain 1 §1. A cap is a safety net against runaways; stop_reason == 'end_turn' is the real termination signal.",
      "distractorRationale": [
        "Over-engineering: making the bad pattern configurable doesn't fix the architectural flaw — the primary signal should still be stop_reason",
        "correct",
        "Blame-the-wrong-component: max_tokens means output was truncated, not that the agent finished — treating it as completion is itself an anti-pattern",
        "Heuristic-guess-on-ambiguity: the problem isn't the number — any fixed count as primary termination is wrong because it either cuts off legitimate work or loops uselessly past completion"
      ],
      "ref": "Domain 1 §1; anti-pattern: iteration cap as primary termination"
    },
    {
      "id": "D1-009",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "coordinator-decomposition-too-narrow",
      "cluster": "",
      "stem": "A research system uses a coordinator that delegates to search, analysis, and synthesis subagents. The final report on 'creative industries and AI' covers digital art, graphic design, and photography in depth but completely omits music, writing, and film. Each subagent completed successfully within its assigned scope. What is the root cause?",
      "options": [
        "The synthesis subagent filtered out non-visual content during report compilation",
        "The analysis subagent's model had insufficient context window to process all creative domains",
        "The search subagent failed to find results about music, writing, and film",
        "The coordinator's task decomposition was too narrow — it defined 'creative industries' as only visual arts, missing other creative domains"
      ],
      "answer": 3,
      "explanation": "When each subagent completes successfully but the aggregate has gaps, the fault is the coordinator's overly narrow decomposition (Domain 1 §2, Sample Q7). Blaming downstream subagents that correctly completed their assigned scope is the classic trap.",
      "distractorRationale": [
        "Blame-the-wrong-component: the synthesis subagent synthesized what it received — if music/writing/film were never searched, there's nothing to synthesize or filter",
        "Over-engineering/blame-the-wrong-component: context window size is irrelevant when the subagent was never given those domains to analyze in the first place",
        "Blame-the-wrong-component: the search subagent searched what it was told to search — it completed its assigned scope correctly; the gap is in what scope was assigned",
        "correct"
      ],
      "ref": "Domain 1 §2, Sample Q7; exam-strategy principle 6"
    },
    {
      "id": "D1-010",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "subagent-context-isolation",
      "cluster": "subagent-context-isolation",
      "stem": "The research coordinator spawns a search subagent with the prompt: 'Find recent papers on quantum computing.' The subagent returns no results, though relevant papers exist. The coordinator's conversation contains a detailed discussion of which databases to search and specific author names. What went wrong?",
      "options": [
        "The subagent's model is too small to understand complex research queries",
        "The coordinator should resume the subagent's session so it can access the prior search discussion",
        "The search subagent needs access to the coordinator's tool results to know which databases were discussed",
        "Subagents have isolated context — they don't inherit the coordinator's conversation history. The search instructions and database/author specifics were never passed in the Agent tool's prompt string."
      ],
      "answer": 3,
      "explanation": "Subagents start with a blank context — they receive ONLY their own system prompt and the Agent tool's prompt string. The coordinator's conversation history, tool results, and system prompt are NOT inherited. All needed context must be passed explicitly in the invocation prompt (Domain 1 §2, §3).",
      "distractorRationale": [
        "Blame-the-wrong-component: model size isn't the issue — the subagent literally doesn't have the information about which databases or authors to search",
        "Blame-the-wrong-component: resuming a session restores that session's own history — it doesn't give access to a different agent's conversation",
        "Non-existent-feature: subagents cannot access the coordinator's tool results — the only parent-to-child channel is the Agent tool's prompt string",
        "correct"
      ],
      "ref": "Domain 1 §2, §3; confusable-pairs: subagent context isolation"
    },
    {
      "id": "D1-011",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "parallel-subagent-concurrent-invocation",
      "cluster": "",
      "stem": "You're designing a research system where a coordinator delegates to four subagents: search, analysis, synthesis, and report-generation. The search and analysis tasks are independent of each other. How should the coordinator invoke them for optimal performance?",
      "options": [
        "Use a separate orchestrator model to schedule the subagents based on estimated completion times",
        "Emit multiple Agent tool_use blocks in a single response so search and analysis run concurrently — independent subtasks finish in the time of the slowest rather than the sum",
        "Chain them sequentially: search first, then analysis, to ensure consistent ordering",
        "Create a fixed pipeline with programmatic gates between each subagent invocation"
      ],
      "answer": 1,
      "explanation": "Multiple Agent tool_use blocks in a single response run concurrently (Domain 1 §3). Independent subtasks that don't depend on each other's output should be parallelized — they finish in the time of the slowest rather than the sum.",
      "distractorRationale": [
        "Over-engineering: adding a scheduling orchestrator model is massive infrastructure overhead for a problem solved by simply emitting multiple tool_use blocks",
        "correct",
        "Over-engineering: sequential chaining adds unnecessary latency when the tasks are independent — it's only needed when one task's output feeds another",
        "Over-engineering: fixed pipelines with gates are for predictable ordered sequences where step N depends on step N-1 — not for independent parallel work"
      ],
      "ref": "Domain 1 §3; parallel subagents; exam-strategy principle 3"
    },
    {
      "id": "D1-012",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "easy",
      "concept": "allowedtools-must-include-agent",
      "cluster": "allowedtools-includes-agent",
      "stem": "A research coordinator invokes a search subagent, but Claude answers the search query directly instead of delegating. The AgentDefinition for the search subagent has a clear description and prompt. What is the most likely cause?",
      "options": [
        "The search subagent needs a higher-tier model to be selected by the coordinator",
        "The search subagent's description is too vague for Claude to match the query",
        "The coordinator's system prompt doesn't explicitly mention delegation",
        "The `allowedTools` list does not include 'Task' or 'Agent', so subagent invocation is denied/not available"
      ],
      "answer": 3,
      "explanation": "allowedTools MUST include 'Task' and/or 'Agent' for subagent invocation to work. Without it, delegation is silently denied and Claude answers directly — this is a frequently tested gotcha (Domain 1 §3).",
      "distractorRationale": [
        "Non-existent-feature: model tier has no bearing on whether Claude selects a subagent — selection is based on description matching and tool availability",
        "Blame-the-wrong-component: the question states the description is clear — and even a vague description wouldn't cause direct answering if Agent isn't in allowedTools at all",
        "Probabilistic-control-for-a-hard-requirement: explicit mention in the system prompt helps but isn't required — the structural blocker is allowedTools, not prompt instructions",
        "correct"
      ],
      "ref": "Domain 1 §3; allowedTools must include Task/Agent"
    },
    {
      "id": "D1-013",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "model-context-window-exceeded-vs-max-tokens",
      "cluster": "",
      "stem": "After a long research session, the coordinator's context window fills up and the API returns `stop_reason: 'model_context_window_exceeded'`. The system currently treats this the same as `max_tokens` by raising a generic TruncatedError. What should change?",
      "options": [
        "Implement automatic retries with exponential backoff for both stop_reason values",
        "Switch to a model with a larger context window to avoid hitting either limit",
        "Both indicate the same underlying issue — increase max_tokens to resolve either case",
        "Handle them separately: `model_context_window_exceeded` means the whole window is full — compact/trim history or start fresh; `max_tokens` means the output cap was too low — raise it or stream"
      ],
      "answer": 3,
      "explanation": "These are distinct failure modes requiring different remediation. max_tokens = your output cap was too low (raise it). model_context_window_exceeded = the entire context window filled up (compact/trim/start fresh). Conflating them leads to wrong remediation (Domain 1 §1).",
      "distractorRationale": [
        "Heuristic-guess-on-ambiguity: retrying won't help either case — one needs a higher cap, the other needs less context. Retrying the same request produces the same result.",
        "Over-engineering: switching models is a massive infrastructure change when the real fix is proper context management (compaction, trimming). The exam rewards targeted fixes over brute-force solutions.",
        "Blame-the-wrong-component: they are NOT the same — max_tokens is your output setting; model_context_window_exceeded is the total window. Raising max_tokens doesn't help when the window is full.",
        "correct"
      ],
      "ref": "Domain 1 §1; confusable-pairs: max_tokens vs model_context_window_exceeded"
    },
    {
      "id": "D1-014",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "agentdefinition-requires-description",
      "cluster": "",
      "stem": "You define a research subagent with this AgentDefinition: `{ prompt: 'You are a research specialist...', tools: ['Read', 'Grep', 'Glob'] }`. The coordinator fails to auto-delegate to it. What required field is missing?",
      "options": [
        "`description` — a natural-language explanation of when to use this agent, which Claude uses for automatic delegation matching",
        "`initialPrompt` — the subagent needs a first user turn to begin execution",
        "`model` — without specifying a model, the subagent cannot be instantiated",
        "`maxTurns` — the subagent needs a turn limit to be considered valid"
      ],
      "answer": 0,
      "explanation": "AgentDefinition requires exactly two fields: `description` and `prompt`. The description tells Claude WHEN to use the agent (for auto-delegation matching). Without it, Claude can't match tasks to the subagent. model, maxTurns, and initialPrompt are all optional (Domain 1 §3).",
      "distractorRationale": [
        "correct",
        "Blame-the-wrong-component: initialPrompt is the first user turn when run as a MAIN agent — it's ignored when used as a subagent and is certainly not required",
        "Non-existent-feature: model is optional — it defaults to the main model or 'inherit'. Omitting it doesn't prevent instantiation.",
        "Non-existent-feature: maxTurns is optional — there's no requirement for a turn limit in a valid AgentDefinition"
      ],
      "ref": "Domain 1 §3; AgentDefinition required fields: description + prompt"
    },
    {
      "id": "D1-015",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "fork-branches-history-not-filesystem",
      "cluster": "",
      "stem": "The research system uses `fork_session` to explore two alternative analysis approaches from a shared baseline. Fork A edits `analysis.md` with approach 1; Fork B edits the same file with approach 2. A developer expects the forks to have independent file states. What is the misconception?",
      "options": [
        "fork_session cannot be used with subagents — it only works for the main coordinator session",
        "fork_session requires passing the original session's tool results to the forked session explicitly",
        "fork_session creates a copy of all project files — the developer needs to check file permissions",
        "fork_session branches conversation history only, NOT the filesystem — both forks edit the same real file, so Fork B overwrites Fork A's changes"
      ],
      "answer": 3,
      "explanation": "fork_session creates a new session that branches conversation history but NOT the filesystem. File edits in any fork are real and visible to all sessions in the same directory. To branch file changes, use file checkpointing — not fork (Domain 1 §4).",
      "distractorRationale": [
        "Non-existent-feature: fork_session works with any session including those involving subagents — there's no such restriction",
        "Blame-the-wrong-component: the forked session starts with a copy of the original's history — tool results from that history are already included in the fork's context",
        "Blame-the-wrong-component: fork does NOT copy files — that's exactly the misconception being tested. It only branches conversation history.",
        "correct"
      ],
      "ref": "Domain 1 §4; confusable-pairs: fork branches history vs branches files"
    },
    {
      "id": "D1-016",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "coordinator-handles-partial-subagent-results",
      "cluster": "",
      "stem": "A search subagent encounters a rate-limit error from an external API mid-research. It terminates early, returning partial results with a note that it didn't finish. The coordinator's current logic discards the partial results and re-invokes the subagent from scratch. What is a better approach?",
      "options": [
        "Implement automatic retries with exponential backoff inside the subagent's loop",
        "Accept the partial results, pass them explicitly to a new subagent invocation along with context about what remains to be searched, avoiding redundant work",
        "Switch to a higher-tier model that has better rate-limit handling",
        "Give the subagent access to more API keys to rotate between them when rate-limited"
      ],
      "answer": 1,
      "explanation": "The coordinator's responsibility includes error handling for subagent failures (Domain 1 §2). Partial results should be preserved and passed to a retry invocation with explicit context about what remains — subagents start blank, so the new one needs the partial state passed in its prompt.",
      "distractorRationale": [
        "Over-engineering: retries inside the subagent don't help once it has terminated — the subagent already ended and its partial results need to be handled by the coordinator",
        "correct",
        "Non-existent-feature: model tier has nothing to do with external API rate limits — that's an infrastructure concern outside the model's control",
        "Over-engineering: API key rotation is an infrastructure solution that doesn't address the architectural question of how the coordinator handles partial subagent results"
      ],
      "ref": "Domain 1 §2; coordinator error handling responsibilities"
    },
    {
      "id": "D1-017",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "easy",
      "concept": "allowedtools-agent-for-delegation",
      "cluster": "allowedtools-includes-agent",
      "stem": "A developer productivity agent uses Read, Write, Bash, Grep, and Glob tools. The developer wants it to also delegate code review to a specialized subagent. The agent is configured with `allowedTools: ['Read', 'Write', 'Bash', 'Grep', 'Glob']`. What must change?",
      "options": [
        "Add the code-review subagent's tools (Read, Grep) to the main agent's allowedTools",
        "Add 'Agent' (or 'Task') to the allowedTools array so the agent can invoke subagents",
        "Configure the subagent with `permissionMode: 'auto'` to bypass the main agent's restrictions",
        "Move the subagent definition from programmatic to filesystem-based (.claude/agents/) to auto-register"
      ],
      "answer": 1,
      "explanation": "Without 'Agent' or 'Task' in allowedTools, the agent cannot invoke subagents — delegation is silently denied. This is the most-tested subagent gotcha (Domain 1 §3). The subagent's own tools are defined separately in its AgentDefinition.",
      "distractorRationale": [
        "Blame-the-wrong-component: the subagent's tools are defined in its own AgentDefinition.tools — adding them to the parent's allowedTools doesn't enable delegation",
        "correct",
        "Non-existent-feature: permissionMode on the subagent doesn't override the parent's inability to call the Agent tool — the parent needs Agent in its own allowedTools first",
        "Blame-the-wrong-component: filesystem vs programmatic definition affects where the agent is defined, not whether the parent can invoke it — allowedTools is still required"
      ],
      "ref": "Domain 1 §3; allowedTools must include Task/Agent"
    },
    {
      "id": "D1-018",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "session-resume-requires-matching-cwd",
      "cluster": "",
      "stem": "A developer productivity agent runs a long codebase analysis. Mid-session, it hits `stop_reason: 'max_tokens'`. The developer resumes the session the next day from a different working directory. The agent starts a fresh session with no history. What happened?",
      "options": [
        "Session resume only works within the same process — restarting the CLI always creates a new session",
        "Session transcripts expire after 24 hours and are automatically cleaned up",
        "Session resume requires a matching `cwd` (working directory) — mismatched cwd causes the session to start fresh instead of loading the transcript",
        "The max_tokens error corrupted the session transcript, making it unresumable"
      ],
      "answer": 2,
      "explanation": "Session transcripts live at ~/.claude/projects/<encoded-cwd>/<session-id>.jsonl. The cwd must match on resume — a mismatched working directory is the #1 cause of 'resume returned a fresh session' (Domain 1 §5).",
      "distractorRationale": [
        "Non-existent-feature: session resume works across process restarts — that's its entire purpose (persist to disk, resume later). The constraint is cwd matching, not process identity.",
        "Non-existent-feature: session transcripts don't expire based on time — they persist on disk indefinitely until manually cleaned",
        "correct",
        "Blame-the-wrong-component: max_tokens is a normal stop_reason that doesn't corrupt anything — the transcript is written successfully up to that point"
      ],
      "ref": "Domain 1 §5; session persistence and cwd requirement"
    },
    {
      "id": "D1-019",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "fork-preserves-original-session",
      "cluster": "",
      "stem": "A developer wants to compare two refactoring approaches from a shared codebase analysis. They use `fork_session` to explore JWT-based auth in one branch and OAuth2 in another. After both explorations, they want to resume the original pre-fork session to implement whichever approach won. Which statement is correct?",
      "options": [
        "The original session is untouched by forking — resuming its session_id continues from the pre-fork state, independent of what the forks did",
        "The original session is invalidated once forked — the developer must start a new session",
        "The developer must explicitly 'close' both forks before the original session can be resumed",
        "The original session now contains both fork's histories merged together"
      ],
      "answer": 0,
      "explanation": "fork_session creates a new session with its own ID; the original session's ID and history are unchanged (Domain 1 §4). You end up with independent sessions you can resume separately. The original continues from where it was, unaffected by fork activity.",
      "distractorRationale": [
        "correct",
        "Non-existent-feature: forking does not invalidate the original — preserving the ability to return is the entire point of forking over resuming",
        "Non-existent-feature: there's no 'close fork' operation required — sessions are independent and can be resumed at any time regardless of other sessions' states",
        "Non-existent-feature: forks diverge independently — there's no merge-back mechanism that combines histories"
      ],
      "ref": "Domain 1 §4; fork_session semantics"
    },
    {
      "id": "D1-020",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "dynamic-adaptive-decomposition",
      "cluster": "",
      "stem": "A developer productivity system needs to analyze a legacy codebase and add comprehensive tests. The subtasks cannot be predicted in advance — they depend on what the analysis discovers (structure, dependencies, high-impact areas). Which decomposition strategy is appropriate?",
      "options": [
        "Parallel sectioning that divides the codebase alphabetically among workers",
        "A single LLM call with a detailed prompt listing all possible test scenarios to generate",
        "Dynamic adaptive decomposition (orchestrator-workers) — an orchestrator breaks down the task at runtime based on what it discovers, delegating to workers as the structure becomes clear",
        "A fixed sequential pipeline with hardcoded steps: scan → categorize → test-generate → validate"
      ],
      "answer": 2,
      "explanation": "When subtasks can't be predicted in advance and depend on runtime findings, use dynamic adaptive decomposition / orchestrator-workers (Domain 1 §8). The orchestrator determines subtasks based on what it discovers — e.g., first map structure, identify high-impact areas, then create a prioritized plan that adapts.",
      "distractorRationale": [
        "Heuristic-guess-on-ambiguity: alphabetical division ignores code structure entirely — related files split across workers produce fragmented, unusable tests",
        "Over-engineering: a single LLM call can't handle the iterative discovery nature of this task — it would need to read files, analyze dependencies, and adapt its plan",
        "correct",
        "Over-engineering: a fixed pipeline assumes predictable steps — legacy codebase analysis is inherently unpredictable (you don't know what you'll find until you look)"
      ],
      "ref": "Domain 1 §8; confusable-pairs: fixed pipeline vs dynamic decomposition"
    },
    {
      "id": "D1-021",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "easy",
      "concept": "parallel-tool-results-one-message",
      "cluster": "",
      "stem": "A developer productivity agent's agentic loop receives a response with `stop_reason: 'tool_use'`. The response.content contains two tool_use blocks: one for Read and one for Grep. How should the loop handle this?",
      "options": [
        "Execute both tools and return all tool_results in a single user message, each with its matching tool_use_id",
        "Execute only the first tool_use block and re-send to let Claude decide if it still needs the second",
        "Execute the Read tool first, return its result, then execute Grep and return its result in a separate message",
        "Queue both tool calls and return a status message asking Claude which one to execute first"
      ],
      "answer": 0,
      "explanation": "All parallel tool results must be returned in ONE user message, each tool_result carrying its matching tool_use_id (Domain 1 §1). This is the correct handling of parallel tool calls — execute all, return all together.",
      "distractorRationale": [
        "correct",
        "Silent-suppression: ignoring one of Claude's requested tool calls means it won't get information it needs, leading to incorrect or incomplete responses",
        "Blame-the-wrong-component: splitting results across multiple messages corrupts the conversation structure — the API expects all tool_results for a given assistant turn in a single user turn",
        "Non-existent-feature: there's no 'ask which to execute' protocol — when Claude emits tool_use blocks, it expects all of them to be executed and returned"
      ],
      "ref": "Domain 1 §1; parallel tool results in one user message"
    },
    {
      "id": "D1-022",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "tools-omitted-inherits-vs-specified-restricts",
      "cluster": "",
      "stem": "A developer defines a code-review subagent with `tools: ['Read', 'Grep', 'Glob']` and omits the `tools` field from a general-purpose helper subagent. What is the difference in tool access?",
      "options": [
        "The code-review subagent can ONLY use Read/Grep/Glob (restricted set); the helper subagent inherits ALL of the parent's tools because `tools` was omitted",
        "Both subagents inherit all parent tools — the `tools` field is just documentation",
        "The code-review subagent's tools are additive — it gets Read/Grep/Glob plus all parent tools",
        "The helper subagent gets no tools because nothing was specified — it can only produce text"
      ],
      "answer": 0,
      "explanation": "When `tools` is specified in AgentDefinition, the subagent is restricted to exactly that set. When `tools` is omitted, the subagent inherits ALL parent tools (Domain 1 §3). This is how you enforce least privilege for read-only analysis agents.",
      "distractorRationale": [
        "correct",
        "Non-existent-feature: the tools field is functional, not documentation — it actively restricts the subagent's capabilities",
        "Non-existent-feature: tools is not additive — specifying it replaces rather than extends the inherited set",
        "Blame-the-wrong-component: omitting tools means inherit all, not 'get none' — this is the opposite of the correct behavior"
      ],
      "ref": "Domain 1 §3; confusable-pairs: tools omitted vs specified in AgentDefinition"
    },
    {
      "id": "D1-023",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "resume-inform-stale-vs-start-fresh",
      "cluster": "",
      "stem": "A developer resumes a productivity session from yesterday. Since then, three files the agent previously read have been significantly refactored. The resumed session's context contains stale tool results from those reads. What is the recommended approach?",
      "options": [
        "Inform the resumed session of the specific file changes so it can perform targeted re-analysis rather than full re-exploration",
        "Delete the session transcript and re-run the entire analysis from scratch",
        "Use fork_session to create a branch that re-reads the changed files without affecting the original",
        "Always start a fresh session — resumed sessions with any stale data are unreliable"
      ],
      "answer": 0,
      "explanation": "When prior context is mostly valid but specific files have changed, the recommended approach is to resume and inform the agent of the changes for targeted re-analysis (Domain 1 §5). Starting fresh with an injected summary is for when tool results are broadly stale — not when only a few files changed.",
      "distractorRationale": [
        "correct",
        "Over-engineering: deleting the transcript is destructive and unnecessary — the session has valuable non-stale context about prior decisions and analysis",
        "Blame-the-wrong-component: fork branches conversation history for exploring alternatives — it's not a mechanism for updating stale file reads in the main line of work",
        "Over-engineering: blanket 'always start fresh' discards valuable context (decisions made, analysis done) that's still valid — the files are only part of the session's value"
      ],
      "ref": "Domain 1 §5; confusable-pairs: resume vs start-fresh-with-summary"
    },
    {
      "id": "D1-024",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "fixed-pipeline-vs-dynamic-decomposition",
      "cluster": "",
      "stem": "A multi-aspect code review system needs to check style compliance, security vulnerabilities, and test coverage on every PR. The checks are independent and each produces a pass/fail with details. A junior developer proposes using a single orchestrator-workers agent that dynamically decides which checks to run. A senior developer proposes a fixed sequential pipeline. Who is right, and why?",
      "options": [
        "The senior developer — the checks are predictable and independent, so a fixed pipeline (or parallel sectioning) is simpler, cheaper, and more controllable than dynamic decomposition",
        "The junior developer — orchestrator-workers provides more flexibility to add new check types without code changes",
        "The junior developer — dynamic decomposition allows the system to skip checks that aren't relevant to the specific PR",
        "Neither — they should use a single LLM call with a comprehensive prompt covering all three checks simultaneously"
      ],
      "answer": 0,
      "explanation": "When steps are predictable (known checks, always the same three), a fixed pipeline or parallel sectioning is the correct choice — simpler, cheaper, more controllable (Domain 1 §8). Dynamic decomposition is for when subtasks can't be predicted in advance. Over-engineering with orchestrator-workers when a simple pattern suffices is an anti-pattern.",
      "distractorRationale": [
        "correct",
        "Over-engineering: flexibility to add checks without code changes sounds appealing but introduces unnecessary complexity, cost, and failure surface for a stable, known set of checks",
        "Heuristic-guess-on-ambiguity: the premise states these checks run on 'every PR' — they're always relevant. Dynamic skipping solves a problem that doesn't exist here.",
        "Over-engineering: a single LLM call attempting all three checks risks attention dilution on large PRs — and doesn't parallelize the independent work"
      ],
      "ref": "Domain 1 §8; confusable-pairs: fixed pipeline vs dynamic decomposition; exam-strategy principle 3"
    },
    {
      "id": "D1-025",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "refusal-stop-reason-handling",
      "cluster": "",
      "stem": "A customer support agent receives `stop_reason: 'refusal'` after a user asks it to process a refund for a stolen credit card. The current code retries the request three times before failing. What is wrong with this approach?",
      "options": [
        "The system prompt should be updated to override the safety refusal for legitimate fraud cases.",
        "Retrying a refusal is pointless — the model declined for safety reasons and will decline again. Surface the refusal reason from `stop_details` and route to a human agent.",
        "The retry count should be increased to 5 to give the model more chances to comply.",
        "Switch to a different model that doesn't have safety restrictions for financial operations."
      ],
      "answer": 1,
      "explanation": "stop_reason='refusal' means the model declined for safety reasons. Retrying won't help — the model will refuse again. The correct action is to surface the refusal (stop_details carries the category) and handle it appropriately, never blindly retry.",
      "distractorRationale": [
        "Non-existent-feature: system prompts cannot override model safety training — this is a fundamental misunderstanding of how safety layers work",
        "correct",
        "Heuristic-guess-on-ambiguity: more retries don't change a safety decision — the model's refusal is deterministic for the same input",
        "Non-existent-feature: all Claude models share the same safety layer; there's no 'unrestricted' variant for financial ops"
      ],
      "ref": "Domain 1 §1; stop_reason refusal handling; exam-strategy principle 1"
    },
    {
      "id": "D1-026",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "hard",
      "concept": "is-error-true-failed-tool-result",
      "cluster": "",
      "stem": "The support agent calls `lookup_order` but the order database is temporarily down. The loop code catches the exception and skips appending any tool_result, moving to the next iteration. The agent then hallucinates an order status. What is the correct handling?",
      "options": [
        "Inject a user message saying 'The database is down, please try a different approach.'",
        "Return a `tool_result` with `is_error: true` and a message describing the failure — never drop a tool_result, as the model needs to know the call failed.",
        "Retry the database call indefinitely until it succeeds before returning any result.",
        "Catch the error and terminate the loop immediately to prevent hallucination."
      ],
      "answer": 1,
      "explanation": "A failed tool MUST still return a tool_result with is_error: true — don't drop it. Without it, the model has no feedback that the call failed and will hallucinate a result. The error message lets the model adapt (retry, use alternatives, inform the user).",
      "distractorRationale": [
        "Blame-the-wrong-component: injecting a user message instead of a tool_result breaks the conversation structure — the API expects a tool_result matching the tool_use_id",
        "correct",
        "Over-engineering: indefinite retries block the user and could loop forever on a prolonged outage — return the error and let the agent decide",
        "Silent-suppression: terminating the loop prevents the agent from adapting — it might be able to inform the user or try an alternative approach"
      ],
      "ref": "Domain 1 §1; tool_result with is_error:true; Domain 2 §2.2"
    },
    {
      "id": "D1-027",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "subagent-intermediate-calls-invisible",
      "cluster": "",
      "stem": "A research coordinator delegates to a search subagent that internally calls 8 different data sources. The coordinator wants to log which sources were consulted for audit purposes. It inspects the Agent tool's return value but only sees the subagent's final summary. How should it get the intermediate tool calls?",
      "options": [
        "Use a PostToolUse hook on the search subagent to log each tool call as it happens — intermediate calls are only visible through hooks, not through the coordinator.",
        "Set `background: false` on the subagent to make intermediate results stream to the coordinator.",
        "Pass a callback function in the Agent tool's prompt that the subagent invokes after each source query.",
        "Access the subagent's session transcript after it completes — intermediate tool calls are persisted there independently."
      ],
      "answer": 3,
      "explanation": "Only the subagent's final message returns to the coordinator via the Agent tool result — intermediate tool calls are invisible to the parent. However, subagent transcripts persist independently on disk. For audit, read the subagent's session transcript after completion.",
      "distractorRationale": [
        "Blame-the-wrong-component: hooks registered on the coordinator fire for the coordinator's own tools, not inside a subagent's isolated execution context",
        "Non-existent-feature: background:false means the coordinator waits for the result, it doesn't stream intermediate subagent calls to the parent",
        "Non-existent-feature: you cannot pass callback functions through an Agent tool's text prompt — subagents receive only a string",
        "correct"
      ],
      "ref": "Domain 1 §2, §5; subagent intermediate calls invisible to coordinator; subagent transcripts persist independently"
    },
    {
      "id": "D1-028",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "easy",
      "concept": "subagent-no-peer-to-peer",
      "cluster": "",
      "stem": "In a multi-agent research system, the analysis subagent needs additional data that the search subagent already found. A developer proposes having the analysis subagent directly call the search subagent. Why won't this work?",
      "options": [
        "The search subagent's session has already ended, so it cannot receive new requests from peers.",
        "The analysis subagent's model is too small to invoke other subagents.",
        "Peer-to-peer communication only works if both subagents share the same tools list.",
        "Subagents cannot communicate peer-to-peer — all inter-subagent communication must be mediated by the coordinator, which relays results between them."
      ],
      "answer": 3,
      "explanation": "Subagents cannot talk to each other directly. Communication is always mediated by the coordinator (hub-and-spoke topology). If the analysis subagent needs search results, the coordinator must pass them in the analysis subagent's prompt.",
      "distractorRationale": [
        "Blame-the-wrong-component: even if the search subagent were still running, the constraint is architectural — subagents route through the coordinator, period",
        "Blame-the-wrong-component: model size has nothing to do with peer communication — the architectural constraint is hub-and-spoke topology regardless of model",
        "Non-existent-feature: sharing a tools list doesn't enable inter-subagent communication — the constraint is structural, not tool-based",
        "correct"
      ],
      "ref": "Domain 1 §2; coordinator mediates all inter-subagent communication"
    },
    {
      "id": "D1-029",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "delegate-to-cheaper-model",
      "cluster": "",
      "stem": "A research system's coordinator runs on Claude Opus for complex reasoning. It delegates simple fact-extraction tasks to subagents. The team notices high API costs. What is the most effective cost optimization that preserves quality?",
      "options": [
        "Set `model: 'haiku'` on the fact-extraction subagents — delegate leaf work to a cheaper model while keeping the coordinator on Opus for orchestration.",
        "Switch the entire system (coordinator + subagents) to Haiku to minimize costs.",
        "Batch all subagent calls into the Message Batches API for the 50% discount.",
        "Reduce the coordinator's max_tokens to generate shorter responses."
      ],
      "answer": 0,
      "explanation": "AgentDefinition.model lets you downgrade per-subagent. Simple leaf tasks (fact extraction) don't need Opus — use Haiku/Sonnet for those while keeping the coordinator on Opus for complex decomposition and reasoning. This also avoids invalidating the main loop's prompt cache.",
      "distractorRationale": [
        "correct",
        "Over-engineering: switching the coordinator to Haiku degrades orchestration quality — the coordinator needs strong reasoning for decomposition and error handling",
        "Non-existent-feature: the Batch API is for non-interactive bulk processing with no latency SLA — it's not suitable for interactive subagent calls within a live research session",
        "Blame-the-wrong-component: reducing max_tokens risks truncating the coordinator's reasoning — it doesn't address that leaf tasks are over-provisioned with an expensive model"
      ],
      "ref": "Domain 1 §2, §3; AgentDefinition model field; delegate to cheaper model"
    },
    {
      "id": "D1-030",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "programmatic-vs-filesystem-precedence",
      "cluster": "",
      "stem": "A developer productivity tool defines a `code-reviewer` agent both programmatically (in the `agents` option of `query()`) and as a markdown file at `.claude/agents/code-reviewer.md`. The programmatic version restricts tools to `['Read', 'Grep']` while the filesystem version allows `['Read', 'Grep', 'Write', 'Bash']`. Which definition wins?",
      "options": [
        "Both definitions merge — the agent gets the union of both tool sets: Read, Grep, Write, Bash.",
        "The filesystem version wins because `.claude/agents/` is the canonical location for agent definitions.",
        "The programmatic definition takes precedence — the agent is restricted to Read and Grep only.",
        "An error is thrown because duplicate agent names are not allowed."
      ],
      "answer": 2,
      "explanation": "Programmatic definitions (via the agents option on query()) take precedence over filesystem agents of the same name. The code-reviewer gets only Read and Grep, enforcing the tighter restriction.",
      "distractorRationale": [
        "Non-existent-feature: there is no merge behavior — precedence is strict, not additive",
        "Blame-the-wrong-component: filesystem definitions are a convenience for teams; programmatic definitions are authoritative when both exist",
        "correct",
        "Non-existent-feature: duplicate names are resolved by precedence, not by error — this is explicitly designed to allow programmatic overrides"
      ],
      "ref": "Domain 1 §3; programmatic definitions take precedence over filesystem agents"
    },
    {
      "id": "D1-031",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "description-enables-auto-delegation",
      "cluster": "",
      "stem": "A developer defines two subagents: `test-writer` with description 'Writes unit tests for JavaScript modules' and `doc-writer` with description 'Agent for documentation tasks'. When asked to 'generate API documentation for the auth module', Claude delegates to `test-writer` instead of `doc-writer`. What is the most likely fix?",
      "options": [
        "Remove the `test-writer` agent so there's no ambiguity.",
        "Rewrite `doc-writer`'s description to be specific about WHEN to use it: 'Use for generating API documentation, README files, and inline code comments for any module.'",
        "Add `tool_choice: {type:'tool', name:'doc-writer'}` to force the correct delegation.",
        "Rename the agents to have more distinct names — `test-writer-v2` and `doc-writer-v2`."
      ],
      "answer": 1,
      "explanation": "Claude uses the description field to auto-delegate. 'Agent for documentation tasks' is vague — it doesn't clearly signal when to pick this agent. A specific description stating when to use it (API docs, READMEs, comments) lets Claude match correctly. This is the root-cause fix (exam-strategy principle 2).",
      "distractorRationale": [
        "Over-engineering: removing a useful agent to fix a description problem is disproportionate — fix the description instead",
        "correct",
        "Non-existent-feature: tool_choice applies to tool calls, not Agent/Task subagent routing — and it would bypass the auto-delegation intelligence entirely",
        "Blame-the-wrong-component: agent names are identifiers, not matching criteria — Claude matches on description content, not the name string"
      ],
      "ref": "Domain 1 §3; description field for auto-delegation; exam-strategy principle 2"
    },
    {
      "id": "D1-032",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "hard",
      "concept": "pretooluse-updatedinput-placement",
      "cluster": "",
      "stem": "A PreToolUse hook normalizes customer phone numbers to E.164 format before `get_customer` runs. The hook returns `{ permissionDecision: 'allow', updatedInput: { phone: '+15551234567' } }` at the top level of the return object. The tool still receives the un-normalized phone number. What is the bug?",
      "options": [
        "The hook should use PostToolUse instead of PreToolUse to modify inputs.",
        "The `permissionDecision` should be 'ask' instead of 'allow' when modifying inputs.",
        "`updatedInput` must be placed inside `hookSpecificOutput`, not at the top level — top-level placement is silently ignored.",
        "PreToolUse hooks cannot modify tool inputs — they can only allow or deny."
      ],
      "answer": 2,
      "explanation": "In PreToolUse hooks, updatedInput must sit inside hookSpecificOutput together with permissionDecision:'allow'. Placing it at the top level of the return object is silently ignored — a common bug explicitly called out in Domain 1 §7.",
      "distractorRationale": [
        "Blame-the-wrong-component: PostToolUse fires AFTER the tool runs — it cannot modify inputs that have already been consumed",
        "Non-existent-feature: permissionDecision 'ask' forces a user prompt — it doesn't relate to input modification. 'allow' is correct when modifying.",
        "correct",
        "Non-existent-feature: PreToolUse CAN modify inputs via updatedInput inside hookSpecificOutput — this is an explicitly documented capability"
      ],
      "ref": "Domain 1 §7; updatedInput must be inside hookSpecificOutput"
    },
    {
      "id": "D1-033",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "permission-decision-precedence",
      "cluster": "",
      "stem": "A support agent has two PreToolUse hooks registered on `process_refund`. Hook A checks fraud signals and returns `permissionDecision: 'allow'`. Hook B checks the refund amount and returns `permissionDecision: 'deny'` because it exceeds $500. What happens?",
      "options": [
        "The hooks execute in order and the last one's decision wins — Hook B denies.",
        "The call is denied. Precedence is deny > defer > ask > allow — any single deny blocks the call regardless of other hooks.",
        "The first registered hook (A) wins — since it allows, the call proceeds.",
        "Both hooks must agree — since they conflict, the call is escalated to the user."
      ],
      "answer": 1,
      "explanation": "When multiple hooks/rules apply, precedence is deny > defer > ask > allow. Any single deny blocks the call regardless of what other hooks return. This makes deny a hard veto — exactly what you want for financial controls.",
      "distractorRationale": [
        "Non-existent-feature: last-writer-wins is not the model — deny beats allow regardless of execution order",
        "correct",
        "Non-existent-feature: registration order doesn't determine precedence — the decision hierarchy is fixed: deny always wins",
        "Non-existent-feature: there's no 'both must agree' consensus mechanism — the fixed precedence hierarchy resolves conflicts deterministically"
      ],
      "ref": "Domain 1 §7; permissionDecision precedence: deny > defer > ask > allow"
    },
    {
      "id": "D1-034",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "easy",
      "concept": "preserve-full-response-content",
      "cluster": "",
      "stem": "A research agent's loop extracts only the text blocks from `response.content` before appending to messages history, discarding any `tool_use` blocks. On the next iteration, the API returns an error about mismatched tool_use_ids. Why?",
      "options": [
        "The tool_use blocks need to be converted to text format before appending.",
        "The API requires all tool_use blocks from the assistant turn to be preserved in history — tool_result messages must reference IDs that exist in the preceding assistant content.",
        "The API only needs tool_use blocks when stop_reason is 'tool_use' — they can be dropped otherwise.",
        "The loop should append tool_use blocks to a separate tracking array instead of messages."
      ],
      "answer": 1,
      "explanation": "You must append the FULL response.content (including tool_use blocks) to the messages array. When you later send tool_results, each must reference a tool_use_id that exists in the preceding assistant message. Stripping tool_use blocks breaks this chain.",
      "distractorRationale": [
        "Non-existent-feature: tool_use blocks are structured objects, not text — converting them destroys the ID linkage the API needs",
        "correct",
        "Blame-the-wrong-component: tool_use blocks must always be preserved regardless of stop_reason — the conversation history must be internally consistent",
        "Blame-the-wrong-component: tool_use blocks must be in the messages array as part of the assistant turn — a separate array isn't part of the API contract"
      ],
      "ref": "Domain 1 §1; preserve full response.content; tool_use_id matching"
    },
    {
      "id": "D1-035",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "continue-most-recent-session",
      "cluster": "",
      "stem": "A developer runs a codebase analysis with Claude Code, closes the terminal, and later opens a new terminal in the SAME directory. They want to pick up where they left off but don't remember the session ID. What is the correct approach?",
      "options": [
        "Use `claude --continue` which resumes the most recent session for that working directory — no session ID needed.",
        "Search the `.claude/` directory for the most recent .jsonl file and pass its name to --resume.",
        "Start a new session and manually re-read the files that were previously analyzed.",
        "Use `claude --resume latest` as a special keyword to auto-select the most recent session."
      ],
      "answer": 0,
      "explanation": "The `continue` mechanism (--continue flag or continue:true in SDK) resumes the most recent session without needing an ID. It finds the latest transcript for the current cwd automatically. This is the designed UX for 'pick up where I left off.'",
      "distractorRationale": [
        "correct",
        "Over-engineering: manually searching for .jsonl files is fragile and unnecessary — --continue does this automatically with proper ordering",
        "Over-engineering: starting fresh discards all prior analysis, decisions, and context — unnecessary when the session is persisted on disk",
        "Non-existent-feature: 'latest' is not a special keyword for --resume; the correct flag is --continue which handles this case natively"
      ],
      "ref": "Domain 1 §5; continue mechanism for most recent session"
    },
    {
      "id": "D1-036",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "routing-pattern-classification",
      "cluster": "",
      "stem": "A research system receives queries ranging from simple fact lookups to complex multi-source analyses. Simple queries should use Haiku for speed and cost; complex queries need Opus for reasoning depth. A developer proposes letting the Opus coordinator handle everything and spawn Haiku subagents for simple tasks. What is a more efficient architecture?",
      "options": [
        "Always use Opus for everything — the quality improvement justifies the cost.",
        "Implement sentiment analysis to determine query complexity and route accordingly.",
        "Use Haiku for all queries and add retry logic to escalate failures to Opus.",
        "Use a lightweight routing classifier that categorizes input complexity BEFORE reaching the coordinator — route simple queries directly to Haiku, complex ones to the Opus orchestrator."
      ],
      "answer": 3,
      "explanation": "The routing pattern classifies input and dispatches to specialized handlers. A lightweight classifier (or even a small model) can reliably distinguish simple fact lookups from complex analyses, avoiding Opus costs for trivial queries. This is more efficient than always invoking Opus just to have it delegate.",
      "distractorRationale": [
        "Over-provisioning: using Opus for simple fact lookups wastes money and adds latency for no quality gain on trivial tasks",
        "Confidence/sentiment-as-proxy: sentiment measures emotion, not query complexity — a calm question can be deeply complex; an angry one can be simple",
        "Heuristic-guess-on-ambiguity: retry-on-failure is reactive and wastes the initial Haiku attempt on complex queries that will always fail — better to classify up front",
        "correct"
      ],
      "ref": "Domain 1 §8; routing pattern; exam-strategy principle 3"
    },
    {
      "id": "D1-037",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "parallelization-sectioning-vs-voting",
      "cluster": "",
      "stem": "A developer productivity tool needs to review a 5000-line PR for security vulnerabilities. Two team members propose approaches: (A) split the PR into 5 sections of 1000 lines and review each in parallel, then aggregate; (B) run the same full review 3 times and take a majority vote on each finding. Which parallelization sub-pattern does each represent?",
      "options": [
        "A is sectioning (divide work, aggregate results); B is voting (same task repeated, consensus filters noise). Both are valid — choose sectioning when work is divisible, voting when you need higher confidence on a single piece.",
        "A is prompt chaining; B is routing.",
        "A is orchestrator-workers; B is evaluator-optimizer.",
        "Both are sectioning — voting requires human voters, not LLM calls."
      ],
      "answer": 0,
      "explanation": "Parallelization has two sub-patterns: sectioning (divide work across workers, aggregate) and voting (repeat the same task, take consensus). Sectioning suits divisible work; voting suits tasks where multiple perspectives increase confidence. Both are explicit patterns in Domain 1 §8.",
      "distractorRationale": [
        "correct",
        "Blame-the-wrong-component: prompt chaining is sequential steps; routing is classification+dispatch — neither describes parallel execution of the same or divided work",
        "Blame-the-wrong-component: orchestrator-workers is dynamic decomposition, not static division; evaluator-optimizer is generate+critique loops, not majority voting",
        "Non-existent-feature: voting absolutely works with LLM calls — running the same prompt multiple times and taking consensus is an established LLM pattern"
      ],
      "ref": "Domain 1 §8; parallelization: sectioning vs voting"
    },
    {
      "id": "D1-038",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "evaluator-optimizer-pattern",
      "cluster": "",
      "stem": "A research system generates executive summaries that must be concise yet comprehensive. Initial drafts are often too verbose or miss key findings. A developer proposes having one LLM generate the summary and a second LLM evaluate it against criteria (word count, coverage of key themes, clarity score), feeding critique back for revision. What pattern is this, and when is it appropriate?",
      "options": [
        "This is prompt chaining — the evaluation is simply the next step in a fixed pipeline.",
        "This is orchestrator-workers — the evaluator is just another worker subagent.",
        "This is unnecessary — a single well-prompted LLM call with explicit criteria in the system prompt would produce the same quality without the extra call.",
        "This is the evaluator-optimizer pattern — appropriate when you have clear evaluation criteria and iterative refinement demonstrably improves output quality."
      ],
      "answer": 3,
      "explanation": "The evaluator-optimizer pattern uses one LLM to generate and another to evaluate+critique in a loop. It's appropriate when evaluation criteria are clear and iterative refinement adds measurable value. This is distinct from orchestrator-workers (dynamic decomposition) and prompt chaining (no feedback loop).",
      "distractorRationale": [
        "Blame-the-wrong-component: prompt chaining is sequential without feedback loops — the key distinction of evaluator-optimizer is the iterative critique cycle",
        "Blame-the-wrong-component: orchestrator-workers is about task decomposition and delegation — the evaluator isn't doing a 'subtask', it's providing feedback for iterative improvement on the same output",
        "Heuristic-guess-on-ambiguity: while a single call might work for simple cases, the scenario states initial drafts are 'often too verbose or miss key findings' — iterative refinement demonstrably helps here",
        "correct"
      ],
      "ref": "Domain 1 §8; evaluator-optimizer pattern"
    },
    {
      "id": "D1-039",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "easy",
      "concept": "workflows-vs-agents-distinction",
      "cluster": "",
      "stem": "A support team is deciding between two architectures: (A) a hardcoded flow — classify ticket → route to handler → execute resolution → send response; (B) an LLM that dynamically decides which tools to call and in what order based on the conversation. Which is a 'workflow' and which is an 'agent' in Anthropic's terminology?",
      "options": [
        "The distinction doesn't matter — they produce identical outcomes.",
        "Both are agents — any system using LLMs with tools is an agent.",
        "A is an agent because it uses an LLM for classification; B is a workflow because it follows a conversational flow.",
        "A is a workflow (LLM + tools orchestrated through predefined code paths); B is an agent (LLM dynamically directs its own process and tool use). Workflows trade flexibility for predictability."
      ],
      "answer": 3,
      "explanation": "Anthropic explicitly distinguishes workflows (LLMs + tools through predefined code paths — predictable) from agents (LLMs dynamically directing their own process — flexible). Workflows trade flexibility for control; agents handle open-ended tasks. The distinction drives architecture choices.",
      "distractorRationale": [
        "Heuristic-guess-on-ambiguity: the distinction absolutely matters — it determines decomposition strategy, cost, controllability, and failure modes",
        "Non-existent-feature: the workflow/agent distinction is meaningful and explicitly tested — not all LLM+tool systems are 'agents'",
        "Blame-the-wrong-component: using an LLM for one classification step within a hardcoded flow still makes it a workflow — the code paths are predefined. Dynamic self-direction makes something an agent.",
        "correct"
      ],
      "ref": "Domain 1 §8; workflows vs agents distinction"
    },
    {
      "id": "D1-040",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "hook-matchers-filtering",
      "cluster": "",
      "stem": "A developer registers a PostToolUse hook to log all MCP tool calls for audit. They want it to fire only on tools from MCP servers, not on built-in tools like Read/Write/Bash. How should the hook be registered?",
      "options": [
        "Register separate hooks for each known MCP tool name.",
        "Register the hook with a matcher pattern like `^mcp__` — matchers filter which tool names trigger the callback, and MCP tools are namespaced with the `mcp__` prefix.",
        "Set `hookSpecificOutput.toolFilter: 'mcp-only'` in the hook configuration.",
        "Check `block.name.startsWith('mcp__')` inside the hook body and return early for non-MCP tools."
      ],
      "answer": 1,
      "explanation": "Hooks support matcher patterns (strings or regex like ^mcp__) that filter which tool calls trigger the callback. MCP tools are namespaced as mcp__<server>__<tool>, so a ^mcp__ regex matcher cleanly selects only MCP calls without any runtime filtering inside the hook body.",
      "distractorRationale": [
        "Over-engineering: registering per-tool hooks is brittle — any new MCP tool requires a new hook registration; a regex matcher handles all current and future MCP tools",
        "correct",
        "Non-existent-feature: there is no toolFilter field in hookSpecificOutput — matchers are specified at hook registration time, not in the return object",
        "Over-engineering: checking inside the hook body works but is less efficient and less declarative than using the built-in matcher mechanism designed for exactly this purpose"
      ],
      "ref": "Domain 1 §7; hook matchers (regex patterns for tool filtering)"
    },
    {
      "id": "D1-041",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "hard",
      "concept": "posttooluse-additionalcontext-vs-updatedtooloutput",
      "cluster": "",
      "stem": "A PostToolUse hook on `lookup_order` needs to add the customer's loyalty tier (retrieved from a side system) to the tool result so the agent can factor it into refund decisions. The original order data must remain unchanged. Should the hook use `updatedToolOutput` or `additionalContext`?",
      "options": [
        "Use `updatedToolOutput` — it replaces the entire tool output with a new version that includes both the order data and loyalty tier.",
        "Use both — `updatedToolOutput` for the order data and `additionalContext` for the loyalty tier.",
        "Use `additionalContext` — it appends supplementary information alongside the original output without replacing it, so the order data remains intact and the loyalty tier is added.",
        "Neither — PostToolUse hooks cannot add information; use a PreToolUse hook on the next tool call instead."
      ],
      "answer": 2,
      "explanation": "additionalContext appends information to the tool result without replacing the original output. updatedToolOutput REPLACES the output entirely. Since the requirement is to ADD loyalty tier while keeping original order data intact, additionalContext is correct.",
      "distractorRationale": [
        "Blame-the-wrong-component: updatedToolOutput replaces the original — to keep order data intact, you'd have to reconstruct the entire original output plus the new field, which is fragile and unnecessary when additionalContext exists",
        "Over-engineering: using both is redundant and confusing — additionalContext alone achieves the goal cleanly",
        "correct",
        "Non-existent-feature: PostToolUse absolutely can add information — additionalContext is specifically designed for this purpose"
      ],
      "ref": "Domain 1 §7; PostToolUse additionalContext vs updatedToolOutput"
    },
    {
      "id": "D1-042",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "disallowedtools-mcp-patterns",
      "cluster": "",
      "stem": "A research subagent has access to multiple MCP servers but should be prevented from using any tool from the `dangerous-api` MCP server while retaining access to all other servers. What is the cleanest way to express this restriction?",
      "options": [
        "Add a PreToolUse hook that denies any call matching `dangerous-api`.",
        "Remove the `dangerous-api` server from the subagent's `mcpServers` list.",
        "List every allowed tool explicitly in the `tools` field, excluding the dangerous-api tools.",
        "Use `disallowedTools: ['mcp__dangerous-api__*']` — it supports wildcard patterns to block all tools from a specific MCP server."
      ],
      "answer": 3,
      "explanation": "disallowedTools supports mcp__server and mcp__* patterns to remove tools without needing to enumerate all allowed ones. This is cleaner than listing every allowed tool (fragile to additions) or using hooks (runtime overhead for a static restriction).",
      "distractorRationale": [
        "Over-engineering: a PreToolUse hook adds runtime overhead for every tool call just to enforce a static restriction that could be declared at definition time",
        "Blame-the-wrong-component: removing from mcpServers works but is a heavier change — if the server is defined at a higher level (project config), the subagent can't remove it without duplicating config. disallowedTools is the designed mechanism for per-agent restrictions.",
        "Over-engineering: explicitly listing all allowed tools is brittle — any new tool added to other servers requires updating the list. disallowedTools is subtractive and handles additions automatically.",
        "correct"
      ],
      "ref": "Domain 1 §3; disallowedTools with mcp__server / mcp__* patterns"
    },
    {
      "id": "D1-043",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "easy",
      "concept": "session-files-local-to-machine",
      "cluster": "",
      "stem": "A developer completes a detailed codebase analysis session on their laptop, then wants to resume the exact same session from a cloud development environment. They have the session ID. What prevents this from working?",
      "options": [
        "Session transcript files are local to the machine that created them — they are not synced across hosts. To resume cross-host, the transcript file must be moved manually.",
        "Cross-machine resume requires upgrading to a team/enterprise plan.",
        "The cloud environment uses a different Claude model version, making the session incompatible.",
        "Session IDs expire after the terminal session ends and cannot be reused."
      ],
      "answer": 0,
      "explanation": "Session transcripts are stored locally at ~/.claude/projects/<encoded-cwd>/<session-id>.jsonl. They are machine-local files — not synced to any cloud service. To resume across hosts, you must move the transcript file (or capture results as application state).",
      "distractorRationale": [
        "correct",
        "Non-existent-feature: there's no plan-gating on cross-machine resume — it's a file locality constraint, not a feature restriction",
        "Blame-the-wrong-component: model version differences don't prevent session loading — the transcript contains the conversation, not model-specific state",
        "Non-existent-feature: session IDs don't expire — transcripts persist on disk indefinitely until manually deleted"
      ],
      "ref": "Domain 1 §5; session files local to machine"
    },
    {
      "id": "D1-044",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "subagent-transcripts-survive-compaction",
      "cluster": "",
      "stem": "A long-running research coordinator's main conversation undergoes server-side compaction to free context space. A subagent was invoked earlier in the session (before compaction) and its results were summarized into the coordinator's context. Can the subagent's full execution history still be accessed?",
      "options": [
        "Only if the subagent was run with `background: true` — foreground subagents are compacted with the main session.",
        "Only the subagent's final message survives — intermediate steps are lost during compaction.",
        "No — compaction removes all pre-compaction content, including subagent references.",
        "Yes — subagent transcripts persist independently of the main conversation and survive main-conversation compaction. Resume the subagent's own session to access its full history."
      ],
      "answer": 3,
      "explanation": "Subagent transcripts persist independently of the main conversation — they have their own session files. Even when the main coordinator's context is compacted (losing the detailed inline content), the subagent's full execution history remains accessible by resuming its session ID.",
      "distractorRationale": [
        "Non-existent-feature: background vs foreground doesn't affect transcript persistence — all subagent sessions are persisted independently regardless",
        "Blame-the-wrong-component: the subagent's full session transcript (all intermediate steps) persists on disk — compaction of the parent doesn't touch child transcripts",
        "Blame-the-wrong-component: compaction affects the main conversation's context window, not independent subagent transcript files on disk",
        "correct"
      ],
      "ref": "Domain 1 §5; subagent transcripts persist independently, survive main compaction"
    },
    {
      "id": "D1-045",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "prompt-chaining-with-gates",
      "cluster": "",
      "stem": "A support workflow has three sequential steps: (1) identify customer, (2) diagnose issue, (3) execute resolution. Between steps 2 and 3, a programmatic gate checks that the diagnosis maps to an actionable resolution in the policy database. If no mapping exists, the workflow escalates. What pattern is this?",
      "options": [
        "This is a dynamic orchestrator-workers pattern with runtime task decomposition.",
        "This is prompt chaining (fixed sequential pipeline) with programmatic gate checks between steps — the gate is code, not a prompt instruction, ensuring deterministic enforcement of the policy check.",
        "This is a routing pattern that classifies input and dispatches to handlers.",
        "This is an evaluator-optimizer pattern where the gate evaluates the diagnosis quality."
      ],
      "answer": 1,
      "explanation": "Prompt chaining decomposes a task into a known, ordered sequence of steps with programmatic gate checks between them. The gate is code-level verification (not prompt-based) — if the diagnosis has no policy mapping, the workflow deterministically escalates rather than proceeding probabilistically.",
      "distractorRationale": [
        "Blame-the-wrong-component: orchestrator-workers is for unpredictable subtasks — this workflow has fixed, known steps (identify → diagnose → resolve)",
        "correct",
        "Blame-the-wrong-component: routing classifies input at the start and dispatches — this is a sequential pipeline where every request goes through all steps in order",
        "Blame-the-wrong-component: evaluator-optimizer generates + critiques iteratively — the gate here is a pass/fail policy check, not quality feedback for revision"
      ],
      "ref": "Domain 1 §8, §6; prompt chaining with programmatic gates"
    },
    {
      "id": "D1-046",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "async-hooks-side-effects",
      "cluster": "",
      "stem": "A developer wants every tool call to be logged to an external audit service via an HTTP POST. They implement this in a PostToolUse hook, but the added network latency slows down every agent iteration by 200ms. What is the best optimization?",
      "options": [
        "Batch the audit logs and send them at the end of the session instead of per-tool-call.",
        "Use async output (`{ async: true }`) for the hook — it runs the side effect without blocking the agent's next iteration.",
        "Remove the hook and rely on the session transcript for audit purposes.",
        "Move the audit logging to a PreToolUse hook instead — pre-hooks execute faster."
      ],
      "answer": 1,
      "explanation": "For pure side effects (logging, notifications, audit), use async output ({ async: true }) on the hook. This fires the side effect without blocking the agent's execution flow — the HTTP POST happens in the background while the agent continues to its next iteration.",
      "distractorRationale": [
        "Over-engineering: batching loses real-time audit capability and adds complexity for buffering/flushing — async hooks solve the latency without changing the logging architecture",
        "correct",
        "Silent-suppression: session transcripts may not capture the same structured audit data (timing, success/failure of the call itself), and aren't sent to the external audit service",
        "Blame-the-wrong-component: PreToolUse doesn't execute faster — it fires at a different lifecycle point. The latency issue is the blocking HTTP call, not which hook event triggers it."
      ],
      "ref": "Domain 1 §7; async output for pure side effects in hooks"
    },
    {
      "id": "D1-047",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "easy",
      "concept": "simplicity-first-heuristic",
      "cluster": "",
      "stem": "A team is building a support agent to handle password reset requests. The workflow is always the same: verify identity → send reset link → confirm. A developer proposes building a full multi-agent system with a coordinator, identity-verification subagent, and reset-execution subagent. What is wrong with this approach?",
      "options": [
        "The subagents need more specialized descriptions to work effectively.",
        "The coordinator should also have a fallback subagent for edge cases.",
        "This is over-engineered — a simple fixed pipeline or even a single LLM call with tools suffices for a predictable, always-same workflow. Add agentic complexity only when it demonstrably improves outcomes.",
        "Multi-agent systems require at least 4 subagents to be effective."
      ],
      "answer": 2,
      "explanation": "The simplicity-first heuristic: use the smallest solution that works. A password reset is a fixed, predictable sequence — a simple prompt chain or single-agent tool-call loop handles it perfectly. Multi-agent orchestration adds cost, latency, and failure surface with zero quality improvement for this use case.",
      "distractorRationale": [
        "Blame-the-wrong-component: better descriptions don't fix the fundamental over-engineering — the problem is using a multi-agent system for a trivially simple workflow",
        "Over-engineering: adding MORE agents to an already over-engineered system compounds the problem rather than fixing it",
        "correct",
        "Non-existent-feature: there's no minimum subagent count requirement — the point is that this task needs zero subagents"
      ],
      "ref": "Domain 1 §8; simplicity first — add agentic complexity only when it demonstrably improves outcomes"
    },
    {
      "id": "D1-048",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "explicit-vs-automatic-delegation",
      "cluster": "",
      "stem": "A coordinator has two subagents: `deep-search` (description: 'Performs exhaustive multi-source academic research with citation verification') and `quick-lookup` (description: 'Fast single-source fact checks for simple queries'). When the coordinator prompt says 'Research the economic impact of AI on healthcare', Claude delegates to `quick-lookup`. How should this be fixed?",
      "options": [
        "Add `tool_choice: {name: 'deep-search'}` to force the delegation.",
        "Change the coordinator's model to Opus for better agent matching.",
        "Explicitly name the subagent in the coordinator's prompt: 'Use the deep-search agent to research the economic impact of AI on healthcare' — bypassing automatic matching.",
        "Remove `quick-lookup` so there's no ambiguity."
      ],
      "answer": 2,
      "explanation": "When automatic delegation (matching on description) picks the wrong subagent, explicitly naming it in the prompt bypasses the matching logic. This is the explicit invocation pattern — straightforward and reliable without requiring architectural changes.",
      "distractorRationale": [
        "Non-existent-feature: tool_choice targets tool calls, not Agent/Task subagent selection — and even if it could, it would bypass the coordinator's judgment on ALL queries, not just this one",
        "Blame-the-wrong-component: model tier doesn't improve agent matching reliability — the matching is based on description semantics, which both models can parse; the issue is ambiguity, not capability",
        "correct",
        "Over-engineering: removing a useful agent just because auto-matching failed once is disproportionate — explicit naming solves it cleanly"
      ],
      "ref": "Domain 1 §3; explicit vs automatic invocation"
    },
    {
      "id": "D1-049",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "hard",
      "concept": "unhandled-exception-in-hook",
      "cluster": "",
      "stem": "A PreToolUse hook on `process_refund` makes an HTTP call to a fraud-detection API. The API is unreachable and the hook throws an unhandled exception. What happens to the agent?",
      "options": [
        "The tool call is automatically denied as a safety measure when a hook throws.",
        "The agent skips the hook and proceeds with the tool call as if no hook existed.",
        "An unhandled exception in a hook can interrupt the entire agent — hooks must catch errors internally to maintain agent stability.",
        "The SDK automatically retries the hook three times before failing gracefully."
      ],
      "answer": 2,
      "explanation": "An unhandled exception in a hook can interrupt the agent execution. This is explicitly called out as something to guard against — always catch errors inside hooks to maintain agent stability. The hook should handle the API failure gracefully (e.g., deny with a reason, or allow with a warning).",
      "distractorRationale": [
        "Non-existent-feature: there's no automatic deny-on-throw behavior — the exception propagates and can crash the agent loop",
        "Non-existent-feature: hooks don't have an automatic skip/bypass mechanism — an unhandled throw is a real failure",
        "correct",
        "Non-existent-feature: there's no built-in retry mechanism for hooks — error handling is the hook author's responsibility"
      ],
      "ref": "Domain 1 §7; catch errors inside hooks — unhandled exception can interrupt the agent"
    },
    {
      "id": "D1-050",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "nested-subagents-depth",
      "cluster": "",
      "stem": "A developer productivity system has three layers: a coordinator delegates to a `module-analyzer` subagent, which in turn wants to delegate to a `dependency-checker` sub-subagent. Is this possible, and what should the developer be aware of?",
      "options": [
        "Subagents cannot spawn their own subagents — only the top-level coordinator can delegate.",
        "Yes, but only if the sub-subagent uses the same model as the top-level coordinator.",
        "Yes — since v2.1.172, subagents can spawn their own subagents up to a depth limit. Ensure `Agent` is in the sub-subagent's parent's allowedTools.",
        "Yes, but nested subagents share context with their grandparent coordinator."
      ],
      "answer": 2,
      "explanation": "Since Claude Code v2.1.172, subagents can spawn their own subagents (nested delegation) up to a depth limit. The same rules apply at each level: the parent must have 'Agent' in allowedTools, and the child starts with isolated context.",
      "distractorRationale": [
        "Non-existent-feature: this restriction was lifted in v2.1.172 — nested subagents are supported",
        "Non-existent-feature: model choice is independent at each level — a sub-subagent can use any model regardless of what the coordinator uses",
        "correct",
        "Non-existent-feature: context isolation applies at every level — a sub-subagent has no access to its grandparent's context, only what its immediate parent passes in the prompt"
      ],
      "ref": "Domain 1 §3; nested subagents (v2.1.172); allowedTools requirement at each level"
    },
    {
      "id": "D1-051",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "easy",
      "concept": "coordinator-does-decomposition-not-leaf-work",
      "cluster": "",
      "stem": "A research coordinator receives a request to analyze 10 academic papers. Instead of delegating, it reads all 10 papers itself, filling its context window. By paper 7, it starts losing details from earlier papers. What architectural mistake was made?",
      "options": [
        "The coordinator should have delegated the paper-reading to subagents — coordinators do decomposition and aggregation, not leaf work. Each subagent would process papers in its own isolated context without polluting the coordinator's window.",
        "The papers should have been pre-processed into shorter summaries before being sent to the coordinator.",
        "The coordinator should have used a model with a larger context window.",
        "The coordinator's max_tokens setting was too low."
      ],
      "answer": 0,
      "explanation": "The coordinator's role is task decomposition + aggregation, not doing leaf work itself. By reading all papers directly, it polluted its own context window. Subagents each get their own fresh context — a research subagent can read papers without consuming the coordinator's budget.",
      "distractorRationale": [
        "correct",
        "Blame-the-wrong-component: pre-processing adds a pipeline step but doesn't fix the fundamental issue — the coordinator shouldn't be doing leaf work regardless of input size",
        "Over-engineering: a larger window doesn't fix attention quality — 'lost in the middle' still applies. The architectural fix is delegation, not brute-force context.",
        "Blame-the-wrong-component: max_tokens controls output length, not context window capacity — this is a context management issue, not an output truncation issue"
      ],
      "ref": "Domain 1 §2; coordinator does decomposition and aggregation, not leaf work"
    },
    {
      "id": "D1-052",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "hard",
      "concept": "tool-use-id-matching-requirement",
      "cluster": "",
      "stem": "A support agent's loop calls two tools in parallel: `get_customer` and `lookup_order`. The developer's code executes both but accidentally swaps the `tool_use_id` values when constructing the tool_result messages — `get_customer`'s result carries `lookup_order`'s ID and vice versa. What is the consequence?",
      "options": [
        "Claude receives the wrong data attributed to each tool — it believes the customer data is the order data and vice versa, leading to incorrect reasoning and potentially wrong actions.",
        "The API returns a validation error rejecting the mismatched IDs.",
        "The results are ignored entirely and Claude re-requests both tool calls.",
        "The API silently accepts the swapped results and Claude processes them correctly based on content."
      ],
      "answer": 0,
      "explanation": "Every tool_result must carry the matching tool_use_id from the corresponding tool_use block. Swapped IDs mean Claude attributes the wrong output to each tool — it reads order data thinking it's customer data. This is a subtle, dangerous bug that causes silent logical errors.",
      "distractorRationale": [
        "correct",
        "Non-existent-feature: the API may or may not validate ID formats, but semantically misattributed results that use valid IDs from the same turn typically pass validation",
        "Non-existent-feature: there's no automatic re-request mechanism for mismatched results — Claude proceeds with whatever data it receives",
        "Blame-the-wrong-component: Claude trusts the tool_use_id linkage to know which result came from which tool — it doesn't parse content to verify attribution"
      ],
      "ref": "Domain 1 §1; tool_use_id matching requirement; parallel tool results"
    },
    {
      "id": "D1-053",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "background-subagents-default",
      "cluster": "",
      "stem": "A developer notices that after invoking a subagent, the coordinator continues producing output without waiting for the subagent's result. In earlier versions, the coordinator always waited. What changed?",
      "options": [
        "Since v2.1.198, subagents run in the background by default. Claude sets `run_in_background: false` only when it needs the result before continuing. The coordinator proceeds because it doesn't need the result yet.",
        "The subagent's model was downgraded, causing it to run in a non-blocking queue.",
        "A bug in the hook system is preventing the coordinator from receiving the result callback.",
        "The coordinator's max_turns was reduced, forcing it to skip waiting."
      ],
      "answer": 0,
      "explanation": "Since Claude Code v2.1.198, subagents default to background execution. The coordinator only blocks on a subagent when it explicitly needs the result for its next step (run_in_background: false). This enables natural concurrency for independent tasks.",
      "distractorRationale": [
        "correct",
        "Blame-the-wrong-component: model tier has nothing to do with blocking behavior — background execution is a platform-level default",
        "Blame-the-wrong-component: this is expected behavior since v2.1.198, not a bug — background execution is the designed default",
        "Blame-the-wrong-component: max_turns limits iterations, it doesn't affect whether the coordinator waits for subagent results"
      ],
      "ref": "Domain 1 §3; subagents default to background (v2.1.198); run_in_background:false when result needed"
    },
    {
      "id": "D1-054",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "coordinator-routing-responsibility",
      "cluster": "",
      "stem": "A research system has specialized subagents for different source types: `academic-search`, `news-search`, and `patent-search`. A user asks about 'recent AI breakthroughs in drug discovery.' The coordinator delegates only to `academic-search`, missing relevant patent filings and industry news. What coordinator responsibility failed?",
      "options": [
        "Result aggregation — the coordinator failed to merge results from multiple subagents.",
        "The academic-search subagent's description was too narrow, preventing it from finding patents and news.",
        "Error handling — the coordinator should have detected the incomplete coverage from academic-search's results.",
        "Task decomposition — the coordinator failed to identify that this query spans multiple source types and should have delegated to all three relevant subagents."
      ],
      "answer": 3,
      "explanation": "The coordinator's routing/decomposition responsibility includes determining WHICH subagents to invoke for a given query. 'Recent AI breakthroughs in drug discovery' spans academic papers, patents, and news — the coordinator should have identified all three dimensions and delegated accordingly.",
      "distractorRationale": [
        "Blame-the-wrong-component: aggregation applies after multiple subagents return — the coordinator never delegated to news-search or patent-search, so there's nothing to aggregate",
        "Blame-the-wrong-component: the academic-search subagent correctly searched academic sources — finding patents and news is NOT its job. The coordinator should have routed to the other specialists.",
        "Blame-the-wrong-component: error handling applies when subagents fail or return errors — here the coordinator simply never invoked the other subagents in the first place",
        "correct"
      ],
      "ref": "Domain 1 §2; coordinator routing responsibility; decomposition coverage"
    },
    {
      "id": "D1-055",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "easy",
      "concept": "max-tokens-not-done",
      "cluster": "",
      "stem": "A support agent's response is cut off mid-sentence while explaining a refund policy. The loop code checks `stop_reason == 'max_tokens'` and terminates, sending the truncated response to the customer. What is wrong?",
      "options": [
        "The system prompt should instruct the agent to be more concise to avoid hitting the limit.",
        "The agent should be restarted from scratch with a fresh session.",
        "`max_tokens` means the output cap was too low, NOT that the agent is done. The truncated response should not be sent — increase max_tokens and re-request, or stream to the user.",
        "Nothing — max_tokens is a valid completion signal indicating the agent finished its thought."
      ],
      "answer": 2,
      "explanation": "max_tokens means YOUR output cap was hit — the agent wasn't finished. Treating it as 'done' sends truncated, incomplete responses. The correct action is to increase max_tokens or stream. Only end_turn means the agent naturally completed.",
      "distractorRationale": [
        "Probabilistic-control-for-a-hard-requirement: prompt-based conciseness is unreliable and doesn't guarantee you'll stay under the cap — the fix is raising the cap, not hoping the model is brief enough",
        "Over-engineering: restarting the entire session is wildly disproportionate — just increase the output cap for this response",
        "correct",
        "Blame-the-wrong-component: max_tokens is explicitly NOT a completion signal — it's a truncation signal that requires remediation"
      ],
      "ref": "Domain 1 §1; max_tokens is not 'done'; confusable-pairs: end_turn vs max_tokens"
    },
    {
      "id": "D1-056",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "skills-in-agentdefinition",
      "cluster": "",
      "stem": "A developer defines a `documentation-writer` subagent that needs access to the team's writing style guide (a skill containing templates and rules). The skill is defined at the project level in `.claude/skills/`. How should it be made available to the subagent?",
      "options": [
        "Copy the skill content into the subagent's `prompt` field since subagents can't access skills.",
        "Reference the skill via `@import` in the subagent's system prompt.",
        "Include the skill name in the AgentDefinition's `skills` array — skills must be explicitly listed to be preloaded into a subagent's context.",
        "Skills at the project level are automatically available to all subagents in that project."
      ],
      "answer": 2,
      "explanation": "AgentDefinition has a `skills` field — an array of skill names to preload into the subagent's context. Skills are NOT automatically inherited by subagents (they start with isolated context). You must explicitly list which skills a subagent needs.",
      "distractorRationale": [
        "Over-engineering: copying skill content into the prompt is fragile and duplicative — the skills field exists precisely for this purpose",
        "Non-existent-feature: @import works in CLAUDE.md configuration, not inside AgentDefinition prompt strings — use the skills array instead",
        "correct",
        "Non-existent-feature: skills are not auto-inherited — subagents have isolated context and only get what's explicitly listed in their definition"
      ],
      "ref": "Domain 1 §3; AgentDefinition skills field"
    },
    {
      "id": "D1-057",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "coordinator-aggregation-responsibility",
      "cluster": "",
      "stem": "Three research subagents return results about the same topic from different sources: one says the market is growing at 15%, another says 12%, and the third says 18%. The coordinator simply concatenates all three results and returns them as the final answer. What coordinator responsibility is being neglected?",
      "options": [
        "Routing — the coordinator should have sent all three queries to the same subagent for consistency.",
        "Error handling — conflicting numbers indicate one subagent failed.",
        "Result aggregation — the coordinator should synthesize conflicting findings, noting discrepancies, weighting sources, and presenting a coherent analysis rather than raw concatenation.",
        "Task decomposition — the coordinator split the task incorrectly."
      ],
      "answer": 2,
      "explanation": "The coordinator's aggregation responsibility includes synthesizing subagent outputs into a coherent final answer. When results conflict, it should note discrepancies, attribute sources, and present a reasoned synthesis — not blindly concatenate. Raw concatenation leaves the user to reconcile conflicts themselves.",
      "distractorRationale": [
        "Blame-the-wrong-component: sending all queries to one subagent defeats the purpose of multi-source research — diverse sources are valuable, the coordinator just needs to synthesize them properly",
        "Blame-the-wrong-component: conflicting numbers from different sources are normal (different methodologies, timeframes, scopes) — not errors. The coordinator should reconcile, not assume failure.",
        "correct",
        "Blame-the-wrong-component: decomposition was fine — querying multiple sources for the same topic is good research practice; the problem is in how results are combined"
      ],
      "ref": "Domain 1 §2; coordinator result aggregation responsibility"
    },
    {
      "id": "D1-058",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "fork-vs-resume-mutation",
      "cluster": "",
      "stem": "A support agent session has resolved 3 of 4 customer issues. The agent wants to try two different approaches for the 4th issue. A developer uses `resume` with the session ID to try approach A, then uses `resume` again with the same session ID to try approach B. What goes wrong?",
      "options": [
        "Nothing — resume creates independent branches each time it's called.",
        "Resume requires a different working directory for each attempt.",
        "The session ID becomes invalid after the first resume.",
        "The second resume continues from where approach A left off (including A's actions), not from the pre-attempt baseline. Resume MUTATES the session — use fork_session to branch without contaminating the original."
      ],
      "answer": 3,
      "explanation": "Resume adds to the same session — it mutates it. After trying approach A via resume, the session now contains A's history. Resuming again continues from A, not from the clean pre-attempt state. To explore alternatives from a shared baseline, use fork_session which creates a new session leaving the original untouched.",
      "distractorRationale": [
        "Non-existent-feature: resume does NOT create independent branches — that's what fork does. Resume appends to the same session history.",
        "Blame-the-wrong-component: working directory must MATCH for resume to work — requiring different directories would prevent resume entirely",
        "Non-existent-feature: session IDs remain valid indefinitely — resume can be called any number of times on the same ID (each time extending it)",
        "correct"
      ],
      "ref": "Domain 1 §4, §5; fork vs resume — resume mutates, fork branches"
    },
    {
      "id": "D1-059",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "settingsources-project-claudemd",
      "cluster": "",
      "stem": "A subagent defined in AgentDefinition has its own system prompt, but the team's project-level CLAUDE.md contains important coding standards the subagent should follow. How does the subagent gain access to the project CLAUDE.md content?",
      "options": [
        "Project CLAUDE.md is always automatically loaded into every subagent regardless of configuration.",
        "Copy the CLAUDE.md content into the subagent's prompt field.",
        "Reference the CLAUDE.md file path in the subagent's tools list.",
        "If `settingSources` in the subagent's definition loads it (or it's loaded by default), the subagent receives project CLAUDE.md. This is a designed inheritance path separate from conversation context."
      ],
      "answer": 3,
      "explanation": "While subagents have isolated conversation context, project CLAUDE.md can be loaded via settingSources configuration. This is a separate inheritance mechanism from the conversation — the subagent receives project standards through settings, even though it doesn't inherit the parent's conversation history.",
      "distractorRationale": [
        "Heuristic-guess-on-ambiguity: 'always automatically' is too strong — the behavior depends on settingSources configuration; it's not unconditional",
        "Over-engineering: manually copying content is fragile and duplicative — settingSources is the designed mechanism for this exact use case",
        "Non-existent-feature: file paths in the tools list make files available for the agent to READ — they don't inject content into context automatically",
        "correct"
      ],
      "ref": "Domain 1 §2, §3; subagent receives project CLAUDE.md if settingSources loads it"
    },
    {
      "id": "D1-060",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "model-switch-invalidates-prompt-cache",
      "cluster": "",
      "stem": "A research coordinator runs on Opus and occasionally needs quick fact-checks mid-conversation. A developer proposes switching the coordinator itself to Haiku for those turns (changing the model parameter on the same conversation) and switching back to Opus for complex reasoning. What problem does this introduce?",
      "options": [
        "Switching models mid-conversation invalidates the prompt cache, eliminating cache hits on the (potentially large) conversation prefix. Delegate fact-checks to a Haiku SUBAGENT instead — this keeps the coordinator's cache intact.",
        "Haiku has a smaller context window and will truncate the conversation history.",
        "Haiku can't read the conversation history created by Opus — the formats are incompatible.",
        "The API doesn't allow changing models within the same message sequence."
      ],
      "answer": 0,
      "explanation": "Switching models mid-conversation invalidates the prompt cache. For a coordinator with a large conversation history, this eliminates cache hits on every model switch, dramatically increasing costs and latency. The correct pattern is to delegate cheap tasks to a subagent on a cheaper model, preserving the coordinator's cache.",
      "distractorRationale": [
        "correct",
        "Blame-the-wrong-component: while Haiku may have a smaller window on some versions, the primary architectural issue is cache invalidation, not truncation",
        "Non-existent-feature: all Claude models use the same conversation format — history is interoperable across model sizes",
        "Non-existent-feature: the API does allow changing models between turns in the same conversation — it's just inadvisable due to cache invalidation"
      ],
      "ref": "Domain 1 §2, §3; delegate to cheaper model via subagent to avoid invalidating prompt cache"
    },
    {
      "id": "D2-001",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "rich-descriptions-fix-misrouting",
      "cluster": "",
      "stem": "The Customer Support agent frequently calls `process_refund` when customers ask about return policies, even though `lookup_order` would be appropriate. The tool descriptions for both are one-liners: `process_refund: \"Processes a refund\"` and `lookup_order: \"Looks up an order\"`. What is the most effective first step to fix this misrouting?",
      "options": [
        "Expand both tool descriptions to 3–4 sentences each, specifying when to use each, what inputs are expected, what each returns, and explicit boundaries (e.g., process_refund: only after identity verified and refund confirmed)",
        "Build a routing classifier that parses the user's intent before passing to Claude",
        "Add few-shot examples in the system prompt showing the correct tool for each scenario",
        "Consolidate process_refund and lookup_order into a single tool with an action enum parameter"
      ],
      "answer": 0,
      "explanation": "Tool descriptions are the #1 driver of tool selection. Minimal descriptions produce unreliable selection. Expanding to 3–4+ sentences covering what/when/returns/boundaries is the lowest-effort root-cause fix.",
      "distractorRationale": [
        "correct",
        "Over-engineering: a routing classifier adds ML infra prematurely when the root cause is bad descriptions.",
        "Over-engineering: few-shot adds tokens without fixing the root cause (thin descriptions). Exam-strategy archetype: 'probabilistic control' — examples don't guarantee routing.",
        "These tools act on different resources (refund vs. order lookup); consolidation applies to near-duplicate action tools on the same resource, not fundamentally different operations."
      ],
      "ref": "Domain 2 §2.1 (rich descriptions), exam-strategy Q2, confusable-pairs 'Expand description vs add few-shot/classifier'"
    },
    {
      "id": "D2-002",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "hard",
      "concept": "structured-error-business-rule-rejection",
      "cluster": "",
      "stem": "The `process_refund` MCP tool is called for a customer whose order is older than the 90-day refund window. The tool correctly rejects the request. Which response structure best enables the agent to recover and communicate appropriately to the customer?",
      "options": [
        "Return `isError: false` with an empty result array to indicate no refund was processed",
        "Return `isError: true` with content: `{\"errorCategory\":\"business\",\"isRetryable\":false,\"message\":\"Refund denied: order older than 90-day window. Do not retry; offer store credit instead.\"}`",
        "Return `isError: true` with content: `\"Operation failed\"`",
        "Return a JSON-RPC protocol error with code -32602 and message \"Refund policy violation\""
      ],
      "answer": 1,
      "explanation": "Business-rule violations need isError:true with structured metadata: errorCategory (business), isRetryable (false so the agent won't loop), and a human-readable message with the corrective action. This lets the agent both recover and communicate to the customer.",
      "distractorRationale": [
        "Silent suppression: an empty success result makes the agent treat a policy denial as 'nothing happened' — fundamentally different from a business-rule violation.",
        "correct",
        "Silent suppression / opaque failure: 'Operation failed' gives the model nothing to act on — can't tell if retryable, can't explain to customer, may blindly retry.",
        "Protocol errors (JSON-RPC error) are for transport/client issues (unknown tool, malformed request), not business-logic failures. The model never sees JSON-RPC errors in context."
      ],
      "ref": "Domain 2 §2.2 (structured error responses, business errors, isError:true vs protocol error), confusable-pairs 'isError:true vs JSON-RPC error'"
    },
    {
      "id": "D2-003",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "multiple-matches-disambiguate-not-guess",
      "cluster": "",
      "stem": "The support agent calls `get_customer` with a partial name and receives two matching records. What should the tool return so the agent handles this correctly?",
      "options": [
        "Return isError:true with errorCategory 'validation' and a message to narrow the search",
        "Return an empty result to force the agent to ask for more information",
        "Return isError:false with both records and a message instructing the agent to ask the customer for a disambiguating identifier (e.g., email or order ID)",
        "Return the most likely matching record based on recent activity"
      ],
      "answer": 2,
      "explanation": "Multiple matches is not an error — the query succeeded. Return the results with guidance so the agent asks for disambiguation. The agent should never guess 'most likely' (heuristic-guess archetype).",
      "distractorRationale": [
        "This isn't an error — the tool successfully queried and found results. isError:true would be incorrect since the operation succeeded; the ambiguity is in the data, not the tool execution.",
        "Silent suppression: returning empty hides the actual matches and misrepresents the state — there ARE records, the agent needs to disambiguate.",
        "correct",
        "Heuristic-guess-on-ambiguity: never guess the most likely match — risks acting on the wrong customer's account."
      ],
      "ref": "Domain 2 §2.2 (access failure vs valid result), exam-strategy 'heuristic guess on ambiguity', confusable-pairs 'Ask for another identifier vs heuristic guess'"
    },
    {
      "id": "D2-004",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "local-recovery-then-propagate-partial",
      "cluster": "",
      "stem": "The research system's search subagent encounters a timeout when querying an external API. It has partial results from a previous successful call. What is the correct error-handling behavior?",
      "options": [
        "Return a generic status message 'search unavailable' after exhausting retries",
        "Retry the timed-out call locally (transient error); if it still fails, propagate to the coordinator with isError:true, the partial results collected so far, and what was attempted",
        "Propagate the timeout exception immediately to the coordinator to terminate the research workflow",
        "Return an empty result with isError:false so the synthesis subagent can work with whatever is available"
      ],
      "answer": 1,
      "explanation": "Timeouts are transient — retry locally first. If unrecoverable, propagate structured error context (failure type + partial results + what was attempted) so the coordinator can make an intelligent recovery decision.",
      "distractorRationale": [
        "Opaque failure: 'search unavailable' hides the partial results, what was attempted, and alternatives — the coordinator can't recover intelligently.",
        "correct",
        "Over-reaction / total termination: propagating immediately without retry wastes the opportunity for local recovery; terminating the whole workflow for one transient failure is disproportionate.",
        "Silent suppression: marking a timeout as success with empty results conflates 'access failure' with 'valid empty result' — the coordinator can't distinguish outage from 'nothing found'."
      ],
      "ref": "Domain 2 §2.2 (local recovery, transient errors, propagate partial results), exam-strategy Q8, confusable-pairs 'Local recovery vs propagate'"
    },
    {
      "id": "D2-005",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "easy",
      "concept": "grep-searches-content-glob-searches-paths",
      "cluster": "",
      "stem": "A developer wants to find all files in their project that contain the string `handleAuthentication`. Which built-in tool should they use?",
      "options": [
        "Bash with `find . -name '*handleAuthentication*'`",
        "Glob — finds files by path/name pattern",
        "Read — reads files and can search for strings",
        "Grep — searches file contents for regex patterns"
      ],
      "answer": 3,
      "explanation": "Grep searches inside file contents using regex. Glob finds files by path/name pattern (not content). The dedicated Grep tool should be used over Bash grep/find when searching file contents.",
      "distractorRationale": [
        "Built-in tools should be preferred over Bash equivalents — Grep is the dedicated content-search tool.",
        "Grep vs Glob confusion: Glob finds files by path/name patterns (e.g., **/*.ts), not by content within files.",
        "Read retrieves a specific file's contents; it doesn't search across multiple files for a string.",
        "correct"
      ],
      "ref": "Domain 2 §2.5 (Grep vs Glob), confusable-pairs 'Grep vs Glob'"
    },
    {
      "id": "D2-006",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "edit-unique-anchor-targeted-change",
      "cluster": "",
      "stem": "An agent needs to make a targeted change to a function signature that appears exactly once in a 500-line file. Which approach is correct?",
      "options": [
        "Use Read+Write because Edit cannot handle files longer than 200 lines",
        "Use Edit with the exact old_string (the unique function signature) and the new_string replacement",
        "Use Bash with sed to perform the replacement",
        "Use Write to overwrite the entire file with the modified version without first reading it"
      ],
      "answer": 1,
      "explanation": "Edit performs targeted changes via exact string replacement. Since the signature is unique, Edit is the correct tool — it requires a prior Read and a unique old_string match.",
      "distractorRationale": [
        "Non-existent limitation: there is no 200-line limit on Edit. Read+Write is the fallback when the anchor string is NOT unique, not for file length.",
        "correct",
        "Built-in Edit should be preferred over Bash sed. Dedicated tools take precedence over shell equivalents.",
        "Write requires having Read the file first. Overwriting without reading violates the 'must have Read an existing file first' rule for Write."
      ],
      "ref": "Domain 2 §2.5 (Edit = unique-anchor targeted change), confusable-pairs 'Edit vs Read+Write'"
    },
    {
      "id": "D2-007",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "edit-replace-all-non-unique-anchor",
      "cluster": "",
      "stem": "An agent needs to replace a logging statement that appears in 12 different locations across a file. The old_string for Edit is not unique. What is the sanctioned approach?",
      "options": [
        "Run Edit 12 times, once for each occurrence, using line numbers to disambiguate",
        "Read the entire file, make all modifications in-memory, then Write the complete modified content",
        "Use Edit with replace_all:true since the change is identical at every location",
        "Use Bash with sed -i to perform a global replacement"
      ],
      "answer": 2,
      "explanation": "Edit supports replace_all:true for the case where old_string appears multiple times and the same replacement applies to all occurrences. This is the direct mechanism for non-unique anchors with uniform changes. Read+Write is the fallback when the changes differ per occurrence.",
      "distractorRationale": [
        "Non-existent feature: Edit does not accept line numbers for disambiguation.",
        "Read+Write is the general fallback when Edit can't find a unique anchor, but Edit with replace_all:true is more precise when all occurrences get the same replacement.",
        "correct",
        "Dedicated built-in tools should be preferred over Bash equivalents like sed."
      ],
      "ref": "Domain 2 §2.5 (Edit requires unique old_string OR replace_all:true; Read+Write = fallback for non-unique anchor)"
    },
    {
      "id": "D2-008",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "scope-tools-per-subagent-role",
      "cluster": "",
      "stem": "The multi-agent research system has 18 tools available to the coordinator. Subagents are selecting incorrect tools approximately 30% of the time despite adequate descriptions. What is the most appropriate architectural fix?",
      "options": [
        "Scope each subagent to only the 4–5 tools its role requires, removing access to tools outside its specialization",
        "Add a trained intent classifier that pre-routes requests to the correct tool before Claude sees them",
        "Switch to a higher-tier model with better reasoning capabilities for tool selection",
        "Increase the tool descriptions to 10+ sentences each to provide more disambiguation context"
      ],
      "answer": 0,
      "explanation": "Anthropic states 'more tools don't always lead to better outcomes' and recommends ~4–5 tools per agent. 18 tools degrades selection reliability. Scoping each subagent to only its role's tools is the structural fix that removes ambiguity at the source.",
      "distractorRationale": [
        "correct",
        "Over-engineering: a trained classifier adds ML infra when the root cause is too many tools per agent. Simpler architectural scoping fixes the issue.",
        "Over-engineering / non-existent-feature adjacent: 'higher-tier model' is the exam's standard trap. The issue is architecture (too many tools), not model capability.",
        "Diminishing returns: descriptions are already adequate. The issue is decision complexity from 18 simultaneous options, not description quality."
      ],
      "ref": "Domain 2 §2.3 (18 vs 4–5 tools, scoped tool access), exam-strategy 'over-provisioning' archetype"
    },
    {
      "id": "D2-009",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "scoped-cross-role-tool-least-privilege",
      "cluster": "",
      "stem": "The synthesis subagent occasionally needs to verify a simple factual claim against a web source. Currently it must route all verification requests through the coordinator to the search subagent. This adds latency for straightforward checks. What is the correct design?",
      "options": [
        "Have the synthesis agent include unverified claims with a confidence score and let downstream consumers decide",
        "Give the synthesis agent a scoped verify_fact tool limited to single-URL lookups; route complex multi-source verification through the coordinator",
        "Pre-fetch all potentially needed sources before synthesis begins to avoid runtime verification",
        "Give the synthesis agent access to all web-search tools so it can handle any verification independently"
      ],
      "answer": 1,
      "explanation": "Least privilege: give the synthesis agent a constrained tool for the common simple case (85% single-fact checks), keeping complex verification on the coordinator path. This balances latency reduction with scoped access.",
      "distractorRationale": [
        "Confidence/sentiment as proxy: self-reported confidence is poorly calibrated. This shifts the problem downstream rather than solving it.",
        "correct",
        "Over-engineering: pre-fetching all sources is impractical (unknown what will need verification) and wastes resources.",
        "Over-provisioning: giving all web-search tools violates least privilege, degrades selection reliability, and invites misuse outside the synthesis role."
      ],
      "ref": "Domain 2 §2.3 (scoped cross-role tool), exam-strategy Q9, confusable-pairs 'Scoped cross-role tool vs all tools'"
    },
    {
      "id": "D2-010",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "tool-choice-forced-first-turn",
      "cluster": "",
      "stem": "You need the support agent to always call `get_customer` as the first action in every conversation before any other tool can be used. Which `tool_choice` configuration achieves this?",
      "options": [
        "Set tool_choice to {\"type\":\"any\"} and instruct the system prompt to prefer get_customer first",
        "Set tool_choice to {\"type\":\"tool\",\"name\":\"get_customer\"} for the first turn, then switch to {\"type\":\"auto\"} for subsequent turns",
        "Set tool_choice to {\"type\":\"none\"} until customer data is loaded, then enable tools",
        "Set tool_choice to {\"type\":\"auto\"} with a strong system-prompt instruction saying 'always call get_customer first'"
      ],
      "answer": 1,
      "explanation": "Forcing a specific tool with {type:'tool',name:'get_customer'} guarantees that exact tool runs first — this is the pattern for ordered pipelines. Then switch to auto for flexible subsequent turns.",
      "distractorRationale": [
        "'any' guarantees A tool call but not WHICH tool — the agent might call lookup_order or another tool first. The system-prompt instruction is probabilistic, not deterministic.",
        "correct",
        "tool_choice:none prevents ALL tool use — you'd get a text response with no tool call, which doesn't help load customer data.",
        "Probabilistic control: system-prompt instructions have non-zero failure rate. When the requirement is hard (must always call first), use the deterministic mechanism."
      ],
      "ref": "Domain 2 §2.3 (tool_choice forced = ordered pipeline), confusable-pairs 'tool_choice: any vs forced', exam-strategy principle 1"
    },
    {
      "id": "D2-011",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "mcp-json-project-scope-env-var-expansion",
      "cluster": "",
      "stem": "A team wants to share an MCP server configuration for their PostgreSQL database so that every developer who clones the repo gets access. The connection string contains a secret. How should this be configured?",
      "options": [
        "Add the server to .mcp.json with the connection string hardcoded since the repo is private",
        "Create a .claude/config.json file with the server configuration and connection string",
        "Add the server to .mcp.json (project scope) using ${DB_CONNECTION_STRING} env-var expansion; each developer sets the env var locally",
        "Add the server to each developer's ~/.claude.json with the connection string hardcoded"
      ],
      "answer": 2,
      "explanation": ".mcp.json is project scope, committed to git, and shared with the team. Env-var expansion (${VAR}) keeps secrets out of the repo while letting each developer provide their own credentials.",
      "distractorRationale": [
        "Hardcoding secrets in a committed file is a security anti-pattern regardless of repo visibility.",
        "Non-existent feature: .claude/config.json with a commands array doesn't exist in the MCP configuration system.",
        "correct",
        "~/.claude.json is user/local scope — not shared via git. New team members would have to manually configure it."
      ],
      "ref": "Domain 2 §2.4 (.mcp.json = project scope, env-var expansion), confusable-pairs '.mcp.json vs ~/.claude.json'"
    },
    {
      "id": "D2-012",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "easy",
      "concept": "env-var-unset-fails-parse",
      "cluster": "",
      "stem": "In a `.mcp.json` file, what happens if you use `${GITHUB_TOKEN}` and the environment variable GITHUB_TOKEN is not set?",
      "options": [
        "The value is replaced with the literal text '${GITHUB_TOKEN}'",
        "The server starts but authentication fails silently at runtime",
        "The configuration fails to parse — ${VAR} without a default requires the variable to be set",
        "The value is replaced with an empty string"
      ],
      "answer": 2,
      "explanation": "${VAR} (without :-default) fails to parse if unset. Use ${VAR:-default} to provide a fallback. This is a deliberate fail-fast design to prevent running with missing credentials.",
      "distractorRationale": [
        "Incorrect: the expansion syntax is not passed through literally — it's always interpreted.",
        "Incorrect: the failure happens at parse/config time, not at runtime. The server won't start.",
        "correct",
        "Incorrect: ${VAR} does NOT silently expand to empty — it fails. Only ${VAR:-default} provides a fallback."
      ],
      "ref": "Domain 2 §2.4 (env-var expansion: ${VAR} fails if unset vs ${VAR:-default}), confusable-pairs '${VAR} vs ${VAR:-default}'"
    },
    {
      "id": "D2-013",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "enhance-mcp-description-over-builtin",
      "cluster": "",
      "stem": "The research system has both an MCP server exposing a GitHub issue tracker and a built-in Grep tool. When asked to find issues related to authentication failures, the agent always uses Grep to search local code instead of the MCP GitHub tool. What is the most likely cause and fix?",
      "options": [
        "Set tool_choice to force the GitHub MCP tool for all queries containing 'issue'",
        "The MCP tool's description is too brief — enhance it to explain its capabilities and outputs in detail so the agent prefers it over the built-in when appropriate",
        "Add a routing classifier that detects 'issue' keywords and directs to the MCP tool",
        "Remove the Grep tool from the agent's available tools to eliminate competition"
      ],
      "answer": 1,
      "explanation": "Anthropic guidance: 'Enhance MCP tool descriptions to explain capabilities and outputs in detail — otherwise the agent may prefer a built-in tool (like Grep) over a more capable MCP tool.' The root cause is description quality, not tool availability.",
      "distractorRationale": [
        "Over-engineering: forcing a specific tool for keyword matches is brittle (not all 'issue' queries mean GitHub issues) and prevents the flexibility of auto selection.",
        "correct",
        "Over-engineering: a routing classifier adds ML infra when better descriptions would fix the selection naturally.",
        "Over-restriction: Grep is still needed for code searches. Removing it eliminates a core capability to fix a description problem."
      ],
      "ref": "Domain 2 §2.4 (enhance MCP descriptions so agent doesn't fall back to Grep), §2.1 (descriptions drive routing)"
    },
    {
      "id": "D2-014",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "hard",
      "concept": "system-prompt-keyword-overrides-descriptions",
      "cluster": "",
      "stem": "The support agent has tools: get_customer, lookup_order, process_refund, escalate_to_human. The system prompt states 'Always search the knowledge base first before taking any action.' Agents are now calling a knowledge-base search tool even for simple order lookups where lookup_order would suffice. What is the root cause?",
      "options": [
        "The agent's temperature is too high, causing random tool selection",
        "The knowledge-base search tool has a higher priority rank in the tools array",
        "The tool descriptions for lookup_order are too detailed, causing the agent to avoid it",
        "System-prompt keyword sensitivity is overriding tool descriptions — the strong directive 'always search first' biases selection away from more specific tools"
      ],
      "answer": 3,
      "explanation": "System-prompt keywords can override tool descriptions. 'Always search the knowledge base first' creates a strong bias that overrides well-written tool descriptions. The fix is to make the instruction more nuanced or remove the blanket directive.",
      "distractorRationale": [
        "Over-simplification: temperature affects text generation randomness but tool selection in this case is being deterministically biased by the strong system-prompt instruction.",
        "Non-existent feature: tools don't have priority ranks in the array — selection is driven by descriptions and system-prompt context, not array ordering.",
        "Inverted logic: more detailed descriptions improve selection, they don't cause avoidance.",
        "correct"
      ],
      "ref": "Domain 2 §2.1 (system-prompt keyword sensitivity can override tool descriptions)"
    },
    {
      "id": "D2-015",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "easy",
      "concept": "glob-finds-files-by-path-pattern",
      "cluster": "",
      "stem": "A developer wants to find all TypeScript test files in their project (files matching `**/*.test.tsx`). Which built-in tool is correct?",
      "options": [
        "Bash with `find . -name '*.test.tsx'`",
        "Grep — searches file contents with regex",
        "Glob — finds files by path/name pattern",
        "Read — reads directory listings"
      ],
      "answer": 2,
      "explanation": "Glob finds files by path/name pattern (e.g., **/*.test.tsx). Grep searches inside files for content. The dedicated Glob tool should be used over Bash find for path-based file discovery.",
      "distractorRationale": [
        "Bash find works but dedicated built-in tools should be preferred over shell equivalents.",
        "Grep vs Glob confusion: Grep searches file contents (regex), not file paths/names.",
        "correct",
        "Read reads a specific file's content or paginates it; it doesn't search for files by pattern."
      ],
      "ref": "Domain 2 §2.5 (Glob = paths), confusable-pairs 'Grep vs Glob'"
    },
    {
      "id": "D2-016",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "incremental-codebase-grep-read-follow",
      "cluster": "",
      "stem": "An agent is exploring an unfamiliar codebase to understand how authentication works. It has access to Grep, Glob, Read, and an MCP server exposing a database schema resource at `@postgres:schema://auth_tables`. What is the most effective exploration strategy?",
      "options": [
        "Use Grep to find entry points (e.g., 'handleAuth', 'authenticate'), then Read to follow imports and trace flows incrementally; reference @postgres:schema://auth_tables for the data model",
        "Read every file in the src/ directory sequentially to build complete understanding before acting",
        "Use Glob to list all files, then Read each one to look for authentication-related code",
        "Query the MCP database tool to list all tables and infer the auth architecture from the schema alone"
      ],
      "answer": 0,
      "explanation": "Incremental codebase understanding: start with Grep to find entry points, then Read to follow imports and trace flows. MCP Resources expose catalogs directly (schema) without exploratory tool calls, complementing the code exploration.",
      "distractorRationale": [
        "correct",
        "Over-provisioning context: reading every file upfront wastes context budget and buries relevant information. The incremental approach (Grep → Read → follow imports) is explicitly recommended.",
        "Inefficient: Glob finds files by name but tells you nothing about content. Blindly reading all results is the same anti-pattern as reading everything upfront.",
        "Incomplete: the schema provides the data model but not the code architecture (middleware, routes, handlers). A DB schema alone can't explain authentication flow."
      ],
      "ref": "Domain 2 §2.5 (incremental codebase understanding: Grep → Read → follow imports), §2.4 (MCP Resources reduce exploratory calls)"
    },
    {
      "id": "D2-017",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "tool_choice_any_vs_auto",
      "cluster": "",
      "stem": "The support agent should always perform a tool action when a customer message arrives — never respond with plain text without first consulting a tool. However, the specific tool needed varies by context. Which tool_choice setting achieves this?",
      "options": [
        "Set tool_choice to {\"type\":\"auto\"} with a system prompt instruction 'you must always use a tool'",
        "Set tool_choice to {\"type\":\"none\"} and handle tool invocation in application code",
        "Set tool_choice to {\"type\":\"any\"} — guarantees a tool call without specifying which one",
        "Set tool_choice to {\"type\":\"tool\",\"name\":\"get_customer\"} to ensure at least one tool runs"
      ],
      "answer": 2,
      "explanation": "tool_choice 'any' guarantees Claude will call one of the available tools (prefills the assistant turn to force a tool call) without dictating which one. 'auto' allows text-only responses. Forcing a specific tool is wrong when the needed tool varies.",
      "distractorRationale": [
        "Probabilistic control: 'auto' lets Claude decide whether to call a tool at all — it may respond with text only, violating the requirement. System-prompt instructions have non-zero failure rate.",
        "tool_choice 'none' prevents all tool use entirely — the opposite of the requirement.",
        "correct",
        "Forcing a specific tool (get_customer) is wrong when the needed tool varies by context — sometimes lookup_order or escalate_to_human is appropriate first."
      ],
      "ref": "Domain 2 §2.3 (tool_choice: any guarantees a call), confusable-pairs 'tool_choice: auto vs any'"
    },
    {
      "id": "D2-018",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "tool_choice_extended_thinking_incompatibility",
      "cluster": "",
      "stem": "The research coordinator uses extended thinking to reason through complex decomposition decisions. A developer sets tool_choice to {\"type\":\"any\"} to guarantee the coordinator always invokes a delegation tool. The API returns an error. Why?",
      "options": [
        "The 'any' value is deprecated and has been replaced by 'required' in the current API",
        "With extended thinking enabled, only tool_choice 'auto' and 'none' are supported — 'any' and forced tool both error",
        "Extended thinking adds a thinking block that conflicts with the tool_use prefill mechanism",
        "Extended thinking requires tool_choice 'none' because the model cannot use tools while thinking"
      ],
      "answer": 1,
      "explanation": "This is an explicit API constraint: with extended thinking, only 'auto' and 'none' are supported. 'any' and {type:'tool',name:...} both error because they use a prefill mechanism incompatible with the thinking block.",
      "distractorRationale": [
        "Non-existent feature: 'required' is not a valid tool_choice type in the Anthropic API. The valid values are auto, any, tool, and none.",
        "correct",
        "Close but imprecise: while the prefill conflict is the underlying reason, option A states the actual constraint the developer needs to know. Option D frames it as a vague 'conflict' without stating the clear rule.",
        "Incorrect: extended thinking works fine with tools under 'auto' — the model can think and then call tools. Only 'any'/'tool' forcing is blocked."
      ],
      "ref": "Domain 2 §2.3 (tool_choice: with extended thinking, only auto and none supported; any/tool error)"
    },
    {
      "id": "D2-019",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "tool_choice_cache_invalidation",
      "cluster": "",
      "stem": "A data extraction pipeline uses prompt caching to reduce costs. The pipeline first forces tool_choice {\"type\":\"tool\",\"name\":\"extract_metadata\"}, then switches to {\"type\":\"auto\"} for subsequent turns. A developer notices the cached messages portion is being invalidated on the second turn despite identical message content. What explains this?",
      "options": [
        "Changing tool_choice between turns invalidates the cached messages portion — the cached tool definitions and system prompt stay cached, but messages do not",
        "The tool_use prefill from the first forced call corrupts the cache key for subsequent turns",
        "Prompt caching only works with tool_choice 'auto' — other values disable caching globally",
        "Prompt caching is incompatible with tool_choice entirely and silently falls back to uncached"
      ],
      "answer": 0,
      "explanation": "Changing tool_choice invalidates the cached messages portion. The cached tool definitions and system prompt remain cached, but the messages portion must be reprocessed. This is a known cost consideration for pipelines that switch tool_choice between turns.",
      "distractorRationale": [
        "correct",
        "Over-specific: the prefill doesn't 'corrupt' anything — the cache key simply changes when tool_choice changes, which is standard cache-key behavior.",
        "Incorrect: caching works with all tool_choice values. The invalidation occurs only when you change the value between turns.",
        "Incorrect: prompt caching works with tool_choice. The issue is specifically about changing tool_choice between turns invalidating the messages cache."
      ],
      "ref": "Domain 2 §2.3 (changing tool_choice invalidates cached messages portion)"
    },
    {
      "id": "D2-020",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "consolidation_pattern_action_enum",
      "cluster": "",
      "stem": "A support system has five separate tools for the same customer record: create_customer, update_customer, get_customer, delete_customer, and archive_customer. The agent frequently misroutes between update and archive. What is the recommended consolidation pattern?",
      "options": [
        "Improve the descriptions of update_customer and archive_customer to differentiate them better",
        "Remove archive_customer and add archiving logic to delete_customer with a soft_delete boolean",
        "Split archive_customer into deactivate_customer and soft_delete_customer for clarity",
        "Replace all five with a single manage_customer tool that takes an action enum parameter (create/update/get/delete/archive) with clear per-action descriptions"
      ],
      "answer": 3,
      "explanation": "When you have many near-identical action tools on one resource, consolidate into one tool with an action enum. This reduces selection ambiguity because the agent picks one tool and specifies the action, rather than choosing among 5 similar-sounding tools.",
      "distractorRationale": [
        "Improving descriptions is the fix when a tool is too brief — but here the issue is structural: 5 tools on the same resource create inherent selection ambiguity even with good descriptions.",
        "Combining two different operations (delete + archive) into one with a boolean makes delete_customer's semantics confusing and doesn't reduce the overall tool count meaningfully.",
        "Splitting makes the problem worse — you'd have 6 tools instead of 5. Split is for fuzzy generic tools, not already-specific action tools.",
        "correct"
      ],
      "ref": "Domain 2 §2.1 (consolidate near-duplicate action tools on one resource → one tool + action enum), confusable-pairs 'Split vs consolidate'"
    },
    {
      "id": "D2-021",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "namespacing_tools",
      "cluster": "",
      "stem": "The research system integrates with GitHub, Slack, and Jira, each exposing a 'search' tool. The agent confuses `search` (GitHub issues) with `search` (Slack messages) and `search` (Jira tickets). What naming strategy prevents this?",
      "options": [
        "Namespace by service: github_search_issues, slack_search_messages, jira_search_tickets — each with service-specific descriptions",
        "Number them: search_1, search_2, search_3 with descriptions indicating which is which",
        "Keep the same name 'search' but differentiate only through descriptions",
        "Create a single unified_search tool that routes internally based on a source parameter"
      ],
      "answer": 0,
      "explanation": "Namespacing by service/resource (github_list_prs, slack_send_message) eliminates overlap at the name level. Combined with service-specific descriptions, the agent can distinguish tools by both name and purpose.",
      "distractorRationale": [
        "correct",
        "Opaque naming: search_1/2/3 are meaningless — the agent can't infer purpose from a number. Names should communicate function.",
        "Tool names must be unique (API constraint), so you can't have three tools all named 'search'. Even if you could, identical names with only description differences maximizes confusion.",
        "Over-engineering: a unified search tool pushes routing complexity inside the tool and removes the agent's ability to express intent through tool choice. It also makes error handling ambiguous."
      ],
      "ref": "Domain 2 §2.1 (namespacing: prefix by service or resource — github_list_prs, slack_send_message)"
    },
    {
      "id": "D2-022",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "hard",
      "concept": "protocol_error_vs_execution_error",
      "cluster": "",
      "stem": "A Claude-powered support agent calls a tool named `check_warranty_status`. The MCP server does not recognize this tool name. What error mechanism does MCP use to report this, and how does it differ from a business-rule rejection?",
      "options": [
        "Unknown tool → JSON-RPC protocol error (error object with code -32602); business rejection → normal result with isError:true in the result body. Protocol errors are for transport/client layer; execution errors feed back to the model.",
        "Unknown tool → HTTP 404 response; business rejection → HTTP 200 with error payload in the body",
        "Unknown tool → isError:true with errorCategory 'validation'; business rejection → isError:true with errorCategory 'business'",
        "Both use isError:true in the result — the difference is the errorCategory field (protocol vs business)"
      ],
      "answer": 0,
      "explanation": "MCP has two distinct error channels: protocol errors (JSON-RPC error object for unknown tool/invalid args/server errors) and execution errors (normal successful JSON-RPC result with isError:true). The critical difference is that execution errors are fed back to the model for recovery; protocol errors are for the client layer.",
      "distractorRationale": [
        "correct",
        "MCP uses JSON-RPC over the transport, not raw HTTP status codes. The distinction is JSON-RPC error vs JSON-RPC result with isError, not HTTP 404 vs 200.",
        "Incorrect: isError:true is exclusively for execution errors. An unknown tool never reaches execution — it's caught at the protocol level with a JSON-RPC error code.",
        "Incorrect: protocol errors use the JSON-RPC error object, NOT isError:true. They are fundamentally different channels — not the same mechanism with different categories."
      ],
      "ref": "Domain 2 §2.2 (MCP's two error mechanisms: protocol JSON-RPC error vs execution isError:true), confusable-pairs 'isError:true vs JSON-RPC error'"
    },
    {
      "id": "D2-023",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "permission_error_handling",
      "cluster": "",
      "stem": "The support agent calls `process_refund` but the MCP tool returns: `{\"errorCategory\":\"permission\",\"isRetryable\":false,\"message\":\"Agent role lacks refund_processor scope. Escalate to supervisor or request elevated access.\"}`. What should the agent do?",
      "options": [
        "Retry with different parameters that might bypass the permission check",
        "Switch to a different tool that can process the refund without the required scope",
        "Do not retry — escalate to a human supervisor or request the needed permission, as indicated by the error message",
        "Retry after a backoff period in case the permission service is temporarily unavailable"
      ],
      "answer": 2,
      "explanation": "Permission errors are not retryable — the agent lacks authorization and retrying won't change that. The correct action is to escalate or obtain access, as the structured error message explicitly states.",
      "distractorRationale": [
        "Security violation: attempting to bypass permission checks with different parameters is both futile (permissions are role-based, not parameter-based) and a security anti-pattern.",
        "Circumvention: using a different tool to bypass access controls violates least-privilege principles and likely doesn't exist.",
        "correct",
        "Incorrect categorization: this is a permission error (isRetryable:false), not a transient error. The permission service responded correctly — the agent simply lacks the scope. Backoff+retry is for transient failures."
      ],
      "ref": "Domain 2 §2.2 (permission errors: not authorized → escalate/obtain access, do not retry)"
    },
    {
      "id": "D2-024",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "validation_error_fix_input_retry",
      "cluster": "",
      "stem": "An extraction agent calls a date-parsing tool with input `{\"date\": \"June 5th 2024\"}`. The tool returns: `{\"errorCategory\":\"validation\",\"isRetryable\":true,\"message\":\"Invalid date format. Expected ISO-8601 (YYYY-MM-DD). Received: 'June 5th 2024'. Reformat and retry.\"}`. What is the correct agent behavior?",
      "options": [
        "Skip this field and mark it as null since the source format is incompatible",
        "Propagate the error to the coordinator since the tool cannot parse natural-language dates",
        "Retry with the same input after a backoff period in case the parser improves",
        "Reformat the input to ISO-8601 (2024-06-05) and retry the same tool — validation errors are retryable after fixing the input"
      ],
      "answer": 3,
      "explanation": "Validation errors are retryable after fixing the input. The structured error message tells the agent exactly what format is expected and what was wrong. The agent should reformat and retry — this is local recovery at its best.",
      "distractorRationale": [
        "Silent suppression: the data exists and is parseable — marking it null loses valid information. The agent can fix the format.",
        "Premature escalation: the error is clearly recoverable locally — the agent knows the expected format and can transform the input. Propagating wastes coordinator attention on a trivially fixable issue.",
        "Misunderstanding: retrying with identical input won't help — validation errors require fixing the input, not waiting. The parser won't 'improve' between retries.",
        "correct"
      ],
      "ref": "Domain 2 §2.2 (validation errors: fix input then retry), confusable-pairs 'Transient vs business error' (validation is a third category)"
    },
    {
      "id": "D2-025",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "high_signal_responses_semantic_ids",
      "cluster": "",
      "stem": "The research system's search tool returns results including internal database UUIDs like `a3f7b2c1-4d5e-6f7a-8b9c-0d1e2f3a4b5c`. The synthesis subagent struggles to reference these results meaningfully in its report. What change to the tool's response format would improve agent usability?",
      "options": [
        "Add a separate lookup_uuid tool the agent can call to resolve each UUID to a human-readable name",
        "Return the UUIDs but add a description field next to each one explaining what it represents",
        "Return semantic, stable identifiers (readable slugs or names like 'climate-change-2024-hansen') instead of opaque UUIDs, and include only high-signal fields relevant to the agent's task",
        "Return shorter UUIDs (first 8 characters) to reduce token usage"
      ],
      "answer": 2,
      "explanation": "Anthropic guidance: 'Return semantic, stable identifiers (slugs, readable names) rather than opaque UUIDs.' High-signal responses give the agent usable information directly, reducing follow-up calls and improving output quality.",
      "distractorRationale": [
        "Over-engineering: adding a lookup tool increases turns and context usage. The fix is to return usable identifiers directly — not to add another tool to compensate for bad response design.",
        "Partial fix: adding descriptions alongside UUIDs still forces the agent to carry opaque identifiers through its reasoning. Replacing them with semantic IDs is cleaner.",
        "correct",
        "Truncated UUIDs are still opaque and now potentially non-unique — this solves nothing about usability and creates collision risk."
      ],
      "ref": "Domain 2 §2.1 (high-signal responses: semantic stable identifiers, not opaque UUIDs; pagination/filtering/truncation)"
    },
    {
      "id": "D2-026",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "mcp_resources_vs_tools",
      "cluster": "",
      "stem": "A developer's MCP server exposes both a `query_database` tool and a `@postgres:schema://users` resource. The agent needs to understand the users table structure before writing a query. Which should it use and why?",
      "options": [
        "Use both: read the resource first, then call the tool to verify — redundancy ensures accuracy",
        "Call query_database with 'DESCRIBE users' — tools are always more reliable than resources for getting schema information",
        "Read the @postgres:schema://users resource directly — resources expose readable data/context without executing actions, saving turns compared to exploratory tool calls",
        "Use Grep to search local migration files for the schema definition instead of either MCP option"
      ],
      "answer": 2,
      "explanation": "MCP Resources expose content catalogs (schemas, issue summaries, doc hierarchies) that Claude can read directly, skipping the list→read→list loop of exploratory tool calls. Resources are for readable data/context; tools are for executable actions.",
      "distractorRationale": [
        "Over-engineering: redundant calls waste turns and context. The resource is authoritative for schema information — verification adds no value here.",
        "Incorrect priority: resources are specifically designed for this use case — providing context without execution. A DESCRIBE query uses a tool call turn unnecessarily when the resource provides the same information directly.",
        "correct",
        "Ignores available MCP capabilities: local migration files may be outdated or incomplete. The MCP resource reflects the live schema directly."
      ],
      "ref": "Domain 2 §2.4 (MCP Resources = readable data/context via resources/read; Tools = executable actions via tools/call), confusable-pairs 'MCP resource vs MCP tool'"
    },
    {
      "id": "D2-027",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "easy",
      "concept": "mcp_transport_types",
      "cluster": "",
      "stem": "A team is configuring an MCP server in `.mcp.json`. The server is a local Node.js process that communicates via stdin/stdout. Which transport type and configuration fields are correct?",
      "options": [
        "type: \"local\" with a path field pointing to the Node.js script",
        "type: \"stdio\" with command and args fields specifying the Node.js executable and script path",
        "type: \"sse\" with a url field and event-stream headers",
        "type: \"http\" with a url field pointing to localhost"
      ],
      "answer": 1,
      "explanation": "stdio transport is for local processes that communicate via stdin/stdout. It uses 'command' (the executable) and 'args' (arguments) fields, plus optional 'env' for environment variables.",
      "distractorRationale": [
        "Non-existent: there is no 'local' transport type or 'path' field. The correct type for local processes is 'stdio'.",
        "correct",
        "sse (Server-Sent Events) is a legacy remote transport — not for local process communication.",
        "http transport is for remote servers accessed via URL — not local stdin/stdout processes."
      ],
      "ref": "Domain 2 §2.4 (transports: stdio = local process with command+args; http = remote with url+headers; sse = legacy remote)"
    },
    {
      "id": "D2-028",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "scope_precedence",
      "cluster": "",
      "stem": "A developer has an MCP server named 'github' configured at three levels: in `.mcp.json` (project scope) pointing to the team's GitHub Enterprise instance, in `~/.claude.json` under the project path (local scope) pointing to their personal fork, and in `~/.claude.json` globally (user scope) pointing to public GitHub. Which configuration takes effect?",
      "options": [
        "The user scope (~/.claude.json global) — user preferences override project defaults",
        "The project scope (.mcp.json) — committed project config always wins over personal settings",
        "The local scope (~/.claude.json under the project path) — precedence is local > project > user when names collide",
        "All three are loaded simultaneously and the agent can access all three GitHub instances"
      ],
      "answer": 2,
      "explanation": "When MCP server names collide across scopes, precedence is local > project > user (highest to lowest). The local scope override lets developers point to their own fork without modifying team-shared .mcp.json.",
      "distractorRationale": [
        "Incorrect precedence: user scope has the lowest priority — it's overridden by both local and project when names collide.",
        "Incorrect precedence: project scope (.mcp.json) is in the middle — it's overridden by local scope. Project scope only wins over user scope.",
        "correct",
        "Incorrect: same-named servers don't coexist — name collision triggers precedence resolution, not multi-loading. Only one 'github' server is active."
      ],
      "ref": "Domain 2 §2.4 (scope precedence: local > project > user when names collide)"
    },
    {
      "id": "D2-029",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "constrained_alternative_tool",
      "cluster": "",
      "stem": "The research system's analysis subagent has access to a `fetch_url` tool. It's been observed fetching arbitrary websites including social media and untrusted domains, contaminating research reports with unreliable sources. What is the recommended architectural fix?",
      "options": [
        "Replace fetch_url with a constrained load_document tool that validates URLs against an allowlist of approved document sources",
        "Remove fetch_url entirely and require all sources to be pre-loaded before analysis begins",
        "Implement URL filtering middleware that blocks requests to non-approved domains",
        "Add a system prompt instruction: 'Only fetch URLs from trusted academic sources'"
      ],
      "answer": 0,
      "explanation": "Replacing a broad generic tool with a constrained alternative (fetch_url → load_document that validates document URLs) is the recommended remedy when an agent misuses a powerful tool. The constraint is built into the tool interface itself.",
      "distractorRationale": [
        "correct",
        "Over-restriction: removing fetch capability entirely prevents legitimate runtime source discovery. The fix is constraining scope, not eliminating capability.",
        "Over-engineering: middleware adds infrastructure complexity. The simpler fix is constraining the tool's interface directly — the validation happens at the tool level, not as a separate layer.",
        "Probabilistic control: system-prompt instructions have non-zero failure rate. When the requirement is reliability-critical (source quality), use a deterministic mechanism built into the tool."
      ],
      "ref": "Domain 2 §2.3 (replacing broad generic tool with constrained alternative: fetch_url → load_document), exam-strategy principle 4"
    },
    {
      "id": "D2-030",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "input_examples_complex_inputs",
      "cluster": "",
      "stem": "An extraction tool accepts a complex nested input schema with specific date formats, nested arrays of tagged entities, and conditional required fields. Despite a detailed description, the agent frequently malforms the input. What feature should be added to the tool definition?",
      "options": [
        "Add input_examples — an array of schema-valid example inputs that demonstrate the expected structure for complex/nested/format-sensitive cases",
        "Switch to tool_choice forced mode so the agent is forced to match the schema exactly",
        "Simplify the schema by flattening all nested structures into top-level fields",
        "Add a pre-validation tool the agent must call before the extraction tool to check its input"
      ],
      "answer": 0,
      "explanation": "input_examples provides schema-valid example inputs that demonstrate expected structure — specifically recommended for complex/nested/format-sensitive inputs where descriptions alone are insufficient to communicate the expected shape.",
      "distractorRationale": [
        "correct",
        "Misunderstanding: tool_choice forces WHICH tool is called, not HOW the input is formatted. The schema already defines structure — the issue is the agent not understanding the expected shape.",
        "Destructive simplification: flattening may lose semantic meaning of nested structures and doesn't address the core issue (the agent needs to see what correct input looks like).",
        "Over-engineering: a pre-validation tool adds a turn and doesn't help the agent form correct input in the first place. Examples teach the correct shape proactively."
      ],
      "ref": "Domain 2 §2.1 (input_examples: array of schema-valid examples, best for complex/nested/format-sensitive inputs)"
    },
    {
      "id": "D2-031",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "easy",
      "concept": "tool_name_regex_constraint",
      "cluster": "",
      "stem": "A CI system registers an MCP tool named `run code analysis (v2)`. The registration fails. What constraint does the tool name violate?",
      "options": [
        "Tool names must be lowercase only — uppercase letters are not permitted",
        "Tool names must match ^[a-zA-Z0-9_-]{1,64}$ — spaces and parentheses are not allowed",
        "Tool names must be at most 32 characters — the name exceeds the length limit",
        "Tool names cannot contain version numbers — the (v2) suffix is invalid"
      ],
      "answer": 1,
      "explanation": "Tool names must match the regex ^[a-zA-Z0-9_-]{1,64}$ — only alphanumeric characters, underscores, and hyphens are allowed, with a maximum length of 64 characters. Spaces and parentheses violate this constraint.",
      "distractorRationale": [
        "Incorrect: uppercase letters ARE allowed — the regex includes A-Z. The issue is spaces and parentheses.",
        "correct",
        "Incorrect: the limit is 64 characters, not 32. And 'run code analysis (v2)' is only 23 characters — length isn't the issue here.",
        "Incorrect: version numbers (digits) are allowed. The characters '(' ')' and space are the violations, not the '2'."
      ],
      "ref": "Domain 2 §2.1 (tool name must match ^[a-zA-Z0-9_-]{1,64}$)"
    },
    {
      "id": "D2-032",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "write_requires_prior_read",
      "cluster": "",
      "stem": "An agent is tasked with creating a new configuration file. It calls Write to create `config.yaml` with the desired content. This succeeds. Later, it needs to update an existing `database.yaml` file. It calls Write directly with the full new content without first calling Read. What is wrong with this approach?",
      "options": [
        "Write always appends rather than overwrites, so the file will have duplicate content",
        "Nothing is wrong — Write works identically for new and existing files without prerequisites",
        "Write on an existing file requires having Read it first — the agent must Read database.yaml before overwriting to ensure it has the current content and doesn't lose existing settings",
        "Write cannot modify existing files — only Edit can change existing file content"
      ],
      "answer": 2,
      "explanation": "Write for existing files requires a prior Read. This ensures the agent has seen the current content before overwriting — preventing blind overwrites that lose existing configuration. Creating a new file doesn't require a prior Read.",
      "distractorRationale": [
        "Incorrect: Write performs a full overwrite, not an append. There is no append mode — Write replaces the entire file content.",
        "Incorrect: Write has different prerequisites for new vs existing files. New files need no prior Read; existing files do. This is a safety mechanism.",
        "correct",
        "Incorrect: Write CAN modify existing files (full overwrite). Edit is for targeted changes via string replacement. Both modify existing files, with different use cases."
      ],
      "ref": "Domain 2 §2.5 (Write: must have Read an existing file first; no append/merge)"
    },
    {
      "id": "D2-033",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "community_server_preference",
      "cluster": "",
      "stem": "A team needs to integrate Claude Code with their GitHub repository for PR management. A senior engineer proposes building a custom MCP server that wraps the GitHub API with team-specific logic for PR labeling. What is the recommended approach?",
      "options": [
        "Use the community server but fork it and modify internally to add the labeling logic",
        "Skip MCP entirely and use Bash tools to call the GitHub CLI (gh) directly",
        "Start with the maintained official/community GitHub MCP server for standard operations; build a custom server only for the team-specific PR labeling workflow that the community server doesn't cover",
        "Build the entire custom MCP server from scratch to ensure full control over all GitHub interactions"
      ],
      "answer": 2,
      "explanation": "Prefer maintained community/official MCP servers for standard integrations — reserve custom servers for team-specific workflows. This reduces maintenance burden while still covering unique needs.",
      "distractorRationale": [
        "Forking a community server creates a maintenance burden (diverges from upstream updates) and may violate licensing. The recommended pattern is to use the community server AS-IS plus a separate custom server for team-specific additions.",
        "Under-utilizing available tools: Bash+gh CLI works but loses the benefits of MCP (tool discovery, structured I/O, error handling patterns). MCP servers are the recommended integration mechanism.",
        "correct",
        "Over-engineering: building from scratch for standard GitHub operations duplicates work already done by the maintained community server and creates ongoing maintenance burden."
      ],
      "ref": "Domain 2 §2.4 (prefer maintained community/official MCP servers over building your own for standard integrations; reserve custom for team-specific)"
    },
    {
      "id": "D2-034",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "access_failure_vs_empty_result",
      "cluster": "",
      "stem": "The research system's search subagent queries an academic database for papers on quantum computing published in 2024. The database returns zero results. Separately, the same subagent queries a different database that is currently experiencing an outage and gets a connection timeout. How should these two situations be reported differently?",
      "options": [
        "Both should return isError:false — one with empty array, one with a status field indicating the timeout",
        "Both should return isError:true — one with 'no results' message, one with 'timeout' message",
        "Zero papers → isError:true with 'no_results' category. Timeout → JSON-RPC protocol error since the server is unreachable.",
        "Zero papers found → isError:false with an empty array (valid answer: nothing matches). Connection timeout → isError:true with errorCategory 'transient' and isRetryable:true (access failure, not absence of data)."
      ],
      "answer": 3,
      "explanation": "An empty result because nothing matches is a valid successful response (isError:false). An access failure (timeout/outage) is an error (isError:true, transient, retryable). Conflating them makes the agent treat an outage as 'nothing found' — a critical distinction.",
      "distractorRationale": [
        "Incorrect: a timeout IS an error. Reporting it as isError:false with a status field hides the failure from the agent's error-handling logic and conflates success with failure.",
        "Incorrect: zero results is NOT an error — it's a valid answer. Marking it isError:true would trigger unnecessary retry/escalation logic for a legitimate 'nothing found' response.",
        "Double incorrect: zero results isn't an error at all (no isError:true). And timeouts are execution-level failures (isError:true in result), not protocol errors — the server was reached but couldn't complete the request.",
        "correct"
      ],
      "ref": "Domain 2 §2.2 (access failure ≠ valid empty result; empty list = success isError:false; outage = isError:true transient), confusable-pairs 'Empty result vs access failure'"
    },
    {
      "id": "D2-035",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "claude_mcp_add_cli",
      "cluster": "",
      "stem": "A developer wants to add a personal experimental MCP server running locally via HTTP at `http://localhost:3000/mcp`. It should only be visible to them, not committed to the repo. Which command is correct?",
      "options": [
        "claude mcp add --transport stdio my-experiment --scope local http://localhost:3000/mcp",
        "claude mcp add --transport http my-experiment http://localhost:3000/mcp",
        "claude mcp add --transport http my-experiment --scope project http://localhost:3000/mcp",
        "claude mcp add --transport http my-experiment --scope local http://localhost:3000/mcp"
      ],
      "answer": 3,
      "explanation": "The command uses --transport http for an HTTP server, --scope local for personal/non-shared config (stored in ~/.claude.json under the project path), the server name, and the URL.",
      "distractorRationale": [
        "Wrong transport: stdio is for local processes communicating via stdin/stdout, not HTTP servers. An HTTP endpoint needs --transport http.",
        "Missing scope: without --scope, the default is 'local' so this would technically work, but the question asks which is correct given the explicit requirement. More importantly, the exam tests that you know the scope options exist.",
        "Wrong scope: --scope project writes to .mcp.json which IS committed to the repo — violates the 'not committed' requirement.",
        "correct"
      ],
      "ref": "Domain 2 §2.4 (claude mcp add --transport http|stdio --scope local|project|user)"
    },
    {
      "id": "D2-036",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "tool_discovery_at_connection",
      "cluster": "",
      "stem": "The research system connects to three MCP servers at startup: a web-search server (5 tools), a database server (3 tools), and a citation server (4 tools). A developer asks: 'When does the agent learn about all 12 tools?' What is the correct answer?",
      "options": [
        "Tools are loaded one server at a time in connection order — later servers' tools override earlier ones with the same name",
        "Tools from all connected servers are discovered at connection time via tools/list and are available simultaneously — the agent sees all 12 tools as soon as connections are established",
        "The agent must explicitly call a discover_tools action on each server before their tools become available",
        "Tools are discovered lazily — the agent only learns about a server's tools when it first attempts to call one"
      ],
      "answer": 1,
      "explanation": "Tools from all connected MCP servers are discovered at connection time (via the tools/list protocol method) and are available simultaneously to the agent. This is automatic — no manual discovery step is needed.",
      "distractorRationale": [
        "Partially wrong: while same-name servers follow precedence rules (local > project > user), this describes server-level override, not tool-level. Tools from different servers with different names all coexist simultaneously.",
        "correct",
        "Non-existent: there is no discover_tools action the agent must call. Discovery is automatic via the MCP protocol at connection establishment.",
        "Incorrect: tool discovery is eager, not lazy. The tools/list call happens at connection time, providing the full catalog immediately."
      ],
      "ref": "Domain 2 §2.4 (tools from all connected servers are discovered at connection time via tools/list and available simultaneously)"
    },
    {
      "id": "D2-037",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "tracing_function_usage_pattern",
      "cluster": "",
      "stem": "An agent needs to understand how the `validateInput` function is used across a large codebase where it's re-exported through several wrapper modules. What is the correct exploration strategy?",
      "options": [
        "Use Glob to find all files importing from the validation module and Read each one",
        "First identify all exported names from the module that defines validateInput, then use Grep to search for each name across the codebase to trace usage through wrapper re-exports",
        "Read the validateInput source file and rely on its JSDoc @see references to find consumers",
        "Use Bash with 'grep -r validateInput' since built-in Grep cannot follow re-exports"
      ],
      "answer": 1,
      "explanation": "To trace function usage across wrapper modules: first identify all exported names (the function may be re-exported under different names), then search for each name across the codebase. This handles aliasing and re-export patterns that a simple name search would miss.",
      "distractorRationale": [
        "Incomplete: Glob finds files by name pattern, not by import content. And even if you found importing files, you'd miss transitive re-exports through wrappers.",
        "correct",
        "Unreliable: JSDoc references are optional and often incomplete/outdated. They don't capture all actual usage, especially through wrapper modules.",
        "Wrong tool preference: built-in Grep CAN handle this — it searches file contents with regex. Bash grep should not be used when the dedicated Grep tool is available."
      ],
      "ref": "Domain 2 §2.5 (to trace function usage across wrapper modules: first identify all exported names, then search for each name across the codebase)"
    },
    {
      "id": "D2-038",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "hard",
      "concept": "tool_choice_any_suppresses_text",
      "cluster": "",
      "stem": "A developer wants the support agent to both explain its reasoning to the customer AND call the lookup_order tool in the same turn. They set tool_choice to {\"type\":\"any\"}. The agent calls lookup_order but never produces the explanatory text. Why, and what is the fix?",
      "options": [
        "The tool's response_format is set to 'concise' which suppresses the explanation — change it to 'detailed'",
        "Tool calls and text responses are mutually exclusive in the Messages API — the agent must use two separate turns",
        "With 'any' or forced tool, the API prefills the assistant turn to force a tool call, suppressing natural-language text before the tool_use block. Fix: use tool_choice 'auto' with a user-message instruction to call lookup_order.",
        "The 'any' setting has a bug that drops text content — file an API issue and use 'auto' as a workaround"
      ],
      "answer": 2,
      "explanation": "This is documented behavior: with 'any' or forced tool_choice, the API prefills the assistant turn to guarantee a tool call, which means Claude won't emit natural-language text before the tool_use block. If you want commentary AND a specific tool, use 'auto' plus an instruction.",
      "distractorRationale": [
        "Non-existent: there is no response_format setting on tool definitions that suppresses explanations. The issue is the tool_choice prefill mechanism.",
        "Incorrect: tool calls and text are NOT mutually exclusive under 'auto'. Claude can produce text followed by a tool_use block in the same turn. The restriction is specific to 'any'/'tool' prefill behavior.",
        "correct",
        "Not a bug: this is intentional, documented behavior. The prefill mechanism is how 'any' guarantees a tool call — suppressing pre-text is the trade-off."
      ],
      "ref": "Domain 2 §2.3 (with any/tool, API prefills assistant turn → won't emit natural-language text before tool_use block; use auto + instruction for both)"
    },
    {
      "id": "D3-001",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "easy",
      "concept": "user-level-claude-md-scope",
      "cluster": "",
      "stem": "A developer notices that their personal coding preferences (2-space indentation, dark theme comments) are not loading when they open Claude Code in a new project. They have these preferences in ~/.claude/CLAUDE.md. A teammate on the same project reports they DO NOT see these preferences. What explains this behavior?",
      "options": [
        "The file must be renamed to ~/.claude/CLAUDE.local.md to activate personal preferences",
        "User-level CLAUDE.md requires an @import from the project CLAUDE.md to take effect",
        "~/.claude/CLAUDE.md is project-level and should be committed to the repository for teammates to receive it",
        "~/.claude/CLAUDE.md is user-level and not version-controlled — it loads only for that user across all projects"
      ],
      "answer": 3,
      "explanation": "~/.claude/CLAUDE.md is the user-level configuration — it loads for that user across all projects but is NOT version-controlled or shared. Teammates never see it. For team-wide standards, use project-level .claude/CLAUDE.md (committed to VCS).",
      "distractorRationale": [
        "C invents a requirement — CLAUDE.local.md is a separate gitignored per-project file, not a rename of user config",
        "D is false — user-level CLAUDE.md loads automatically at session start without any import",
        "B confuses user-level with project-level scope — ~/.claude/CLAUDE.md is explicitly personal, not for VCS",
        "correct"
      ],
      "ref": "Domain 3 §3.1 — CLAUDE.md hierarchy; confusable-pairs: Project CLAUDE.md vs user ~/.claude/CLAUDE.md"
    },
    {
      "id": "D3-002",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "path-scoped-rules-glob-consolidation",
      "cluster": "",
      "stem": "A team has a large monorepo with testing conventions that apply to all test files regardless of directory (e.g., files matching **/*.test.tsx across src/, lib/, and packages/). They currently maintain a separate CLAUDE.md in each directory containing tests. What is the most effective way to consolidate this?",
      "options": [
        "Use @import in the root CLAUDE.md to reference all the per-directory CLAUDE.md files",
        "Move all testing conventions into the root CLAUDE.md so they load for every session",
        "Create a skill at .claude/skills/testing/SKILL.md that auto-loads testing rules",
        "Create a single .claude/rules/testing.md with a paths: [\"**/*.test.tsx\"] frontmatter field"
      ],
      "answer": 3,
      "explanation": "A .claude/rules/ file with a paths: glob like **/*.test.tsx loads only when Claude touches matching files, spans multiple directories with a single file, and saves tokens by lazy-loading. This is the exact use case glob rules are designed for.",
      "distractorRationale": [
        "B uses @import which does NOT save tokens — imports expand at launch, adding everything to context regardless of relevance",
        "C loads testing conventions even when no test files are involved, wasting context tokens on every session",
        "D misuses skills — skills are for on-demand task workflows invoked explicitly, not always-applicable conventions tied to file types",
        "correct"
      ],
      "ref": "Domain 3 §3.2 — .claude/rules/ path-scoped; confusable-pairs: .claude/rules/ glob vs per-directory CLAUDE.md"
    },
    {
      "id": "D3-003",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "dash-p-non-interactive-ci",
      "cluster": "",
      "stem": "A CI pipeline runs Claude Code to analyze pull requests for security issues, but the pipeline hangs indefinitely waiting for input. The current command is: claude \"Analyze this PR for security vulnerabilities\". What is the correct fix?",
      "options": [
        "Redirect stdin from /dev/null: claude \"Analyze...\" < /dev/null",
        "Add the -p flag: claude -p \"Analyze this PR for security vulnerabilities\"",
        "Add the --batch flag: claude --batch \"Analyze this PR for security vulnerabilities\"",
        "Set the environment variable CLAUDE_HEADLESS=true before running the command"
      ],
      "answer": 1,
      "explanation": "The -p (--print) flag puts Claude Code in non-interactive mode — it reads the prompt, prints results to stdout, and exits without waiting for user input. This is exactly what CI pipelines require.",
      "distractorRationale": [
        "C is a Unix workaround that doesn't properly address Claude Code's command syntax — not the designed solution",
        "correct",
        "D cites a non-existent flag (--batch doesn't exist in Claude Code) — another 'non-existent feature' distractor",
        "B cites a non-existent environment variable (CLAUDE_HEADLESS doesn't exist) — this is the 'non-existent feature' archetype"
      ],
      "ref": "Domain 3 §3.6, Sample Q10; exam-strategy: non-existent feature archetype"
    },
    {
      "id": "D3-004",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "hard",
      "concept": "plan-mode-before-multi-file-changes",
      "cluster": "",
      "stem": "A senior engineer wants to restructure a monolithic Express.js application into 5 microservices. The work involves dozens of files, service-boundary decisions, shared-library extraction, and choosing between REST vs gRPC for inter-service communication. What is the recommended first step in Claude Code?",
      "options": [
        "Write a detailed CLAUDE.md with the target architecture so Claude follows it during direct execution",
        "Create a skill with context: fork to brainstorm the architecture in an isolated subagent",
        "Start with direct execution on the simplest service extraction to build momentum",
        "Enter plan mode to research the codebase and propose an architecture before making any edits"
      ],
      "answer": 3,
      "explanation": "Plan mode is designed for exactly this: multi-file changes with multiple valid approaches and architectural decisions. It lets Claude research and propose a plan (read-only) before committing to changes, preventing costly rework. The complexity is stated up front in the requirements.",
      "distractorRationale": [
        "D puts the cart before the horse — you need Claude to HELP determine the architecture, not dictate one in CLAUDE.md before analysis",
        "C is plausible but premature — context: fork isolates verbose output, but you need the plan in your main conversation to execute it; plan mode is the direct solution",
        "B risks costly rework — with dozens of files and service-boundary decisions, starting execution without a plan means later extractions may conflict with earlier ones",
        "correct"
      ],
      "ref": "Domain 3 §3.4, Sample Q5; confusable-pairs: Plan mode vs direct execution"
    },
    {
      "id": "D3-005",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "easy",
      "concept": "import-expands-at-launch-no-token-save",
      "cluster": "",
      "stem": "A developer uses @import in their project CLAUDE.md to reference 8 separate standards files (style guide, API conventions, testing rules, etc.) to keep the config modular. They expect this to reduce context window usage since only relevant files load on demand. Is this expectation correct?",
      "options": [
        "Yes — @import uses lazy loading and only expands files when Claude accesses related code",
        "Yes — @import creates references that Claude can dereference on demand, similar to path-scoped rules",
        "Partially — @import reduces context by 50% through compression of imported content",
        "No — @import expands all referenced files at launch; it helps organization but does NOT reduce context/token cost"
      ],
      "answer": 3,
      "explanation": "@import syntax expands and loads all referenced content at launch time. It is purely an organizational tool — it does NOT save tokens or reduce context cost. For lazy token loading, use .claude/rules/ with paths: frontmatter instead.",
      "distractorRationale": [
        "B describes the behavior of path-scoped rules, not @import — this is a common exam confusion between the two mechanisms",
        "D conflates @import with path-scoped rules behavior — @import has no on-demand/lazy semantics",
        "C invents a compression feature that doesn't exist — imports are full-text expansion",
        "correct"
      ],
      "ref": "Domain 3 §3.1 — @import; confusable-pairs: @import vs path-scoped rules"
    },
    {
      "id": "D3-006",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "output-format-json-ci-flags",
      "cluster": "",
      "stem": "A team wants their CI pipeline to produce machine-parseable security findings that can be automatically posted as inline PR comments. Which Claude Code flags achieve this?",
      "options": [
        "-p --json-schema '{...}' without --output-format, relying on default structured mode",
        "--output-format stream-json to get real-time findings as they are discovered",
        "-p --output-format json, then parse the structured result for posting",
        "-p --output-format text, then use regex to extract findings from prose output"
      ],
      "answer": 2,
      "explanation": "The -p flag enables non-interactive mode for CI, and --output-format json produces machine-parseable structured output suitable for automated processing and inline PR comment posting.",
      "distractorRationale": [
        "C misuses --json-schema — it must be combined WITH --output-format json; without it, the schema constraint has no structured output container",
        "D uses stream-json which produces event streams, not a final structured result suitable for batch posting as PR comments",
        "correct",
        "B uses text format which requires fragile regex parsing — json format exists specifically to avoid this and produce structured findings"
      ],
      "ref": "Domain 3 §3.6 — CI flags: -p, --output-format json, --json-schema"
    },
    {
      "id": "D3-007",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "hard",
      "concept": "context-fork-isolated-no-history",
      "cluster": "",
      "stem": "A team creates a deployment skill at .claude/skills/deploy/SKILL.md with context: fork in its frontmatter. During use, developers notice the skill cannot reference earlier conversation context (e.g., which branch was discussed or which tests failed). Why is this happening, and is it the correct design?",
      "options": [
        "The skill needs an explicit history: include frontmatter field to opt into conversation access",
        "context: fork creates a read-only snapshot of conversation history — the skill can read but not modify it, causing the observed limitation",
        "context: fork is designed for CI pipelines only and should not be used in interactive skills",
        "context: fork runs the skill in an isolated subagent with no access to conversation history — correct for verbose/exploratory output, but wrong for a deployment workflow that needs conversation state"
      ],
      "answer": 3,
      "explanation": "context: fork runs the skill in a forked/isolated subagent context where the SKILL.md body becomes the subagent's prompt. It has NO access to conversation history. This is by design for verbose/exploratory output isolation, but is the wrong choice for a deployment workflow that depends on prior conversation state (branch, test results).",
      "distractorRationale": [
        "C cites a non-existent frontmatter field (history: include doesn't exist) — the 'non-existent feature' archetype",
        "B invents a 'read-only snapshot' behavior — fork provides NO history access at all, not read-only access",
        "D incorrectly limits context: fork to CI — it's for any verbose/exploratory skill output isolation, not pipeline-specific",
        "correct"
      ],
      "ref": "Domain 3 §3.3 — context: fork; confusable-pairs: context: fork vs default skill context"
    },
    {
      "id": "D3-008",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "skill-takes-precedence-over-command",
      "cluster": "",
      "stem": "A developer has both .claude/commands/lint.md and .claude/skills/lint/SKILL.md in their project. When they type /lint, which executes and why?",
      "options": [
        "Claude Code raises a conflict error and asks the developer to resolve the ambiguity",
        "The command takes precedence — .claude/commands/ is the original mechanism and has higher priority",
        "Both execute in sequence — the command runs first, then the skill augments it",
        "The skill takes precedence — when a skill and command share a name, the skill wins"
      ],
      "answer": 3,
      "explanation": "When a skill and a command share a name, the skill takes precedence. This is explicitly documented as part of the commands-merged-into-skills transition — skills are the newer, more capable form.",
      "distractorRationale": [
        "C invents an error behavior — Claude Code resolves the conflict silently by preferring the skill",
        "B reverses the actual priority — skills are recommended over commands and win on name clash",
        "D invents a sequential execution model — only one executes, not both",
        "correct"
      ],
      "ref": "Domain 3 §3.3 — Skills vs commands precedence"
    },
    {
      "id": "D3-009",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "include-prior-findings-avoid-duplicates",
      "cluster": "",
      "stem": "A team's CI pipeline has Claude Code review PRs, but reviewers notice it produces duplicate comments on issues already flagged in prior runs. The reviews re-run after each new commit. What is the recommended solution?",
      "options": [
        "Use a separate trained classifier to deduplicate comments after Claude generates them",
        "Include prior review findings in context and instruct Claude to report only new or still-unaddressed issues",
        "Switch to the Message Batches API which automatically deduplicates across runs",
        "Store all prior comments in a database and use a vector similarity search to filter duplicates"
      ],
      "answer": 1,
      "explanation": "The documented solution is to include prior review findings in context when re-running reviews after new commits, and instruct Claude to report only new or still-unaddressed issues. This directly addresses the root cause without additional infrastructure.",
      "distractorRationale": [
        "B over-engineers with a separate trained classifier — the 'over-engineering' archetype; simple context inclusion solves it",
        "correct",
        "D attributes a non-existent deduplication feature to the Batches API — it has no cross-run deduplication capability",
        "C over-engineers with database + vector search infrastructure for a problem solvable by passing prior findings as context"
      ],
      "ref": "Domain 3 §3.6 — include prior findings to avoid duplicate comments; exam-strategy: over-engineering archetype"
    },
    {
      "id": "D3-010",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "easy",
      "concept": "memory-command-verify-loaded-config",
      "cluster": "",
      "stem": "A developer wants to verify which CLAUDE.md files, CLAUDE.local.md files, and rules are currently loaded in their Claude Code session. They suspect a rules file isn't activating. What command should they use?",
      "options": [
        "/memory — it lists all loaded memory files and lets you open/edit them",
        "/rules — it displays all .claude/rules/ files and their activation status",
        "/status — it shows the current session state including loaded configuration",
        "/config list — it enumerates all active configuration sources"
      ],
      "answer": 0,
      "explanation": "/memory is the canonical way to verify which CLAUDE.md, CLAUDE.local.md, and rules files are loaded in the current session. It is the documented diagnostic tool for inconsistent behavior across sessions.",
      "distractorRationale": [
        "correct",
        "D cites a non-existent /rules command — /memory covers rules files too",
        "B cites a non-existent /status command — the 'non-existent feature' archetype",
        "C cites a non-existent /config list command"
      ],
      "ref": "Domain 3 §3.1 — /memory command"
    },
    {
      "id": "D3-011",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "concrete-examples-iterative-refinement",
      "cluster": "",
      "stem": "A developer asks Claude Code to implement an email validation function but the result doesn't handle edge cases correctly. They've been giving instructions like 'implement a function that validates email addresses.' What is the most effective iterative refinement to improve output quality?",
      "options": [
        "Provide 2-3 concrete input/output examples: user@example.com → true, invalid → false, user@.com → false, and instruct Claude to run tests after implementing",
        "Use plan mode to have Claude research email validation before implementing",
        "Add detailed prose describing every RFC 5322 rule the function must follow",
        "Switch to a higher-tier model with a larger context window for better reasoning"
      ],
      "answer": 0,
      "explanation": "Concrete input/output examples are documented as the most effective way to communicate expected transformations when prose is interpreted inconsistently. Adding 2-3 examples plus a verification step (run tests) gives Claude clear success criteria.",
      "distractorRationale": [
        "correct",
        "D plan mode is for architectural decisions across multiple files, not for clarifying single-function behavior",
        "C adds verbose prose that Claude may interpret inconsistently — the exact problem examples solve",
        "B is the 'over-engineering / larger context window' archetype — a bigger model doesn't fix unclear requirements"
      ],
      "ref": "Domain 3 §3.5 — iterative refinement with concrete I/O examples"
    },
    {
      "id": "D3-012",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "json-schema-structured-output-field",
      "cluster": "",
      "stem": "A team wants Claude Code to produce PR review findings as structured JSON conforming to a specific schema with fields: severity, file, line, message. Their CI script will post these as inline comments. Which flag combination is correct?",
      "options": [
        "-p --structured-output '{...schema...}' — automatically enables JSON mode with schema validation",
        "-p --output-format json --json-schema '{\"type\":\"object\",\"properties\":{\"findings\":{\"type\":\"array\",...}}}' — result lands in the structured_output field",
        "-p --output-format text --json-schema '{...}' — schema constrains the text output to valid JSON",
        "-p --output-format json --response-format '{...schema...}' — result lands in the content field"
      ],
      "answer": 1,
      "explanation": "--json-schema is used with --output-format json; the structured result lands in the structured_output field of the response. This is the documented combination for schema-constrained structured output in CI.",
      "distractorRationale": [
        "C cites a non-existent --structured-output flag",
        "correct",
        "D incorrectly combines --output-format text with --json-schema — the schema requires json format to have a structured container",
        "B cites a non-existent --response-format flag — the 'non-existent feature' archetype"
      ],
      "ref": "Domain 3 §3.6 — --output-format json + --json-schema → structured_output field"
    },
    {
      "id": "D3-013",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "single-message-interdependent-fixes",
      "cluster": "",
      "stem": "A developer has three interacting bugs in a React component: a stale closure in useEffect, a missing dependency in useMemo, and a race condition in the event handler. All three interact because fixing one changes the behavior the others depend on. How should they present these to Claude Code?",
      "options": [
        "Create three separate skills, one per bug, and invoke them in order",
        "Fix them sequentially — one message per bug — to keep each change isolated and reviewable",
        "Describe all three in a single detailed message so Claude can reconcile the interactions",
        "Use plan mode for each bug individually, then execute the plans in sequence"
      ],
      "answer": 2,
      "explanation": "When fixes interact (fixing one changes behavior the others depend on), the documented approach is a single detailed message so Claude can reconcile them together. Sequential iteration is for independent problems only.",
      "distractorRationale": [
        "C over-engineers with skills for a one-time bug fix — skills are for reusable workflows, not ad-hoc debugging",
        "B applies the sequential pattern incorrectly — these are interdependent, not independent; fixing them separately risks each fix breaking the others",
        "correct",
        "D fragments the reasoning — plan mode for each individually misses the interactions between fixes"
      ],
      "ref": "Domain 3 §3.5 — single message for interdependent problems; confusable-pairs: single detailed message vs sequential fixes"
    },
    {
      "id": "D3-014",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "easy",
      "concept": "project-claude-md-shared-via-vcs",
      "cluster": "",
      "stem": "A new team member joins and doesn't receive the team's coding standards when using Claude Code, even though the project has a .claude/CLAUDE.md committed to the repository. Investigation reveals the standards are actually in ~/.claude/CLAUDE.md on the senior developer's machine. What is the correct fix?",
      "options": [
        "Add an @import in the project CLAUDE.md pointing to the senior developer's user-level file",
        "Move the standards from ~/.claude/CLAUDE.md to .claude/CLAUDE.md in the project repository so they're shared via version control",
        "Have the new team member copy the senior developer's ~/.claude/CLAUDE.md to their own home directory",
        "Use /init on the new team member's machine to auto-detect the standards from the codebase"
      ],
      "answer": 1,
      "explanation": "Team standards should live in project-level .claude/CLAUDE.md (committed to VCS) so all team members receive them automatically. User-level ~/.claude/CLAUDE.md is for personal preferences only.",
      "distractorRationale": [
        "C would reference a path that doesn't exist on the new member's machine — @import resolves relative to the file, not across users",
        "correct",
        "B is a fragile manual workaround that doesn't scale and defeats the purpose of VCS-shared configuration",
        "D /init bootstraps a starter CLAUDE.md by analyzing code but doesn't know about the senior developer's undocumented preferences"
      ],
      "ref": "Domain 3 §3.1 — project vs user CLAUDE.md; confusable-pairs: Project CLAUDE.md vs user ~/.claude/CLAUDE.md"
    },
    {
      "id": "D3-015",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "independent-review-instance-not-same",
      "cluster": "",
      "stem": "A team runs Claude Code to generate code and then has the SAME Claude Code session review it. They notice the reviews are overly lenient and miss bugs that manual reviewers catch. What architectural change would improve review quality?",
      "options": [
        "Switch to a larger model with better reasoning capabilities for the review step",
        "Use an independent review instance — a fresh Claude Code session that didn't generate the code catches more issues",
        "Increase the temperature parameter during review to generate more diverse critiques",
        "Add more explicit review criteria to the system prompt of the generating session"
      ],
      "answer": 1,
      "explanation": "An independent review instance is more effective at reviewing changes than the same session that generated the code. The generator retains its own reasoning context and is biased toward code it just wrote — a fresh instance has no such bias.",
      "distractorRationale": [
        "C is the 'over-engineering / bigger model' archetype — the issue is session bias, not model capability",
        "correct",
        "D manipulates a parameter that doesn't fix the structural problem of self-review bias",
        "B doesn't address the fundamental bias — the session that wrote the code will still rationalize its own decisions regardless of criteria"
      ],
      "ref": "Domain 3 §3.6 — independent review instance vs same session; confusable-pairs: Independent review instance vs same session"
    },
    {
      "id": "D3-016",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "explore-subagent-isolates-discovery",
      "cluster": "",
      "stem": "A developer is exploring a large unfamiliar codebase during a multi-phase task. They need to understand the module structure, dependency graph, and naming conventions before making changes. They're concerned about filling their context window with verbose discovery output. What should they use?",
      "options": [
        "The Explore subagent — it isolates verbose discovery in a separate context window and returns summaries",
        "@import references to all key files so they're pre-loaded in context for quick access",
        "A skill with allowed-tools: Read,Grep,Glob to restrict discovery to read-only operations",
        "Plan mode — it prevents any file modifications while exploring"
      ],
      "answer": 0,
      "explanation": "The built-in Explore subagent isolates verbose discovery output in a separate context window and returns summaries. Its purpose is preventing context window exhaustion during multi-phase tasks where the discovery phase produces voluminous output.",
      "distractorRationale": [
        "correct",
        "D pre-loads ALL content at launch, making context exhaustion worse, not better — and @import doesn't save tokens",
        "C restricts tools but still runs in the main context — verbose output still accumulates there",
        "B prevents modifications but still fills the MAIN context window with all discovery output — doesn't solve the context exhaustion problem"
      ],
      "ref": "Domain 3 §3.4 — Explore subagent for verbose discovery isolation"
    },
    {
      "id": "D3-017",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "user-level-skills-personal-all-projects",
      "cluster": "",
      "stem": "A developer wants to create a personal shortcut that runs their specific test configuration (jest --config=custom.config.js --coverage --bail). They want it available in ALL their projects but NOT shared with teammates. Where should they put it?",
      "options": [
        ".claude/commands/mytest.md in the project root, added to .gitignore",
        ".claude/skills/mytest/SKILL.md — project-level, committed to the repository",
        "CLAUDE.local.md with an alias definition for the test command",
        "~/.claude/skills/mytest/SKILL.md or ~/.claude/commands/mytest.md — user-level, personal, all projects"
      ],
      "answer": 3,
      "explanation": "User-level skills (~/.claude/skills/) and commands (~/.claude/commands/) are personal — they apply to all your projects but are never shared with teammates. This matches the requirement exactly.",
      "distractorRationale": [
        "C mixes project-level placement with gitignore — unconventional and fragile; the designed personal location is ~/",
        "B is project-level and would be committed to VCS, sharing it with the whole team — violates the 'NOT shared' requirement",
        "D CLAUDE.local.md is per-project gitignored config, not cross-project — and 'alias definitions' aren't a CLAUDE.md concept",
        "correct"
      ],
      "ref": "Domain 3 §3.3 — user vs project skill/command scope; confusable-pairs: .claude/commands/ vs ~/.claude/commands/"
    },
    {
      "id": "D3-018",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "multi-pass-per-file-plus-cross-file",
      "cluster": "",
      "stem": "A large multi-file PR (45 files) is being reviewed by Claude Code in CI, but reviewers notice it misses cross-file issues like inconsistent error handling patterns and broken import chains, while finding only per-file issues. What is the recommended approach?",
      "options": [
        "Increase the --max-tokens parameter to give Claude more output space for comprehensive findings",
        "Split into per-file analysis passes plus a dedicated cross-file pass to avoid attention dilution on the large review",
        "Run the review 3 times and take the union of all findings to compensate for missed issues",
        "Use a model with a larger context window so all 45 files fit in a single pass"
      ],
      "answer": 1,
      "explanation": "For large multi-file PRs, the documented approach is splitting into per-file passes (for file-specific issues) plus a cross-file pass (for patterns, consistency, import chains). This avoids the attention dilution problem where a single massive pass misses details.",
      "distractorRationale": [
        "C conflates output length with review quality — more output tokens don't fix the attention problem on input",
        "correct",
        "D is a brute-force approach that wastes 3x compute without structurally addressing why cross-file issues are missed",
        "B is the 'larger context window fixes attention' archetype — a bigger window does NOT improve attention quality; 'lost in the middle' still applies"
      ],
      "ref": "Domain 3 §3.6, Sample Q12; exam-strategy: larger context window archetype; confusable-pairs: Multi-pass vs single-pass review"
    },
    {
      "id": "D3-019",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "nested-CLAUDE.md-loading",
      "cluster": "",
      "stem": "A monorepo has CLAUDE.md files at the root and in src/backend/. A developer launches Claude Code from the repo root. When does the src/backend/CLAUDE.md load?",
      "options": [
        "It loads at launch alongside the root CLAUDE.md since Claude walks the full directory tree",
        "It never loads because Claude only walks UP from cwd, not down into subdirectories",
        "It loads on demand — only when Claude reads or opens a file inside src/backend/",
        "It loads only if the root CLAUDE.md contains an @import pointing to it"
      ],
      "answer": 2,
      "explanation": "Claude walks UP the directory tree from cwd and loads ancestor CLAUDE.md files at launch. Files in subdirectories below cwd load on demand — only when Claude reads a file in that subdirectory.",
      "distractorRationale": [
        "Incorrect — Claude does NOT walk down into subdirectories at launch; only ancestors load eagerly",
        "Half-right premise but wrong conclusion — Claude does walk up from cwd, but subdirectory files still load on demand when accessed, not never",
        "correct",
        "@import is one way to force loading, but subdirectory CLAUDE.md files also load automatically on demand without it"
      ],
      "ref": "Domain 3 §3.1 — How directory-level (nested) CLAUDE.md loads"
    },
    {
      "id": "D3-020",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "easy",
      "concept": "import-max-depth",
      "cluster": "",
      "stem": "A developer structures their CLAUDE.md imports as a chain: root CLAUDE.md → @standards.md → @api-rules.md → @validation.md → @schemas.md → @field-types.md. The last file doesn't seem to load. What is the likely cause?",
      "options": [
        "Each @import file must be in the same directory as its parent — nested paths break the chain",
        "@import only supports 3 levels of nesting before silently stopping",
        "Recursive @import has a maximum depth of 4 hops — the 5th-level file exceeds this limit",
        "@import doesn't support chaining at all — only direct imports from the root CLAUDE.md work"
      ],
      "answer": 2,
      "explanation": "Recursive imports are allowed but have a max depth of 4 hops. A chain of 5 levels (root → standards → api-rules → validation → schemas → field-types) exceeds this limit, so the 5th hop doesn't resolve.",
      "distractorRationale": [
        "Imports resolve relative to the importing file and support nested paths — directory restriction doesn't exist",
        "The limit is 4, not 3 — this is a precision trap",
        "correct",
        "Chaining is explicitly supported up to 4 levels deep"
      ],
      "ref": "Domain 3 §3.1 — @import recursive, max depth 4 hops"
    },
    {
      "id": "D3-021",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "medium",
      "concept": "import-path-resolution",
      "cluster": "",
      "stem": "A project has .claude/CLAUDE.md that contains @../docs/standards.md. The file docs/standards.md exists at the repo root level. A developer launches Claude Code from the repo root. Does the import resolve?",
      "options": [
        "Yes — @import paths resolve relative to the file containing the import, so .claude/CLAUDE.md resolving ../docs/standards.md correctly reaches repo-root/docs/standards.md",
        "No — @import only supports paths within the .claude/ directory for security reasons",
        "Yes — @import always resolves relative to the repo root regardless of where the importing file is",
        "No — @import paths resolve relative to cwd (the repo root), so ../docs/standards.md looks one level ABOVE the repo"
      ],
      "answer": 0,
      "explanation": "@import paths resolve relative to the file containing the import, not relative to cwd. Since .claude/CLAUDE.md is inside .claude/, the path ../docs/standards.md correctly resolves up one level to the repo root's docs/standards.md.",
      "distractorRationale": [
        "correct",
        "No such security restriction exists — imports can reference any accessible path including ~/ and absolute paths",
        "Incorrect — resolution is relative to the importing file, not always the repo root",
        "Incorrect resolution basis — paths are relative to the importing file, not cwd"
      ],
      "ref": "Domain 3 §3.1 — @import relative paths resolve relative to the importing file"
    },
    {
      "id": "D3-022",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "easy",
      "concept": "backtick-escape-import",
      "cluster": "",
      "stem": "A CLAUDE.md file needs to document that developers should check the @README file before making changes, but the author does NOT want Claude to actually import README's contents. How should they write it?",
      "options": [
        "Put it in a code block — @import syntax is only active outside fenced code blocks",
        "Prefix with 'file:' instead: file:README to create a non-importing reference",
        "Use a backslash escape: \\@README to suppress the import behavior",
        "Wrap it in backticks: `@README` — this mentions the path literally without triggering an import"
      ],
      "answer": 3,
      "explanation": "To mention a path literally without importing it, wrap it in backticks: `@README`. This is the documented escape mechanism for the @import syntax.",
      "distractorRationale": [
        "While code blocks may prevent expansion, backticks inline are the designed single-reference escape; this answer is imprecise and not the documented approach",
        "file: prefix is not a recognized syntax in CLAUDE.md",
        "Backslash escape is not the documented mechanism — backticks are",
        "correct"
      ],
      "ref": "Domain 3 §3.1 — backtick escape for @path"
    },
    {
      "id": "D3-023",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "easy",
      "concept": "init-command",
      "cluster": "",
      "stem": "A developer joins a new project that has no CLAUDE.md configuration. They want Claude Code to analyze the codebase and generate a starter configuration file. What command should they use?",
      "options": [
        "/memory --create — it generates memory files based on project structure",
        "/setup — it runs the project setup wizard and creates configuration",
        "claude --bootstrap — it initializes all .claude/ directory structure from templates",
        "/init — it bootstraps a starter CLAUDE.md by analyzing the codebase"
      ],
      "answer": 3,
      "explanation": "/init is the documented command that bootstraps a starter CLAUDE.md by analyzing the codebase. It examines the project structure, languages, and patterns to generate relevant initial instructions.",
      "distractorRationale": [
        "/memory lists loaded memory files and lets you edit them — it has no --create flag",
        "Non-existent command — the 'non-existent feature' archetype",
        "Non-existent CLI flag — there is no --bootstrap option",
        "correct"
      ],
      "ref": "Domain 3 §3.1 — /init bootstraps a CLAUDE.md"
    },
    {
      "id": "D3-024",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "CLAUDE.md-concatenation-not-override",
      "cluster": "",
      "stem": "An enterprise has a managed policy CLAUDE.md requiring 'All code must pass security scanning before commit.' A project CLAUDE.md says 'Run npm test before committing.' A developer's user CLAUDE.md says 'Use verbose logging in test output.' How do these interact at session start?",
      "options": [
        "Managed policy takes absolute precedence — only security scanning applies, others are ignored",
        "Project CLAUDE.md overrides managed policy since it's more specific — only npm test applies",
        "All three are concatenated — security scanning AND npm test AND verbose logging all apply simultaneously",
        "The most specific (user-level) wins — only verbose logging applies, overriding the others"
      ],
      "answer": 2,
      "explanation": "CLAUDE.md files are concatenated, not overridden. The load order (managed → user → project → local) means all instructions from all levels accumulate. There is no override or precedence — they all apply.",
      "distractorRationale": [
        "Managed policy does not suppress others — it simply loads first in the concatenation",
        "Incorrect — there is no override by specificity; all levels concatenate",
        "correct",
        "Incorrect — user-level does not override; it adds to the accumulated instructions"
      ],
      "ref": "Domain 3 §3.1 — Files are concatenated, not overridden"
    },
    {
      "id": "D3-025",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "allowedTools-CI",
      "cluster": "",
      "stem": "A CI pipeline runs Claude Code with -p for automated test generation, but hangs because Claude tries to use the Bash tool and waits for permission approval. The command is: claude -p 'Generate unit tests for auth.py'. What flag prevents the hang?",
      "options": [
        "--allowedTools \"Read,Edit,Bash\" — pre-approves specific tools so unattended runs don't hang on permission prompts",
        "--no-confirm — suppresses all confirmation dialogs including tool permissions",
        "--auto-approve — automatically approves all tool permission requests in the session",
        "--trust-all-tools — marks all tools as trusted for this invocation"
      ],
      "answer": 0,
      "explanation": "--allowedTools pre-approves specific tools so unattended CI runs don't hang on permission prompts. You list exactly which tools the session may use without asking.",
      "distractorRationale": [
        "correct",
        "Non-existent flag",
        "Non-existent flag — the 'non-existent feature' archetype",
        "Non-existent flag"
      ],
      "ref": "Domain 3 §3.6 — --allowedTools for CI pre-approval"
    },
    {
      "id": "D3-026",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "plan-mode-entry-methods",
      "cluster": "",
      "stem": "A developer wants to enter plan mode for a single complex prompt without changing their default permission mode. Which method is correct?",
      "options": [
        "Press Shift+Tab before typing — this cycles through permission modes permanently for the session",
        "Prefix the prompt with /plan — this applies plan mode to that single prompt only",
        "Set --permission-mode plan on the command line — this starts the entire session in plan mode",
        "Add {\"permissions\":{\"defaultMode\":\"plan\"}} to .claude/settings.json — this makes plan mode the default"
      ],
      "answer": 1,
      "explanation": "/plan as a prefix applies plan mode to a single prompt without changing the session default. Shift+Tab cycles modes for the session, --permission-mode plan starts a whole session in plan mode, and settings.json changes the permanent default.",
      "distractorRationale": [
        "Shift+Tab changes the mode for the remainder of the session, not for a single prompt — it cycles default→acceptEdits→plan",
        "correct",
        "--permission-mode plan starts the entire session in plan mode, not just one prompt",
        "settings.json changes the permanent default across all sessions, far exceeding a single-prompt scope"
      ],
      "ref": "Domain 3 §3.4 — Plan mode entry: /plan prefix for single prompt"
    },
    {
      "id": "D3-027",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "over-specified-CLAUDE.md-antipattern",
      "cluster": "",
      "stem": "A team's CLAUDE.md has grown to 2000+ lines covering every possible coding scenario. Developers report that Claude Code inconsistently follows rules — sometimes ignoring important conventions. What is the root cause and fix?",
      "options": [
        "CLAUDE.md content is only sampled randomly per session — reduce to increase sampling coverage",
        "Over-specified CLAUDE.md — long files cause Claude to ignore rules; split into path-scoped .claude/rules/ files and move procedures to skills",
        "The file exceeds a hard 1000-line limit in Claude Code — truncate to fit",
        "Claude Code caches CLAUDE.md and the cache is stale — clear it with /memory --refresh"
      ],
      "answer": 1,
      "explanation": "Over-specified CLAUDE.md is a documented anti-pattern — long files cause Claude to ignore rules. The fix is splitting into modular .claude/rules/ files (with path scoping for lazy loading) and moving multi-step procedures into skills.",
      "distractorRationale": [
        "CLAUDE.md is not randomly sampled — it's loaded in full, but attention quality degrades with volume",
        "correct",
        "There is no hard line limit — the issue is attention degradation with length, not a technical cutoff",
        "There is no caching mechanism or --refresh flag — this is a non-existent feature"
      ],
      "ref": "Domain 3 §3.1 — over-specified CLAUDE.md anti-pattern"
    },
    {
      "id": "D3-028",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "interview-pattern",
      "cluster": "",
      "stem": "A developer asks Claude Code to implement a caching layer but is unsure about eviction strategy, TTL requirements, and invalidation triggers. They want Claude to help surface considerations they haven't thought of before implementing. Which iterative refinement pattern should they use?",
      "options": [
        "The interview pattern — have Claude ask questions to surface considerations (cache invalidation strategies, failure modes) before implementing",
        "Provide 2-3 input/output examples of cache behavior and let Claude infer the requirements",
        "Write a comprehensive CLAUDE.md section specifying all caching requirements upfront",
        "Plan mode — let Claude research the codebase and propose an architecture autonomously"
      ],
      "answer": 0,
      "explanation": "The interview pattern has Claude ask questions to surface considerations the developer may not have anticipated (cache invalidation strategies, failure modes) before implementing solutions in unfamiliar domains. This is the documented approach for requirement discovery.",
      "distractorRationale": [
        "correct",
        "I/O examples work for known behavior but don't help discover unknown considerations — the developer explicitly doesn't know the requirements",
        "This requires the developer to already know all requirements, which contradicts the premise — they need help discovering them",
        "Plan mode proposes architecture but doesn't interactively surface the developer's unstated requirements — it assumes requirements are clear"
      ],
      "ref": "Domain 3 §3.5 — interview pattern for surfacing considerations"
    },
    {
      "id": "D3-029",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "CLAUDE.md-CI-project-context",
      "cluster": "",
      "stem": "A team's CI-invoked Claude Code generates low-quality tests that miss available test fixtures and don't follow the project's testing patterns. The tests are technically correct but don't match team conventions. What should they add to improve quality?",
      "options": [
        "Create a .claude/test-config.json that maps test patterns to file types",
        "Add --context-file test-standards.txt to the CI command to inject testing guidelines at runtime",
        "Document testing standards, fixture conventions, and available helpers in the project CLAUDE.md so CI-invoked Claude Code has project context",
        "Switch to the Batches API which has better test generation quality due to longer processing time"
      ],
      "answer": 2,
      "explanation": "CLAUDE.md provides project context to CI-invoked Claude Code. Documenting testing standards, available fixtures, and conventions there improves test-generation quality and reduces low-value output because Claude knows what's available.",
      "distractorRationale": [
        "Non-existent configuration file — .claude/test-config.json is not a recognized config",
        "Non-existent flag — --context-file doesn't exist in Claude Code CLI",
        "correct",
        "Batches API doesn't improve generation quality — it's for cost savings on latency-tolerant work, not better output"
      ],
      "ref": "Domain 3 §3.6 — CLAUDE.md supplies project context to CI"
    },
    {
      "id": "D3-030",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "rules-without-paths-load-at-launch",
      "cluster": "",
      "stem": "A project has .claude/rules/security.md (no paths: frontmatter) and .claude/rules/react-patterns.md (with paths: [\"src/**/*.tsx\"]). A developer starts Claude Code and immediately asks a question about the project's CI pipeline (no .tsx files involved). Which rules files are loaded?",
      "options": [
        "Both load at launch — all .claude/rules/ files are eagerly loaded regardless of paths: fields",
        "Only react-patterns.md loads because it has explicit path configuration",
        "Only security.md — rules without paths: frontmatter load at launch like CLAUDE.md; react-patterns.md loads only when a matching .tsx file is touched",
        "Neither loads until Claude performs a file operation — all rules are lazy-loaded"
      ],
      "answer": 2,
      "explanation": "A rule without a paths: frontmatter loads at launch, same priority as .claude/CLAUDE.md. Rules WITH paths: frontmatter trigger only when Claude reads/opens a matching file. So security.md loads immediately; react-patterns.md waits for a .tsx file access.",
      "distractorRationale": [
        "Incorrect — path-scoped rules are explicitly lazy-loaded, not eagerly loaded",
        "Backwards — rules without paths: load at launch; having explicit paths makes them conditional, not prioritized",
        "correct",
        "Incorrect — rules without paths: ARE eagerly loaded at launch; only path-scoped rules are lazy"
      ],
      "ref": "Domain 3 §3.2 — rules without paths: load at launch; path-scoped rules trigger on file access"
    },
    {
      "id": "D3-031",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "skill-allowed-tools",
      "cluster": "",
      "stem": "A team creates a documentation-generation skill that should only read source files and write markdown — it must NOT execute shell commands or modify source code. How do they enforce this restriction?",
      "options": [
        "Create a PreToolUse hook that blocks Bash during skill invocations",
        "Add allowed-tools: Read,Write(docs/**) to the SKILL.md frontmatter — this restricts tool access during skill execution",
        "Add a note in the skill body saying 'Do not use Bash or edit source files' and rely on prompt compliance",
        "Set permissions: {bash: false, edit: false} in .claude/settings.json globally"
      ],
      "answer": 1,
      "explanation": "The allowed-tools SKILL.md frontmatter field restricts tool access during skill execution. This is a deterministic enforcement mechanism — the skill literally cannot access tools outside the allowed set.",
      "distractorRationale": [
        "Hooks are a valid enforcement mechanism but overkill when allowed-tools provides the same restriction declaratively in the skill itself",
        "correct",
        "Prompt-based restriction is the 'probabilistic control for a hard requirement' archetype — non-zero failure rate for enforcement",
        "Global settings affect ALL sessions/skills, not just this one — over-broad and breaks other workflows"
      ],
      "ref": "Domain 3 §3.3 — allowed-tools frontmatter; exam-strategy: deterministic vs probabilistic"
    },
    {
      "id": "D3-032",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "easy",
      "concept": "CLAUDE.local.md-purpose",
      "cluster": "",
      "stem": "A developer needs to configure Claude Code with their local sandbox URL (http://localhost:8080) and personal API keys for a dev environment. These should NOT be committed to the repository or visible to teammates. Where should this go?",
      "options": [
        "CLAUDE.local.md in the project root — it's gitignored, per-user, per-project",
        "A .env file referenced by @import from the project CLAUDE.md",
        "~/.claude/CLAUDE.md — personal config that applies everywhere",
        ".claude/CLAUDE.md with the secrets redacted and a note to fill them in"
      ],
      "answer": 0,
      "explanation": "CLAUDE.local.md is designed for per-user, per-project configuration that should not be committed. It's gitignored by convention — perfect for local URLs, sandbox credentials, and dev environment specifics.",
      "distractorRationale": [
        "correct",
        "@import from project CLAUDE.md would expose the .env path to all team members and doesn't solve the gitignore requirement",
        "User-level CLAUDE.md applies to ALL projects — sandbox URLs and project-specific API keys don't belong there",
        "Committing redacted secrets to VCS and asking developers to fill them in is insecure and error-prone — CLAUDE.local.md exists for this"
      ],
      "ref": "Domain 3 §3.1 — CLAUDE.local.md: per-user, gitignored, per-project"
    },
    {
      "id": "D3-033",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "hard",
      "concept": "plan-then-execute-combination",
      "cluster": "",
      "stem": "A developer needs to migrate a project from Webpack to Vite. There are 30+ config files, plugins, and build scripts involved with multiple valid migration paths. After using plan mode to research and produce a migration plan, what is the recommended next step?",
      "options": [
        "Create a skill from the plan and invoke it to execute the migration automatically",
        "Stay in plan mode and have Claude refine the plan further with implementation details for each file",
        "Switch to direct execution to implement the planned approach — plan mode identified the path, now execute it",
        "Start a new session and paste the plan as context — the planning session's context is now stale"
      ],
      "answer": 2,
      "explanation": "The documented pattern is to combine plan mode for investigation/architecture, then switch to direct execution for implementation. Plan mode identified the approach; direct execution carries it out. This avoids costly rework while still making changes.",
      "distractorRationale": [
        "Over-engineers the workflow — converting a one-time plan into a reusable skill adds unnecessary complexity for a single migration",
        "Continued planning without execution leads to diminishing returns — the plan is already sufficient to act on",
        "correct",
        "The planning session's context is valuable, not stale — it contains the research and reasoning; starting fresh loses that context unnecessarily"
      ],
      "ref": "Domain 3 §3.4 — Combine plan mode for investigation, then direct execution for implementation"
    },
    {
      "id": "D3-034",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "skill-argument-hint",
      "cluster": "",
      "stem": "A team creates a deployment skill that requires an environment name (staging/production) as input. Developers frequently invoke /deploy without specifying the environment, causing errors. How can the skill prompt for this required parameter?",
      "options": [
        "Add a validation step in the skill body that checks for the argument and returns an error message",
        "Use tool_choice: forced to require the environment parameter before skill execution",
        "Add required-args: environment to the SKILL.md frontmatter to enforce parameter validation",
        "Add argument-hint: [environment] to the SKILL.md frontmatter — it prompts developers for required parameters when invoked without arguments"
      ],
      "answer": 3,
      "explanation": "argument-hint in SKILL.md frontmatter provides autocomplete hints and prompts developers for required parameters when they invoke the skill without arguments. It's the designed UX mechanism for this.",
      "distractorRationale": [
        "A validation step in the skill body runs AFTER invocation and wastes a turn — argument-hint prevents the issue before execution",
        "tool_choice is an API parameter for tool calling, not a skill configuration field — wrong mechanism entirely",
        "required-args is not a valid SKILL.md frontmatter field — non-existent feature",
        "correct"
      ],
      "ref": "Domain 3 §3.3 — argument-hint frontmatter field"
    },
    {
      "id": "D3-035",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "path-scoped-rules-trigger-mechanism",
      "cluster": "",
      "stem": "A project has .claude/rules/terraform.md with paths: [\"terraform/**/*\"]. A developer asks Claude Code 'What's our Terraform module structure?' without Claude opening any terraform/ files. Does the rule load?",
      "options": [
        "No — path-scoped rules trigger when Claude reads/opens a matching file, not on every tool use or conversation about the topic",
        "Yes — Claude pre-scans all rules at launch and activates them based on conversation relevance",
        "No — but only because glob patterns require file extensions; terraform/**/* should be terraform/**/*.tf",
        "Yes — mentioning 'Terraform' in the prompt activates rules with matching path patterns"
      ],
      "answer": 0,
      "explanation": "Path-scoped rules trigger when Claude reads or opens a matching file, not based on conversation content or topic mentions. If Claude doesn't access a file matching terraform/**/* during the session, the rule stays unloaded.",
      "distractorRationale": [
        "correct",
        "Rules are not pre-scanned for relevance — path-scoped rules are purely file-access-triggered",
        "The glob terraform/**/* is valid and matches all files recursively — this is not a syntax issue",
        "Rules don't do semantic matching on conversation content — the trigger is file access, not topic detection"
      ],
      "ref": "Domain 3 §3.2 — path-scoped rules trigger when Claude reads/opens a matching file"
    },
    {
      "id": "D3-036",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "test-driven-iteration",
      "cluster": "",
      "stem": "A developer wants Claude Code to implement a data migration script but is concerned about edge cases (null values, duplicate keys, malformed dates). What is the most effective approach to ensure edge cases are handled correctly?",
      "options": [
        "Describe all edge cases in detailed prose and ask Claude to handle them in one pass",
        "Write test cases covering edge cases first (nulls, duplicates, malformed dates), then have Claude implement the script and iterate by sharing test failures",
        "Add edge case examples to CLAUDE.md so Claude always considers them in data scripts",
        "Use plan mode to have Claude enumerate all possible edge cases before implementing"
      ],
      "answer": 1,
      "explanation": "Test-driven iteration is documented as the approach for edge cases: write tests first covering expected behavior and edge cases, then iterate by sharing test failures to guide progressive improvement. Tests provide concrete, verifiable success criteria.",
      "distractorRationale": [
        "Detailed prose is interpreted inconsistently — the study file explicitly contrasts this with concrete examples/tests as less effective",
        "correct",
        "CLAUDE.md is for universal standards, not one-time task-specific edge cases — and it doesn't verify correctness",
        "Plan mode identifies edge cases but doesn't verify they're handled correctly — tests provide the verification loop"
      ],
      "ref": "Domain 3 §3.5 — test-driven iteration: write tests first, share failures"
    },
    {
      "id": "D3-037",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "skills-supporting-files-advantage",
      "cluster": "",
      "stem": "A team needs a code review skill that references a 200-line style guide, a list of banned patterns, and example good/bad code snippets. Using .claude/commands/review.md, all this content must be in one file. What advantage do skills offer here?",
      "options": [
        "Skills provide a directory (.claude/skills/review/) for supporting files — the SKILL.md can reference style-guide.md, banned-patterns.md, and examples/ without cramming everything into one file",
        "Skills support binary files (images, PDFs) as references while commands are text-only",
        "Skills automatically compress supporting files to reduce token usage compared to commands",
        "Skills can lazy-load supporting files on demand while commands load everything at invocation"
      ],
      "answer": 0,
      "explanation": "Skills use a directory structure (.claude/skills/<name>/) that can contain supporting files alongside SKILL.md. This is a key advantage over commands (single .md file) — you can organize reference material into multiple files within the skill directory.",
      "distractorRationale": [
        "correct",
        "This is not a documented distinction — the advantage is directory organization for text-based supporting materials",
        "Skills don't compress files — they're loaded as-is; the organizational advantage is structure, not compression",
        "Both skills and commands load their content when invoked — skills don't have special lazy-loading for their directory contents"
      ],
      "ref": "Domain 3 §3.3 — skills add a directory for supporting files"
    },
    {
      "id": "D3-038",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "settings-json-defaultMode",
      "cluster": "",
      "stem": "A team wants ALL developers to start every Claude Code session in plan mode by default for their safety-critical medical device firmware project. Individual developers should still be able to switch to direct execution when ready. How should this be configured?",
      "options": [
        "Set --permission-mode plan in a shell alias that all developers must use",
        "Create a PreToolUse hook that blocks all write operations until /plan-complete is issued",
        "Add 'Always start in plan mode' to the project CLAUDE.md and rely on Claude following the instruction",
        "Set {\"permissions\":{\"defaultMode\":\"plan\"}} in .claude/settings.json committed to the repo — developers can switch modes per-session with Shift+Tab"
      ],
      "answer": 3,
      "explanation": ".claude/settings.json with defaultMode: plan sets the session default for the project. It's committable to VCS so all developers get it, and developers can still switch modes during a session with Shift+Tab — providing safety by default with flexibility.",
      "distractorRationale": [
        "Shell aliases are fragile, not version-controlled with the project, and new developers won't have them",
        "Over-engineers with hooks what a simple settings.json achieves — and doesn't actually implement 'plan mode', just blocks writes arbitrarily",
        "CLAUDE.md instructions are probabilistic — Claude might not comply, especially under time pressure; settings.json is deterministic configuration",
        "correct"
      ],
      "ref": "Domain 3 §3.4 — .claude/settings.json defaultMode; exam-strategy: deterministic vs probabilistic"
    },
    {
      "id": "D3-039",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "easy",
      "concept": "managed-policy-CLAUDE.md",
      "cluster": "",
      "stem": "An enterprise security team needs to enforce a policy across ALL developers on ALL projects: 'Never commit secrets or API keys to source control.' Where should this policy be placed for maximum enforcement coverage?",
      "options": [
        "A .claude/rules/security.md file in every repository",
        "~/.claude/CLAUDE.md in each developer's home directory",
        "The root CLAUDE.md of every project, enforced by code review",
        "Managed policy CLAUDE.md (e.g., /Library/Application Support/ClaudeCode/CLAUDE.md on macOS) — applies to all users on the machine"
      ],
      "answer": 3,
      "explanation": "Managed policy CLAUDE.md is the enterprise-level location that applies to ALL users on the machine. It loads first in the concatenation order (managed → user → project → local) and is controlled by IT/security teams, not individual developers.",
      "distractorRationale": [
        "Per-repository rules require adding the file to every repo — doesn't scale and can be removed by project maintainers",
        "User-level requires each developer to set it up individually — no central enforcement, easily skipped or modified",
        "Project CLAUDE.md depends on each project adding it and code reviewers catching omissions — not centrally enforceable",
        "correct"
      ],
      "ref": "Domain 3 §3.1 — Managed policy CLAUDE.md location and scope"
    },
    {
      "id": "D3-040",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "skill-model-override",
      "cluster": "",
      "stem": "A team has a complex code analysis skill that requires the strongest available reasoning but their default model is Sonnet for cost efficiency. They want this specific skill to use Opus without changing the project default. How?",
      "options": [
        "Add 'Use the opus model for this task' in the skill body instructions",
        "Set a MODEL=opus environment variable in the skill's shell commands",
        "Add model: opus to the SKILL.md frontmatter — this overrides the model for that skill's execution only",
        "Create a .claude/models.json mapping skill names to model overrides"
      ],
      "answer": 2,
      "explanation": "The model: field in SKILL.md frontmatter overrides the model for that skill's execution only, without changing the project-wide default. This is the designed per-skill model selection mechanism.",
      "distractorRationale": [
        "Prompt instructions cannot switch the underlying model — model selection is a configuration, not a prompt-level decision",
        "Environment variables don't control Claude Code's model selection — this mechanism doesn't exist",
        "correct",
        "Non-existent configuration file — .claude/models.json is not a recognized config"
      ],
      "ref": "Domain 3 §3.3 — SKILL.md model: frontmatter field"
    },
    {
      "id": "D3-041",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "glob-brace-expansion",
      "cluster": "",
      "stem": "A project needs a rule that applies to both TypeScript AND JavaScript test files across the entire codebase. The files use patterns like *.test.ts, *.test.tsx, *.spec.js, *.spec.jsx. What is the most concise paths: glob?",
      "options": [
        "paths: [\"**/*.test.ts\",\"**/*.test.tsx\",\"**/*.spec.js\",\"**/*.spec.jsx\"] — each pattern listed separately",
        "paths: [\"**/*.test.*\",\"**/*.spec.*\"] — extension-agnostic test file matching",
        "paths: [\"**/*.{test,spec}.{ts,tsx,js,jsx}\"] — brace expansion combines both naming patterns and extensions in one glob",
        "paths: [\"**/*test*\",\"**/*spec*\"] — wildcard matching on filename substrings"
      ],
      "answer": 2,
      "explanation": "Brace expansion ({test,spec} and {ts,tsx,js,jsx}) is supported in glob patterns for .claude/rules/ paths: fields. This concisely matches all combinations in a single pattern.",
      "distractorRationale": [
        "Correct but verbose — listing each separately works but doesn't demonstrate the concise brace expansion capability the question asks about",
        "Too broad — *.test.* matches .test.md, .test.json, etc.; *.spec.* similarly over-matches non-code files",
        "correct",
        "Too broad — *test* matches filenames like 'contest.ts' or 'testimonial.js' that aren't test files"
      ],
      "ref": "Domain 3 §3.2 — glob semantics: brace expansion {ts,tsx} supported"
    },
    {
      "id": "D3-042",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "CLAUDE.md-not-enforced-config",
      "cluster": "gate-over-prompt",
      "stem": "A support agent project has CLAUDE.md stating 'Always verify customer identity before processing refunds.' During testing, the agent occasionally skips verification on refunds. A developer argues CLAUDE.md should be sufficient enforcement. What is the correct architectural assessment?",
      "options": [
        "The issue is that CLAUDE.md is too long — shortening it will ensure the verification rule is always followed",
        "CLAUDE.md instructions are compiled into the system prompt and have near-100% compliance for explicit rules",
        "Adding few-shot examples of verification-before-refund to CLAUDE.md will make compliance deterministic",
        "CLAUDE.md instructions are context (loaded as a user message), not enforced configuration — for hard requirements with financial consequences, use a hook (e.g., PreToolUse) that programmatically gates the refund tool"
      ],
      "answer": 3,
      "explanation": "CLAUDE.md files are loaded as a user message after the system prompt — they are context, not enforced configuration. For hard requirements with financial/safety consequences, the exam consistently prefers deterministic hooks/gates over probabilistic prompt instructions.",
      "distractorRationale": [
        "Shorter CLAUDE.md helps attention but doesn't make compliance guaranteed — any prompt-based approach has non-zero failure rate",
        "CLAUDE.md is NOT compiled into the system prompt — it's a user message, and even system prompt instructions have non-zero failure rates",
        "Few-shot examples improve consistency but remain probabilistic — 'deterministic enforcement beats probabilistic prompting' is the exam's core principle",
        "correct"
      ],
      "ref": "Domain 3 §3.1 — CLAUDE.md is context not enforcement; exam-strategy principle 1: deterministic beats probabilistic"
    },
    {
      "id": "D4-001",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "easy",
      "concept": "nullable-field-prevents-fabrication",
      "cluster": "",
      "stem": "Your invoice extraction pipeline uses a strict JSON schema with `required: [\"vendor_name\", \"invoice_total\", \"due_date\"]`. Source documents sometimes lack a due date. Extractions frequently hallucinate plausible but incorrect due dates. What is the correct fix?",
      "options": [
        "Make `due_date` a nullable field (`\"type\": [\"string\", \"null\"]`) so the model can emit null when absent",
        "Add a retry-with-feedback loop that re-prompts the model when the due_date looks suspicious",
        "Increase the model's temperature to zero to reduce creative generation of dates",
        "Add few-shot examples showing correct due_date formats to reduce hallucination"
      ],
      "answer": 0,
      "explanation": "When information may genuinely be absent from the source, making the field nullable prevents fabrication. Retry cannot conjure absent data; few-shot helps format but doesn't fix the required-field pressure to fabricate; temperature is not the root cause (Domain 4 §4.3 schema design patterns).",
      "distractorRationale": [
        "correct",
        "Retry-with-feedback is ineffective when info is genuinely absent — it induces hallucination (§4.4)",
        "Non-existent feature rationale — temperature zero doesn't prevent fabrication when schema demands a value",
        "Over-engineering — few-shot doesn't address the structural pressure from a required field"
      ],
      "ref": "Domain 4 §4.3 schema design: nullable fields prevent fabrication; §4.4 retry limit"
    },
    {
      "id": "D4-002",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "disable-high-false-positive-category",
      "cluster": "",
      "stem": "Your CI pipeline uses Claude to review PRs for bugs. Developers complain that 60% of flagged issues are false positives in the 'variable naming' category, causing them to ignore all findings. What should you do FIRST?",
      "options": [
        "Add a confidence threshold — only surface findings the model rates above 0.8",
        "Temporarily disable the 'variable naming' category, tighten its criteria, then re-enable",
        "Add few-shot examples of acceptable variable names to reduce false positives",
        "Train a separate classifier to filter out false positives before showing results"
      ],
      "answer": 1,
      "explanation": "A high-false-positive category erodes trust in the whole tool. The correct first step is to temporarily disable that category, tighten its criteria with explicit categorical definitions, and re-enable (Domain 4 §4.1). Confidence thresholds are poorly calibrated meta-instructions; a separate classifier is over-engineering; few-shot alone won't fix a fundamentally vague criterion.",
      "distractorRationale": [
        "Sentiment/confidence as proxy — model confidence is poorly calibrated and drifts (exam-strategy archetype)",
        "correct",
        "Probabilistic control — few-shot without fixing the underlying vague criterion still produces noise",
        "Over-engineering — deploying a separate trained classifier before fixing the prompt criteria"
      ],
      "ref": "Domain 4 §4.1 high-false-positive categories; exam-strategy confidence-as-proxy archetype"
    },
    {
      "id": "D4-003",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "enum-other-detail-long-tail",
      "cluster": "",
      "stem": "You need to extract document type from varied inputs (invoices, contracts, memos, and occasionally novel types). Which schema design correctly handles the long tail of unknown types?",
      "options": [
        "Use `\"type\": \"string\"` with no constraints — let the model output whatever label fits",
        "Use `\"enum\": [\"invoice\", \"contract\", \"memo\"]` and retry if the model outputs an unlisted value",
        "Use `\"type\": \"string\"` with a few-shot example showing each known category",
        "Use `\"enum\": [\"invoice\", \"contract\", \"memo\", \"other\"]` with a nullable `\"type_detail\"` string field"
      ],
      "answer": 3,
      "explanation": "The enum + 'other' + detail string pattern captures the long tail without inventing new enum values or losing specificity (Domain 4 §4.3). Unconstrained strings lose the benefit of structured output; a closed enum without 'other' forces retries on novel types; few-shot with no schema constraint doesn't guarantee structure.",
      "distractorRationale": [
        "Silent suppression — unconstrained string eliminates the structural guarantee entirely",
        "Over-engineering — retrying on novel types wastes calls when 'other' + detail handles it structurally",
        "Probabilistic control — few-shot without schema enforcement doesn't guarantee valid enum values",
        "correct"
      ],
      "ref": "Domain 4 §4.3 enum + other + detail string pattern"
    },
    {
      "id": "D4-004",
      "domain": 4,
      "domainName": "Claude Code for CI",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "explicit-criteria-not-be-conservative",
      "cluster": "",
      "stem": "Your CI review prompt says: 'Be conservative — only flag high-confidence issues.' Developers report that real bugs are being missed while trivial style issues still slip through. What is the root cause and correct fix?",
      "options": [
        "The model needs more few-shot examples of high-confidence bugs to calibrate its internal threshold",
        "Switch to a larger model with better calibration of confidence levels",
        "Add a post-processing step that filters results by a separately-computed confidence score",
        "Replace 'be conservative' with explicit categorical criteria defining exactly which issue types to flag (e.g., null dereference, unhandled exception, resource leak)"
      ],
      "answer": 3,
      "explanation": "'Be conservative' / 'only high-confidence' are meta-instructions about the model's own certainty — they have no stable calibration and suppress recall on recent Claude models. The fix is explicit categorical criteria defining what to flag (Domain 4 §4.1). Few-shot doesn't fix the vague meta-instruction; a larger model doesn't solve calibration; a separate confidence filter adds complexity without addressing root cause.",
      "distractorRationale": [
        "Probabilistic control — few-shot examples can't fix an inherently uncalibrated meta-instruction",
        "Over-engineering — switching models doesn't fix the prompt's reliance on uncalibrated self-confidence",
        "Over-engineering — a separate scoring layer before fixing the underlying vague criteria",
        "correct"
      ],
      "ref": "Domain 4 §4.1 why 'be conservative' fails; exam-strategy principle #1"
    },
    {
      "id": "D4-005",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "easy",
      "concept": "strict-schema-syntax-not-semantics",
      "cluster": "",
      "stem": "Your extraction pipeline uses `strict: true` and reports zero JSON parse errors. However, line items frequently don't sum to the stated invoice total. What does this reveal about strict schemas?",
      "options": [
        "The model needs a larger context window to perform accurate arithmetic",
        "You should switch from strict tool_use to native structured outputs which handle arithmetic validation",
        "Strict schemas eliminate JSON syntax and structure errors but do NOT eliminate semantic errors like incorrect sums",
        "The schema is misconfigured — strict mode should catch arithmetic inconsistencies"
      ],
      "answer": 2,
      "explanation": "This is the critical limitation: strict schemas / native structured outputs guarantee valid JSON, correct types, required fields, and enum compliance — but they cannot validate semantic correctness like sums, right-field placement, or factual accuracy (Domain 4 §4.3). Neither native outputs nor larger windows address this; it requires downstream validation.",
      "distractorRationale": [
        "Over-engineering / non-existent feature — larger context window doesn't improve arithmetic; irrelevant",
        "Non-existent feature — native structured outputs also only guarantee syntax, not semantic correctness",
        "correct",
        "Non-existent feature — strict mode has no arithmetic validation capability"
      ],
      "ref": "Domain 4 §4.3 syntax ≠ semantics; confusable-pairs Domain 4"
    },
    {
      "id": "D4-006",
      "domain": 4,
      "domainName": "Claude Code for CI",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "batch-api-latency-tolerant-50-percent",
      "cluster": "",
      "stem": "Your nightly CI job generates test cases for 50,000 source files. It currently uses the synchronous API sequentially, costing $2,000/night. A teammate suggests switching to the Message Batches API. Which statement is correct?",
      "options": [
        "Batch API is appropriate — it's non-blocking, latency-tolerant work and saves 50% on costs",
        "Batch API guarantees results within 1 hour for jobs under 50,000 requests",
        "Batch API should not be used because results come back in random order and can't be correlated",
        "Batch API is inappropriate because it doesn't support tool use in requests"
      ],
      "answer": 0,
      "explanation": "Nightly test generation is non-blocking, latency-tolerant work — exactly what batch is for, at 50% cost savings. Batch supports tools (including server-side agentic loops). Results use custom_id for correlation regardless of return order. There is no 1-hour guarantee — only a 24-hour ceiling (Domain 4 §4.5).",
      "distractorRationale": [
        "correct",
        "Heuristic guess — 'usually under 1 hour' is typical but NOT guaranteed; only 24h ceiling is guaranteed",
        "Blame the wrong component — results ARE correlatable via custom_id; unordered return is by design",
        "Non-existent feature limitation — batch DOES support tool use and server-side agentic loops"
      ],
      "ref": "Domain 4 §4.5 batch appropriateness; custom_id correlation"
    },
    {
      "id": "D4-007",
      "domain": 4,
      "domainName": "Structured Data Extraction",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "batch-resubmit-non-succeeded-only",
      "cluster": "",
      "stem": "Your batch extraction job processes 80,000 invoices. Results show 2,000 requests with type `errored` and 500 with type `expired`. What is the correct handling strategy?",
      "options": [
        "Mark the 2,500 as permanently failed — expired requests cannot be resubmitted",
        "Collect the `custom_id`s of the 2,500 non-succeeded requests and resubmit only those, chunking any that exceeded context limits",
        "Resubmit all 80,000 requests — partial results may be corrupted",
        "Wait 24 more hours for the expired requests to complete, then resubmit only the errored ones"
      ],
      "answer": 1,
      "explanation": "Non-succeeded results (errored, canceled, expired) are not billed. Collect their custom_ids and resubmit only those with appropriate modifications (e.g., chunking documents that exceeded context limits). You don't resubmit successes; expired means they didn't finish in 24h — they won't magically complete later (Domain 4 §4.5).",
      "distractorRationale": [
        "Silent suppression — expired requests CAN be resubmitted; they're not permanently failed",
        "correct",
        "Over-engineering — resubmitting 80,000 wastes cost; succeeded results are valid",
        "Non-existent feature — expired means the 24h window elapsed; waiting more won't help"
      ],
      "ref": "Domain 4 §4.5 result types & resubmitting only failures"
    },
    {
      "id": "D4-008",
      "domain": 4,
      "domainName": "Claude Code for CI",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "few-shot-consistent-output-format",
      "cluster": "",
      "stem": "Your CI pipeline reviews PRs and occasionally produces inconsistent output format — sometimes JSON, sometimes markdown. Adding detailed format instructions to the prompt hasn't fully resolved it. What is the most effective next step?",
      "options": [
        "Set `tool_choice: {type: \"none\"}` to prevent the model from using tools",
        "Add 2–4 few-shot examples demonstrating the exact desired output format with reasoning",
        "Implement a regex post-processor to convert any non-JSON output to JSON",
        "Switch to a higher-tier model with better instruction following"
      ],
      "answer": 1,
      "explanation": "Few-shot prompting (2–4 examples) is the single most effective technique for getting consistent, correctly-formatted output when instructions alone produce inconsistent results (Domain 4 §4.2). A higher model is over-engineering; regex post-processing is fragile and doesn't fix root cause; tool_choice:none is unrelated to format consistency.",
      "distractorRationale": [
        "Non-existent feature rationale — tool_choice:none prevents tool calls, unrelated to output format",
        "correct",
        "Over-engineering — regex post-processing is fragile and treats the symptom, not the cause",
        "Over-engineering — switching models before trying the most effective prompting technique"
      ],
      "ref": "Domain 4 §4.2 few-shot as top technique for consistency"
    },
    {
      "id": "D4-009",
      "domain": 4,
      "domainName": "Structured Data Extraction",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "strict-true-on-tool-definition-not-choice",
      "cluster": "",
      "stem": "You configure `strict: true` on `tool_choice` to guarantee schema compliance for your extraction tool. Extractions still occasionally violate the schema. What went wrong?",
      "options": [
        "strict: true must be placed on the tool definition (sibling of name/description/input_schema), not on tool_choice",
        "tool_choice doesn't accept a strict parameter — you need to use output_config.format instead",
        "strict: true only works with native structured outputs, not with tool_use",
        "The model version doesn't support strict mode — upgrade to Claude Opus"
      ],
      "answer": 0,
      "explanation": "`strict: true` belongs on the tool definition object (as a sibling of `name`, `description`, and `input_schema`) — NOT on `tool_choice`. Placing it on tool_choice has no effect. This is explicitly called out in Domain 4 §4.3 and the confusable-pairs table.",
      "distractorRationale": [
        "correct",
        "Non-existent feature — tool_choice can accept parameters; the issue is WHERE strict goes, not that it's invalid there",
        "Non-existent feature — strict: true works on tool definitions for tool_use; it's not limited to native outputs",
        "Non-existent feature — strict mode is model-independent; this isn't a version issue"
      ],
      "ref": "Domain 4 §4.3 strict:true on tool definition not tool_choice; confusable-pairs Domain 4"
    },
    {
      "id": "D4-010",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "easy",
      "concept": "tool-choice-any-guarantees-call",
      "cluster": "toolchoice-any-vs-auto",
      "stem": "Your extraction tool uses `tool_choice: {\"type\": \"auto\"}`. For some documents, the model returns a text explanation instead of calling the extraction tool. You need to guarantee structured output on every request. What should you change?",
      "options": [
        "Add a system prompt instruction: 'You MUST always call the extraction tool'",
        "Set `tool_choice: {\"type\": \"any\"}` to force the model to call some tool on every request",
        "Increase max_tokens so the model has room to produce the tool call",
        "Set `tool_choice: {\"type\": \"none\"}` and parse the text output as JSON"
      ],
      "answer": 1,
      "explanation": "tool_choice 'any' forces the model to use some tool — guaranteeing structured output when the document type is unknown. 'auto' allows text responses. A prompt instruction is probabilistic. 'none' prevents tool use entirely. max_tokens is unrelated (Domain 4 §4.3 tool_choice values).",
      "distractorRationale": [
        "Probabilistic control for a hard requirement — prompt instructions have non-zero failure rate",
        "correct",
        "Blame the wrong component — max_tokens doesn't control whether tools are called",
        "Non-existent feature rationale — 'none' prevents ALL tool calls; opposite of the goal"
      ],
      "ref": "Domain 4 §4.3 tool_choice values; confusable-pairs auto vs any"
    },
    {
      "id": "D4-011",
      "domain": 4,
      "domainName": "Claude Code for CI",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "batch-inappropriate-for-blocking-workflows",
      "cluster": "",
      "stem": "A manager proposes switching both (1) the blocking pre-merge code review check and (2) the weekly technical-debt audit report to the Message Batches API to save costs. What is the correct recommendation?",
      "options": [
        "Keep both synchronous — batch API doesn't support the tool calls needed for code review",
        "Batch both — the 50% savings justifies the tradeoff for both workloads",
        "Batch the pre-merge check only — it processes more requests and benefits more from the discount",
        "Batch the weekly audit report only; keep the pre-merge check synchronous"
      ],
      "answer": 3,
      "explanation": "Batch API's up to 24-hour window and no latency SLA make it unsuitable for blocking workflows like pre-merge checks where developers are waiting. The weekly audit is non-blocking and latency-tolerant — ideal for the 50% discount. Batch does support tool calls (Domain 4 §4.5, Sample Q11).",
      "distractorRationale": [
        "Non-existent feature limitation — batch API DOES support tool calls including server-side agentic loops",
        "Over-provisioning — batching a blocking workflow risks unacceptable developer wait times",
        "Blame the wrong component — volume doesn't determine appropriateness; latency sensitivity does",
        "correct"
      ],
      "ref": "Domain 4 §4.5 Sample Q11; batch appropriate vs inappropriate table"
    },
    {
      "id": "D4-012",
      "domain": 4,
      "domainName": "Structured Data Extraction",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "downstream-validation-semantic-errors",
      "cluster": "",
      "stem": "Your contract extraction pipeline sometimes puts the 'effective_date' value into the 'expiration_date' field and vice versa. The JSON is always valid and schema-compliant. How should you address this?",
      "options": [
        "Switch from tool_use to native structured outputs — they handle field placement correctly",
        "Make both date fields required with stricter type constraints",
        "Add strict: true to the tool definition to enforce correct field placement",
        "Add downstream validation that cross-checks extracted dates against document context, with retry-with-feedback on failures"
      ],
      "answer": 3,
      "explanation": "This is a semantic error (wrong value in wrong field), not a structural one. Schemas (strict or native) only guarantee syntax/structure — they cannot validate that content landed in the correct field. The fix is downstream semantic validation with retry-with-feedback for fixable errors (Domain 4 §4.3 syntax≠semantics, §4.4).",
      "distractorRationale": [
        "Non-existent feature — native structured outputs also only guarantee syntax, not semantic correctness",
        "Blame the wrong component — the fields ARE filled with valid dates; the issue is which date goes where",
        "Non-existent feature — strict:true guarantees JSON structure, not semantic field-value correctness",
        "correct"
      ],
      "ref": "Domain 4 §4.3 syntax ≠ semantics; §4.4 validation and retry"
    },
    {
      "id": "D4-013",
      "domain": 4,
      "domainName": "Claude Code for CI",
      "scenario": "Structured Data Extraction",
      "difficulty": "easy",
      "concept": "self-review-retained-reasoning-bias",
      "cluster": "",
      "stem": "Your CI review system uses a single Claude instance to both generate code suggestions and then review its own suggestions for correctness. Reviews rarely catch errors in the suggestions. Why?",
      "options": [
        "The same instance retains its own reasoning context from generation, biasing it toward confirming its earlier conclusions",
        "The model needs explicit 'reviewer' role instructions to switch behavior",
        "Few-shot examples of self-correction would fix this limitation",
        "The model's context window is too small to hold both the generation and review"
      ],
      "answer": 0,
      "explanation": "Self-review by the same instance is weak because it retains the reasoning that produced the original answer and tends to confirm rather than challenge its conclusions. The fix is an independent review instance with no prior reasoning context (Domain 4 §4.6).",
      "distractorRationale": [
        "correct",
        "Probabilistic control — role instructions don't eliminate the fundamental bias of self-review",
        "Probabilistic control — few-shot can't overcome the structural limitation of retained reasoning",
        "Blame the wrong component — context size isn't the issue; reasoning carry-over is"
      ],
      "ref": "Domain 4 §4.6 self-review limitation; confusable-pairs independent review vs self-review"
    },
    {
      "id": "D4-014",
      "domain": 4,
      "domainName": "Structured Data Extraction",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "few-shot-varied-document-structures",
      "cluster": "",
      "stem": "Your extraction handles invoices from 200+ vendors with varied formats. Some have inline totals, others have summary tables, others bury amounts in paragraphs. Instructions alone produce inconsistent extractions. What is the highest-leverage improvement?",
      "options": [
        "Switch to native structured outputs which handle format variation automatically",
        "Add 3–5 few-shot examples showing varied document structures with reasoning for extraction decisions",
        "Implement a pre-processing OCR normalization step to standardize all formats before extraction",
        "Build a vendor-specific template system with custom prompts per vendor"
      ],
      "answer": 1,
      "explanation": "Few-shot examples demonstrating varied document structures (inline vs table vs paragraph) with reasoning teach the model the principle of extraction regardless of format — enabling generalization to novel layouts (Domain 4 §4.2). Vendor-specific templates don't scale; OCR normalization is over-engineering; native outputs don't handle semantic format variation.",
      "distractorRationale": [
        "Non-existent feature — native structured outputs guarantee JSON structure, not extraction from varied formats",
        "correct",
        "Over-engineering — format variation is semantic, not OCR; the model handles varied text fine",
        "Over-engineering — 200+ vendor templates is unmaintainable and doesn't generalize"
      ],
      "ref": "Domain 4 §4.2 few-shot for varied document structures and generalization"
    },
    {
      "id": "D4-015",
      "domain": 4,
      "domainName": "Claude Code for CI",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "multi-pass-avoids-attention-dilution",
      "cluster": "",
      "stem": "Your CI system reviews a 14-file PR in a single pass. Output is inconsistent — deep analysis on some files, surface-level on others, and contradictory findings across files. What is the correct architectural fix?",
      "options": [
        "Split into focused per-file analysis passes plus a separate cross-file integration pass",
        "Run the same single-pass review 3 times and take consensus findings",
        "Use a model with a larger context window to ensure all files fit comfortably",
        "Require developers to split PRs into smaller chunks of at most 3 files"
      ],
      "answer": 0,
      "explanation": "Single-pass review of many files causes attention dilution — inconsistent depth and contradictions. The fix is multi-pass: per-file local analysis passes (deep, focused) plus a separate cross-file integration pass for data-flow issues (Domain 4 §4.6, Sample Q12).",
      "distractorRationale": [
        "correct",
        "Over-engineering — 3-run consensus would suppress real bugs caught intermittently by only 1 run",
        "Larger context window 'fixes' attention — bigger window ≠ better attention quality (exam-strategy archetype)",
        "Blame the wrong component — shifts burden to developers; doesn't fix the tool's architectural flaw"
      ],
      "ref": "Domain 4 §4.6 multi-pass review; Sample Q12; exam-strategy archetype"
    },
    {
      "id": "D4-016",
      "domain": 4,
      "domainName": "Structured Data Extraction",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "batch-submit-windows-for-sla",
      "cluster": "",
      "stem": "Your batch extraction job needs results within a 30-hour SLA. Each batch takes up to 24 hours in the worst case. How should you schedule submissions to guarantee the SLA?",
      "options": [
        "Run synchronously instead — batch cannot meet time-bounded SLAs",
        "Submit in windows every 4–6 hours so any batch's 24-hour ceiling still lands before the 30-hour deadline",
        "Submit with the `priority: high` parameter to ensure faster processing",
        "Submit once at the start — 24 hours leaves 6 hours of margin"
      ],
      "answer": 1,
      "explanation": "Always size to the 24-hour worst-case ceiling. Submitting in windows (every 4–6 hours) ensures any individual batch's 24h max still completes within the 30h SLA with margin. A single submission with only 6h margin has no room for resubmission of failures. There's no priority parameter. Synchronous would work but loses the 50% discount (Domain 4 §4.5).",
      "distractorRationale": [
        "Over-engineering — synchronous loses 50% savings; windowed batching can meet the SLA",
        "correct",
        "Non-existent feature — there is no 'priority: high' parameter for the Batch API",
        "Heuristic guess on ambiguity — 6h margin allows no room for failure resubmission or variance"
      ],
      "ref": "Domain 4 §4.5 calculating submission frequency for an SLA"
    },
    {
      "id": "D4-017",
      "domain": 4,
      "domainName": "Claude Code for CI",
      "scenario": "Structured Data Extraction",
      "difficulty": "easy",
      "concept": "explicit-criteria-replace-vague-instruction",
      "cluster": "",
      "stem": "Your CI prompt instructs: 'Check that code comments are accurate.' Reviews flag comments that are merely incomplete (e.g., 'Fetch the config' for a function that also validates). Developers dismiss these as noise. What is the correct fix?",
      "options": [
        "Replace the vague instruction with an explicit criterion: 'Flag a comment ONLY when the behavior it claims contradicts the actual behavior of the code it describes'",
        "Add 'be more conservative — only flag high-confidence inaccuracies' to the prompt",
        "Add sentiment analysis to filter out findings that developers are likely to dismiss",
        "Remove all comment-checking — it's inherently unreliable"
      ],
      "answer": 0,
      "explanation": "The vague 'check accuracy' instruction conflates incompleteness with contradiction. An explicit categorical criterion ('flag only when claimed behavior contradicts actual behavior') correctly scopes what to flag and eliminates the false positives from incomplete-but-not-wrong comments (Domain 4 §4.1 explicit criteria table).",
      "distractorRationale": [
        "correct",
        "Probabilistic control — 'be conservative' suppresses recall and drifts between runs (§4.1)",
        "Over-engineering / confidence-as-proxy — sentiment analysis is uncalibrated and adds unnecessary ML infra",
        "Silent suppression — disabling the entire category loses real value; tighten criteria instead"
      ],
      "ref": "Domain 4 §4.1 explicit categorical criteria; anti-pattern table"
    },
    {
      "id": "D4-018",
      "domain": 4,
      "domainName": "Structured Data Extraction",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "native-output-vs-strict-tool-both-syntax",
      "cluster": "",
      "stem": "Your team debates whether to use native structured outputs (`output_config.format`) or classic `tool_use` with a JSON schema for their extraction pipeline. The pipeline already uses tools for other purposes (database lookups, enrichment). Which statement correctly distinguishes the two approaches?",
      "options": [
        "strict: true on tool_use provides stronger guarantees than output_config.format because it also validates tool ordering",
        "Native structured outputs replace tool_use entirely — you cannot use both in the same request",
        "Native structured outputs constrain the model's response output via constrained decoding; strict tool_use constrains tool input parameters — both guarantee syntax, neither guarantees semantics",
        "Native structured outputs validate semantic correctness while tool_use only validates syntax"
      ],
      "answer": 2,
      "explanation": "Native structured outputs (output_config.format) constrain the response itself via constrained decoding. Strict tool_use (strict:true on the tool definition) constrains the tool's input parameters. Both guarantee JSON syntax/structure compliance; neither validates semantic correctness. They can coexist — native outputs for the response shape, tools for actions (Domain 4 §4.3).",
      "distractorRationale": [
        "Non-existent feature — neither approach validates tool ordering; that's an orchestration concern",
        "Non-existent feature — you CAN use both native structured outputs and tool_use in the same request",
        "correct",
        "Non-existent feature — native structured outputs guarantee syntax only, same as strict tool_use"
      ],
      "ref": "Domain 4 §4.3 native structured outputs vs strict tool_use; confusable-pairs"
    },
    {
      "id": "D4-019",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "prefill",
      "cluster": "",
      "stem": "Your extraction pipeline occasionally produces a preamble like 'Here is the extracted data:' before the JSON output, breaking your parser. You want to guarantee the response starts with a JSON object. What is the correct technique?",
      "options": [
        "Set temperature to 0 to eliminate creative preambles",
        "Pre-fill the assistant turn with the opening brace `{` so the model continues from valid JSON",
        "Add a system prompt instruction: 'Always respond with raw JSON only, no preamble'",
        "Use a regex post-processor to strip any text before the first `{`"
      ],
      "answer": 1,
      "explanation": "Prefilling the assistant turn (providing the start of the assistant message, e.g. '{') forces the model to continue from that point, guaranteeing no preamble. System prompt instructions are probabilistic; temperature doesn't eliminate preambles; regex post-processing is fragile and treats the symptom.",
      "distractorRationale": [
        "Blame the wrong component — temperature controls randomness, not structural compliance",
        "correct",
        "Probabilistic control for a hard requirement — prompt instructions have non-zero failure rate",
        "Over-engineering — fragile workaround that doesn't fix root cause; breaks on nested JSON in text"
      ],
      "ref": "Domain 4 §4.3 prefill technique; platform.claude.com prompt engineering"
    },
    {
      "id": "D4-020",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "few-shot-reasoning-examples",
      "cluster": "",
      "stem": "Your CI review system flags code patterns inconsistently — sometimes flagging acceptable patterns as bugs, other times missing real issues of the same category. Adding more prose instructions hasn't helped. What is the highest-value addition to the prompt?",
      "options": [
        "Add a confidence threshold so only high-certainty flags are reported",
        "Increase the number of prose rules from 10 to 25 to cover more edge cases",
        "Add few-shot examples that show the reasoning for WHY a pattern is flagged or not — including an acceptable-vs-genuine-issue pair",
        "Deploy a separate ML classifier trained on historical flag decisions"
      ],
      "answer": 2,
      "explanation": "The highest-value few-shot examples demonstrate reasoning for choosing one action over plausible alternatives, plus acceptable-vs-genuine-issue pairs that teach the decision boundary. This enables generalization to novel patterns. More prose rules add complexity without fixing inconsistency; confidence thresholds are uncalibrated; a classifier is over-engineering (Domain 4 §4.2).",
      "distractorRationale": [
        "Sentiment/confidence as proxy — model confidence is poorly calibrated (exam-strategy archetype)",
        "Over-engineering — more prose rules increase complexity; few-shot with reasoning is more effective",
        "correct",
        "Over-engineering — deploying separate ML infra before trying the most effective prompting technique"
      ],
      "ref": "Domain 4 §4.2 reasoning examples and acceptable-vs-genuine-issue pairs"
    },
    {
      "id": "D4-021",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "tool_choice-forced-specific-tool",
      "cluster": "",
      "stem": "Your extraction pipeline has two tools: `extract_metadata` (gets title, type, date) and `enrich_entity` (resolves entity references). The model sometimes calls `enrich_entity` first, causing failures because it lacks the metadata context. How do you enforce the correct ordering?",
      "options": [
        "Add a system prompt: 'Always call extract_metadata before enrich_entity'",
        "Add `strict: true` to both tool definitions — strict mode enforces call ordering",
        "Use `tool_choice: {\"type\": \"tool\", \"name\": \"extract_metadata\"}` on the first turn to force that specific tool, then switch to auto for subsequent turns",
        "Consolidate both tools into a single `extract_and_enrich` tool to eliminate ordering issues"
      ],
      "answer": 2,
      "explanation": "tool_choice with type 'tool' and a specific name forces the model to call that exact tool. Use it on the first request to guarantee extract_metadata runs first, then switch to auto for subsequent turns. Prompt instructions are probabilistic; consolidation loses modularity; strict:true guarantees schema compliance, not call ordering (Domain 4 §4.3 tool_choice values).",
      "distractorRationale": [
        "Probabilistic control for a hard requirement — prompt-based ordering has non-zero failure rate",
        "Non-existent feature — strict:true guarantees input schema compliance, not tool invocation order",
        "correct",
        "Over-engineering — consolidation loses clean separation and makes each tool harder to test/maintain"
      ],
      "ref": "Domain 4 §4.3 tool_choice forced specific tool; confusable-pairs any vs forced"
    },
    {
      "id": "D4-022",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "batch-custom-id-ordering",
      "cluster": "",
      "stem": "Your batch job processes 5,000 contracts. You write results to a database keyed by contract ID. A junior developer proposes using array position to match results back to inputs since 'they come back in the same order.' Is this correct?",
      "options": [
        "No — batch results arrive in ANY order; you must match by the `custom_id` field on each result",
        "Yes, but only if you set `ordered: true` in the batch creation request",
        "Yes — batch results are returned in submission order for deterministic processing",
        "No — batch results are returned in reverse order (last submitted, first returned)"
      ],
      "answer": 0,
      "explanation": "Batch API results come back in ANY order — never rely on position. Each result carries the custom_id you assigned at submission, which is the only reliable way to correlate responses back to inputs (Domain 4 §4.5).",
      "distractorRationale": [
        "correct",
        "Non-existent feature — there is no 'ordered: true' parameter in the Batch API",
        "Non-existent feature — batch results have no guaranteed ordering whatsoever",
        "Non-existent feature — there is no reverse-order guarantee either"
      ],
      "ref": "Domain 4 §4.5 custom_id correlates request↔response; results unordered"
    },
    {
      "id": "D4-023",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "batch-server-side-tool-loop",
      "cluster": "",
      "stem": "Your batch extraction job includes requests that use a server-side web_search tool to verify extracted company addresses. A colleague claims this won't work because 'batch doesn't support multi-turn tool calling.' Is the colleague correct?",
      "options": [
        "No — server-side tools (web search, code execution, MCP) run the full agentic loop within batch; the limitation is only on client-side round-trips",
        "Yes — batch requests cannot use any tools; remove the web_search dependency",
        "No — batch supports tool calling but only for a single tool call per request, not multi-turn",
        "Yes — the colleague is correct; batch does not support any form of tool calling"
      ],
      "answer": 0,
      "explanation": "The Batch API runs the full server-side agentic loop — all server tools (web search, web fetch, code execution, MCP connectors) work with multiple iterations per turn. The limitation is client-side round-trips: you can't have your own code execute a tool mid-request and feed results back within one batched request (Domain 4 §4.5).",
      "distractorRationale": [
        "correct",
        "Non-existent feature limitation — batch DOES support tools, including server-side agentic loops",
        "Non-existent feature limitation — server-side tools can execute multiple turns within one batch request",
        "Non-existent feature limitation — same as above; batch fully supports server-side tools"
      ],
      "ref": "Domain 4 §4.5 server-side tools run full agentic loop in batch"
    },
    {
      "id": "D4-024",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "confidence-routing",
      "cluster": "",
      "stem": "Your CI system generates code review findings. Some findings are straightforward (unused imports), while others require human judgment (architectural concerns). How should you design the output to enable appropriate routing?",
      "options": [
        "Have the model self-report a confidence level alongside each finding, then route: high-confidence auto-applies, low-confidence escalates to human review",
        "Send all findings to humans — automated application is too risky",
        "Use sentiment analysis on the finding text to determine complexity",
        "Hard-code a list of finding types that always go to humans vs always auto-apply"
      ],
      "answer": 0,
      "explanation": "Confidence self-reports for calibrated routing: run verification passes where the model reports confidence alongside each finding, then route on it — high-confidence auto-applies, low-confidence escalates. This is distinct from using confidence as a hard filter (which suppresses recall). Hard-coded lists don't adapt; sending all to humans defeats automation; sentiment is irrelevant (Domain 4 §4.6).",
      "distractorRationale": [
        "correct",
        "Over-engineering — defeats the purpose of automation; proportionate routing is the goal",
        "Sentiment/confidence-as-proxy — sentiment of finding text is unrelated to whether it needs human review",
        "Over-engineering — static lists can't adapt to novel finding types or nuanced cases"
      ],
      "ref": "Domain 4 §4.6 confidence self-reports for calibrated routing"
    },
    {
      "id": "D4-025",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "self-correction-fields",
      "cluster": "",
      "stem": "Your invoice extraction sometimes produces line items that don't sum to the stated total. The JSON is schema-valid. What schema design enables automatic detection of these discrepancies?",
      "options": [
        "Use native structured outputs which validate arithmetic consistency",
        "Add a `valid: true/false` field and instruct the model to set it to false when uncertain",
        "Add `strict: true` to catch arithmetic errors at generation time",
        "Extract both `stated_total` and `calculated_total` as separate fields plus a `conflict_detected` boolean to surface inconsistencies"
      ],
      "answer": 3,
      "explanation": "Self-correction fields: extract both stated_total (what the document says) and calculated_total (sum of line items) as separate fields, with a conflict_detected boolean. This surfaces discrepancies for downstream handling without requiring the model to do reliable arithmetic internally. Neither strict:true nor native outputs validate arithmetic (Domain 4 §4.4).",
      "distractorRationale": [
        "Non-existent feature — native structured outputs guarantee syntax only, not arithmetic validation",
        "Probabilistic control — a 'valid' boolean based on model uncertainty is poorly calibrated",
        "Non-existent feature — strict:true guarantees JSON structure, not arithmetic correctness",
        "correct"
      ],
      "ref": "Domain 4 §4.4 self-correction flows; stated_total vs calculated_total pattern"
    },
    {
      "id": "D4-026",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "detected-pattern-dismissal-analysis",
      "cluster": "",
      "stem": "Developers dismiss 40% of your CI findings. You want to systematically identify which code patterns produce dismissals so you can refine criteria. What schema addition enables this analysis?",
      "options": [
        "Add sentiment analysis of the finding text to predict developer reactions",
        "Log all findings to a database and use a separate ML model to predict dismissals",
        "Add a `dismissed: boolean` field that the model predicts before showing the finding",
        "Add a `detected_pattern` field that records which code construct triggered each finding, enabling systematic analysis of dismissal patterns"
      ],
      "answer": 3,
      "explanation": "A detected_pattern field tracks which code constructs trigger findings. When correlated with developer dismissals downstream, you can systematically identify which patterns produce noise and refine criteria for those specific constructs (Domain 4 §4.4). Predicting dismissals before showing defeats the purpose; separate ML is over-engineering; sentiment is irrelevant.",
      "distractorRationale": [
        "Sentiment/confidence-as-proxy — finding text sentiment doesn't predict developer dismissal patterns",
        "Over-engineering — a separate ML model before using simple structured output to enable analysis",
        "Probabilistic control — having the model predict dismissals pre-filters genuinely useful findings",
        "correct"
      ],
      "ref": "Domain 4 §4.4 detected_pattern fields for dismissal analysis"
    },
    {
      "id": "D4-027",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "easy",
      "concept": "format-normalization-rules",
      "cluster": "",
      "stem": "Your extraction pipeline receives invoices with dates in varied formats: '03/15/2024', 'March 15, 2024', '2024-03-15', '15.03.2024'. Extracted dates are inconsistent, breaking downstream systems that expect ISO 8601. What is the correct approach?",
      "options": [
        "Use a date-parsing library to pre-process all documents before extraction",
        "Include format-normalization rules in the prompt alongside the strict output schema specifying that all dates must be emitted as YYYY-MM-DD",
        "Make the date field accept any string format and normalize in the database layer",
        "Add a regex-based date normalizer in post-processing to convert all formats to ISO 8601"
      ],
      "answer": 1,
      "explanation": "Include format-normalization rules in the prompt alongside strict schemas to handle inconsistent source formatting. The model normalizes at extraction time — no additional processing pipeline needed. Regex/library pre-processing is over-engineering; accepting any format pushes complexity downstream (Domain 4 §4.3 schema design patterns).",
      "distractorRationale": [
        "Over-engineering — pre-processing the source is unnecessary; the model handles format variation natively",
        "correct",
        "Silent suppression — pushing normalization downstream creates fragility and inconsistency",
        "Over-engineering — adds a separate processing step when the model can normalize during extraction"
      ],
      "ref": "Domain 4 §4.3 format-normalization rules in prompt alongside strict schemas"
    },
    {
      "id": "D4-028",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "unclear-enum-value",
      "cluster": "",
      "stem": "Your contract extraction classifies contract type as one of: `employment`, `nda`, `services`, `other`. Some documents are ambiguous — they could be either an NDA or a services agreement depending on interpretation. Extractions inconsistently pick one or the other. What schema improvement addresses this?",
      "options": [
        "Add retry-with-feedback to re-prompt when the model picks the wrong category",
        "Add an `unclear` value to the enum for genuinely ambiguous cases, plus a nullable `classification_notes` field explaining the ambiguity",
        "Require the model to output a confidence score alongside the classification and filter low-confidence results",
        "Remove the enum constraint and let the model output free-text classification"
      ],
      "answer": 1,
      "explanation": "Adding 'unclear' to the enum gives the model a legitimate path for genuinely ambiguous cases rather than forcing a potentially wrong classification. A classification_notes field captures the reasoning for human review. Free-text loses structure; retry can't resolve genuine ambiguity; confidence scores are poorly calibrated (Domain 4 §4.3 enum + other + unclear).",
      "distractorRationale": [
        "Retry ineffective for absent info — genuine ambiguity isn't a format error retry can fix",
        "correct",
        "Sentiment/confidence-as-proxy — model confidence for classification is poorly calibrated",
        "Silent suppression — removing the enum loses the structural guarantee of structured output"
      ],
      "ref": "Domain 4 §4.3 enum design: add 'unclear' for ambiguous cases"
    },
    {
      "id": "D4-029",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "easy",
      "concept": "additionalProperties-false",
      "cluster": "",
      "stem": "Your extraction schema defines exactly 5 fields. Occasionally the model invents a 6th field like `notes` or `comments` that your downstream parser doesn't expect, causing errors. What schema property prevents this?",
      "options": [
        "Use `strict: true` which automatically prevents additional fields",
        "Add a system prompt instruction: 'Do not add any fields not in the schema'",
        "Set `\"additionalProperties\": false` in the schema to reject any fields not explicitly defined",
        "Add a post-processing step that strips unknown fields before parsing"
      ],
      "answer": 2,
      "explanation": "Setting additionalProperties: false in the JSON schema explicitly prevents any fields beyond those defined in 'properties'. This is a structural guarantee enforced at generation time. Prompt instructions are probabilistic; while strict:true does enforce the schema (which should include additionalProperties:false), the specific schema property doing this work is additionalProperties:false; post-processing is a workaround.",
      "distractorRationale": [
        "Heuristic guess — strict:true enforces the schema but the specific mechanism is additionalProperties:false IN the schema",
        "Probabilistic control — prompt instructions have non-zero failure rate for structural requirements",
        "correct",
        "Over-engineering — post-processing treats the symptom instead of preventing the issue structurally"
      ],
      "ref": "Domain 4 §4.3 schema design; additionalProperties: false"
    },
    {
      "id": "D4-030",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "batch-unsupported-features",
      "cluster": "",
      "stem": "Your team uses the synchronous API with `stream: true` for real-time CI feedback as code is reviewed. They want to migrate to batch for cost savings on a non-blocking nightly audit that reuses the same prompts. What must change in the batch requests?",
      "options": [
        "Switch from tool_use to native structured outputs — batch doesn't support tools",
        "Nothing — batch supports all the same parameters as the synchronous API",
        "Add a `callback_url` parameter so batch can stream results back as they complete",
        "Remove `stream: true` — batch does not support streaming or the `speed` parameter"
      ],
      "answer": 3,
      "explanation": "The Batch API does not support `stream: true` or the `speed` (fast mode) parameter. These must be removed from batch requests. Batch supports most other Messages API features including tools, vision, system prompts, multi-turn, and extended thinking. There is no callback_url mechanism (Domain 4 §4.5).",
      "distractorRationale": [
        "Non-existent feature limitation — batch DOES support tool_use including server-side agentic loops",
        "Non-existent feature — batch does NOT support all parameters; stream and speed are excluded",
        "Non-existent feature — there is no callback_url parameter; results are polled via the API",
        "correct"
      ],
      "ref": "Domain 4 §4.5 batch: not supported: stream:true, speed"
    },
    {
      "id": "D4-031",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "batch-limits-retention",
      "cluster": "",
      "stem": "Your team plans a quarterly batch extraction of 150,000 documents. They plan to submit all documents in a single batch and retrieve results after 48 hours. What problems will they encounter?",
      "options": [
        "The batch will be rejected — the limit is 100,000 requests OR 256 MB per batch; they must split into multiple batches",
        "The batch will succeed but results will be corrupted due to exceeding the memory limit",
        "No problems — the Batch API supports up to 500,000 requests per batch",
        "The batch will fail because results expire after 24 hours"
      ],
      "answer": 0,
      "explanation": "Batch API limits are 100,000 requests OR 256 MB per batch, whichever comes first. 150,000 documents exceeds the 100K request limit and must be split into multiple batches. Results are available for 29 days (not 24 hours), so the 48-hour retrieval plan is fine. There's no 500K limit (Domain 4 §4.5).",
      "distractorRationale": [
        "correct",
        "Non-existent feature — exceeding limits causes rejection, not corruption",
        "Non-existent feature — the hard limit is 100,000 requests per batch, not 500,000",
        "Blame the wrong component — results are retained 29 days, not 24 hours; the limit is on submission size"
      ],
      "ref": "Domain 4 §4.5 batch limits: 100K requests / 256 MB; results available 29 days"
    },
    {
      "id": "D4-032",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "batch-pause-turn-continuation",
      "cluster": "",
      "stem": "Your batch extraction job uses server-side tools. Some results return with `stop_reason: \"pause_turn\"` instead of `end_turn`. What does this indicate and how should you handle it?",
      "options": [
        "The request timed out — resubmit the entire batch with a longer timeout parameter",
        "The model encountered an error — mark these as failed and investigate the prompts",
        "The batch worker ran out of capacity — wait and the results will complete automatically",
        "The server-side agentic loop paused mid-execution — continue it by submitting a follow-up request with the conversation so far"
      ],
      "answer": 3,
      "explanation": "When a batch result returns stop_reason 'pause_turn', the server-side agentic loop paused mid-execution (e.g., hit an iteration limit). Continue it by submitting a follow-up request that includes the conversation context so far. It's not a timeout, error, or capacity issue (Domain 4 §4.5).",
      "distractorRationale": [
        "Non-existent feature — there is no timeout parameter; pause_turn is a deliberate pause, not a timeout",
        "Blame the wrong component — pause_turn is not an error; it's a normal flow-control signal",
        "Non-existent feature — paused results won't auto-complete; they require explicit continuation",
        "correct"
      ],
      "ref": "Domain 4 §4.5 pause_turn in batch → continue in follow-up request"
    },
    {
      "id": "D4-033",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "severity-anchored-examples",
      "cluster": "",
      "stem": "Your CI review prompt defines severity levels as: CRITICAL='very serious issues', HIGH='important bugs', LOW='minor concerns'. Reviews assign inconsistent severities — the same pattern gets HIGH in one PR and LOW in another. What fixes this?",
      "options": [
        "Anchor each severity level to a concrete code example the model can pattern-match against",
        "Add a separate severity-classification model that normalizes severities after generation",
        "Add 'be consistent with severity assignments' to the system prompt",
        "Remove severity levels — just flag or don't flag, binary is more consistent"
      ],
      "answer": 0,
      "explanation": "Anchoring severity levels to concrete code examples (e.g., CRITICAL = SQL injection pattern, HIGH = unchecked null dereference, LOW = fragile but working code) gives the model a stable reference for pattern-matching. Vague adjective-based levels drift between runs. A separate model is over-engineering; binary loses useful granularity; meta-instructions about consistency don't provide the concrete anchors needed (Domain 4 §4.1).",
      "distractorRationale": [
        "correct",
        "Over-engineering — adding a separate model before fixing the prompt's vague definitions",
        "Probabilistic control — 'be consistent' is a vague meta-instruction with no concrete anchor",
        "Silent suppression — binary removes useful severity information that enables routing/prioritization"
      ],
      "ref": "Domain 4 §4.1 explicit severity criteria with concrete code examples"
    },
    {
      "id": "D4-034",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "easy",
      "concept": "few-shot-tag-delimitation",
      "cluster": "",
      "stem": "You add few-shot examples to your extraction prompt but the model sometimes confuses example content with live input, producing outputs that copy from the examples rather than the actual document. What structural fix prevents this?",
      "options": [
        "Add 'The following are examples only — do not copy from them' as an instruction",
        "Move examples to the system prompt where they can't be confused with user input",
        "Reduce the number of examples to minimize confusion surface area",
        "Wrap examples in explicit XML tags like `<examples><example>...</example></examples>` to clearly delimit them from the live input"
      ],
      "answer": 3,
      "explanation": "Wrapping examples in explicit tags (e.g., <examples>) clearly delimits them from live input, preventing the model from treating example content as part of the actual document. System prompt placement doesn't inherently solve delimitation; reducing examples loses their benefit; meta-instructions are probabilistic (Domain 4 §4.2 example structure).",
      "distractorRationale": [
        "Probabilistic control — instructions about not copying are unreliable without structural boundaries",
        "Blame the wrong component — system prompt placement doesn't structurally separate example from input",
        "Silent suppression — fewer examples reduces effectiveness without fixing the structural problem",
        "correct"
      ],
      "ref": "Domain 4 §4.2 wrap examples in tags for clear delimitation"
    },
    {
      "id": "D4-035",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "retry-boundary-structural-vs-absent",
      "cluster": "",
      "stem": "Your extraction pipeline has a retry-with-feedback loop. For document A, retry successfully corrects a malformed date from '2024/13/01' to '2024-01-13'. For document B, retry keeps hallucinating a 'purchase_order_number' that doesn't exist in the source. What explains the different outcomes?",
      "options": [
        "Add few-shot examples of purchase order numbers to help the model find them",
        "Document B needs more retries — increase the retry count from 3 to 10",
        "The model version handles dates better than alphanumeric IDs — switch to a newer model for document B",
        "Retry-with-feedback is effective for format/structural errors (document A) but ineffective when information is genuinely absent — it pushes the model to hallucinate (document B). The fix for B is a nullable field."
      ],
      "answer": 3,
      "explanation": "This tests the critical retry boundary: retry-with-feedback effectively fixes format/structural errors (the model can re-emit correctly). But when information is genuinely absent from the source, retry just pressures the model to hallucinate a value. The correct design for potentially-absent fields is nullable, not retry (Domain 4 §4.4).",
      "distractorRationale": [
        "Probabilistic control — few-shot can't help find data that doesn't exist in the source document",
        "Over-engineering — more retries amplify hallucination pressure when info is absent; it won't appear",
        "Blame the wrong component — this isn't a model capability issue; it's a fundamental absence of data",
        "correct"
      ],
      "ref": "Domain 4 §4.4 retry effective for structural errors, useless for absent info"
    },
    {
      "id": "D4-036",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "batch-sample-refinement",
      "cluster": "",
      "stem": "You're about to batch-process 90,000 code files for documentation quality assessment. The prompt is untested at scale. What should you do before submitting the full batch?",
      "options": [
        "Split into 9 batches of 10,000 and process sequentially to limit blast radius",
        "Use prompt refinement on a representative sample set before batch-processing the full volume to maximize first-pass success",
        "Submit the full batch immediately — you can resubmit failures for free since non-succeeded results aren't billed",
        "Run the full batch with `dry_run: true` to validate prompts without incurring cost"
      ],
      "answer": 1,
      "explanation": "Use prompt refinement on a sample set before batch-processing large volumes. This maximizes first-pass success and reduces iterative resubmission costs. While non-succeeded results aren't billed, the time cost of resubmission and the 24h window make first-pass optimization valuable. There's no dry_run parameter; sequential splitting doesn't fix prompt quality (Domain 4 §4.5).",
      "distractorRationale": [
        "Over-engineering — splitting doesn't fix the underlying prompt quality issue; you'll fail at each split",
        "correct",
        "Heuristic guess — while non-succeeded aren't billed, wasted time and 24h windows make refinement worthwhile",
        "Non-existent feature — there is no 'dry_run: true' parameter in the Batch API"
      ],
      "ref": "Domain 4 §4.5 refine on sample set before batch-processing large volumes"
    },
    {
      "id": "D4-037",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "multi-pass-cross-file-integration",
      "cluster": "",
      "stem": "Your CI system runs per-file review passes that catch local issues well. But it misses bugs where a function in file A returns a nullable value that file B dereferences without a null check. What architectural addition addresses this?",
      "options": [
        "Add few-shot examples of cross-file bugs to each per-file pass",
        "Increase context window size to fit all files in a single pass",
        "Run all per-file passes in parallel and merge findings — cross-file issues will emerge from the merged set",
        "Add a separate cross-file integration pass that receives summaries from per-file passes and analyzes cross-file data flow"
      ],
      "answer": 3,
      "explanation": "The multi-pass architecture: per-file local passes catch local issues, then a separate cross-file integration pass analyzes data flow across file boundaries (function signatures, return types, shared state). A larger window doesn't fix attention quality; per-file passes can't see other files' code; merging local findings doesn't surface cross-file data flow (Domain 4 §4.6).",
      "distractorRationale": [
        "Blame the wrong component — per-file passes literally cannot see other files; examples don't help",
        "Larger context window 'fixes' attention — bigger window ≠ better attention quality for cross-file analysis",
        "Silent suppression — merging local findings can't discover issues requiring cross-file data flow analysis",
        "correct"
      ],
      "ref": "Domain 4 §4.6 multi-pass: per-file local + cross-file integration pass"
    },
    {
      "id": "D4-038",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "tool_choice-none",
      "cluster": "",
      "stem": "Your pipeline normally uses tools for extraction. For one specific step, you need Claude to produce a natural-language summary of the document WITHOUT calling any tools — but the tools are still defined in the request for use in later turns. How do you prevent tool calls for this specific request?",
      "options": [
        "Set `tool_choice: {\"type\": \"auto\"}` — the model will choose not to call tools for a summary request",
        "Set `tool_choice: {\"type\": \"none\"}` to prevent tool use while keeping tools defined",
        "Add a system prompt instruction: 'Do not use any tools for this request'",
        "Remove all tools from this specific request and re-add them later"
      ],
      "answer": 1,
      "explanation": "tool_choice 'none' explicitly prevents the model from using any tools, even though they remain defined in the request. This is the deterministic control. Removing tools works but is cumbersome if the same client context carries forward; prompt instructions are probabilistic; 'auto' might still call tools if the model decides to (Domain 4 §4.3 tool_choice values).",
      "distractorRationale": [
        "Heuristic guess — auto means the model MIGHT call tools; it doesn't guarantee it won't",
        "correct",
        "Probabilistic control — prompt instructions have non-zero failure rate for preventing tool calls",
        "Over-engineering — removing and re-adding tools is unnecessary when tool_choice:none exists"
      ],
      "ref": "Domain 4 §4.3 tool_choice: none prevents tool use"
    },
    {
      "id": "D4-039",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "batch-not-billed-failures",
      "cluster": "",
      "stem": "Your batch job of 10,000 requests completes. Results: 9,200 succeeded, 500 errored, 200 expired, 100 canceled. How are you billed?",
      "options": [
        "You are billed for 50% of all requests due to the batch discount structure",
        "You are billed only for the 9,200 succeeded requests — errored, expired, and canceled results are not billed",
        "You are billed for succeeded and errored (9,700) but not expired or canceled",
        "You are billed for all 10,000 requests since they were submitted"
      ],
      "answer": 1,
      "explanation": "Non-succeeded results (errored, canceled, expired) are not billed. You only pay for the 9,200 succeeded requests at the 50% batch discount rate. This makes resubmission of failures cost-effective (Domain 4 §4.5).",
      "distractorRationale": [
        "Non-existent feature — the 50% discount applies to per-token pricing on succeeded results, not to request count",
        "correct",
        "Non-existent feature — errored results are also not billed, same as expired and canceled",
        "Non-existent feature — billing is per-succeeded-result, not per-submitted-request"
      ],
      "ref": "Domain 4 §4.5 not billed for non-succeeded results"
    },
    {
      "id": "D4-040",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "independent-review-fresh-context",
      "cluster": "",
      "stem": "Your CI pipeline generates code then reviews it in the same API session (same message history). The review consistently misses issues that human reviewers catch easily. A colleague suggests using extended thinking to improve review depth. Will this help?",
      "options": [
        "No — the fundamental problem is retained reasoning context from generation; even with extended thinking, the same instance is biased. Use a separate, independent review instance with no prior generation context.",
        "Yes — extended thinking enables the model to simulate a fresh perspective on its own output",
        "No — the problem is context window size; the generation fills the window leaving no room for review",
        "Yes — extended thinking gives the model more reasoning steps to find issues it missed"
      ],
      "answer": 0,
      "explanation": "Self-review limitation: the same instance retains its reasoning context from generation and tends to confirm its earlier conclusions rather than genuinely re-examine them — even with extended thinking. The fix is an independent review instance (fresh context, no prior generation reasoning). This is a structural limitation, not a reasoning-depth issue (Domain 4 §4.6).",
      "distractorRationale": [
        "correct",
        "Non-existent feature — extended thinking doesn't create a 'fresh perspective'; the context still carries over",
        "Blame the wrong component — context window isn't the constraint; reasoning carry-over is",
        "Probabilistic control — extended thinking doesn't overcome the structural bias of retained reasoning"
      ],
      "ref": "Domain 4 §4.6 self-review limitation; independent review instances"
    },
    {
      "id": "D4-041",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "easy",
      "concept": "tool_choice-any-unknown-doctype",
      "cluster": "toolchoice-any-vs-auto",
      "stem": "Your system receives documents of unknown type — it might be an invoice, contract, or memo. You have separate extraction tools for each. You need to guarantee the model calls SOME extraction tool (not just respond with text) but the model should choose which one fits. Which `tool_choice` setting is correct?",
      "options": [
        "Set `tool_choice: {\"type\": \"any\"}` — forces a tool call while letting the model choose which tool",
        "Set `tool_choice: {\"type\": \"none\"}` and parse the text response to determine document type first",
        "Set `tool_choice: {\"type\": \"tool\", \"name\": \"extract_invoice\"}` as the default",
        "Set `tool_choice: {\"type\": \"auto\"}` — the model will figure out which tool to call"
      ],
      "answer": 0,
      "explanation": "tool_choice 'any' forces the model to call SOME tool (guaranteeing structured output) while letting it choose which one based on the document content. 'auto' might return text instead; forcing a specific tool ignores document type; 'none' prevents all tool calls (Domain 4 §4.3 tool_choice values).",
      "distractorRationale": [
        "correct",
        "Blame the wrong component — 'none' prevents all tool calls; opposite of the requirement",
        "Over-provisioning — forcing one specific tool ignores that the document type is unknown",
        "Heuristic guess — auto MIGHT return text instead of calling a tool; no guarantee"
      ],
      "ref": "Domain 4 §4.3 tool_choice: any for guaranteed output when doc type unknown"
    },
    {
      "id": "D4-042",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "native-output-config-vs-strict-tool-coexistence",
      "cluster": "",
      "stem": "Your pipeline uses tools for database lookups (enrichment) and also needs the final response to conform to a strict JSON schema. A developer asks: 'Do I use output_config.format OR strict tool_use — can I use both?' What is the correct answer?",
      "options": [
        "Use output_config.format only — it supersedes and replaces strict tool_use entirely",
        "Use strict tool_use only — output_config.format doesn't work when tools are defined",
        "You can use both: output_config.format constrains the response output, while strict:true on tool definitions constrains tool input parameters — they serve different purposes",
        "You must choose one or the other — they are mutually exclusive in a single request"
      ],
      "answer": 2,
      "explanation": "Native structured outputs (output_config.format) constrain the model's response via constrained decoding. Strict tool_use (strict:true on tool definition) constrains the tool's input parameters. They serve different purposes and can coexist: use tools for actions/enrichment with strict inputs, and output_config.format for the final response shape (Domain 4 §4.3).",
      "distractorRationale": [
        "Non-existent feature — output_config.format constrains response; it doesn't replace tool schema validation",
        "Non-existent feature — output_config.format works alongside tool definitions",
        "correct",
        "Non-existent feature — they are NOT mutually exclusive; they constrain different things"
      ],
      "ref": "Domain 4 §4.3 native structured outputs vs strict tool_use; both can coexist"
    },
    {
      "id": "D4-043",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "disable-category-trust-restoration",
      "cluster": "",
      "stem": "After disabling the high-false-positive 'variable naming' category, your CI tool's overall trust has recovered — developers now act on findings from other categories. You want to re-enable variable naming checks. What must you do BEFORE re-enabling?",
      "options": [
        "Re-enable immediately with a lower severity level so developers can ignore it if they want",
        "Wait 30 days for developers to forget the previous bad experience",
        "Tighten the criteria for the 'variable naming' category with explicit categorical definitions and concrete examples, then re-enable",
        "Train a separate ML model specifically for variable naming detection before re-enabling"
      ],
      "answer": 2,
      "explanation": "The pattern is: temporarily disable the noisy category → tighten its criteria (explicit categorical definitions replacing vague ones) → improve the prompts for that category → then re-enable. Re-enabling without fixing criteria will reproduce the same false positives. Waiting doesn't fix the underlying issue; lower severity just creates noise at a different level; a separate model is over-engineering (Domain 4 §4.1).",
      "distractorRationale": [
        "Silent suppression — lower severity still surfaces noise; the criteria themselves must be fixed",
        "Heuristic guess — time doesn't fix the underlying vague criteria that caused false positives",
        "correct",
        "Over-engineering — deploying separate ML before trying explicit criteria in the prompt"
      ],
      "ref": "Domain 4 §4.1 high-false-positive categories: disable, tighten, re-enable"
    },
    {
      "id": "D4-044",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "few-shot-null-extraction",
      "cluster": "",
      "stem": "Your extraction pipeline handles research papers. Some papers have a 'funding_source' field in their metadata, others don't mention funding at all. The model frequently fabricates plausible funding sources (e.g., 'NSF Grant') for papers that don't mention any. Besides making the field nullable, what prompting technique most effectively reduces this hallucination?",
      "options": [
        "Add a post-processing step that validates funding sources against a known grants database",
        "Include few-shot examples showing extraction from a paper WITHOUT funding info, demonstrating the correct output of `null` for the funding_source field",
        "Add a system instruction: 'Never hallucinate funding sources — only extract what is explicitly stated'",
        "Reduce temperature to 0 to minimize creative generation"
      ],
      "answer": 1,
      "explanation": "Few-shot examples showing 'when the field is absent, output null' teach the model not to fabricate. This directly demonstrates the expected behavior for missing information, reducing hallucination more effectively than instructions alone. Temperature doesn't prevent fabrication from schema pressure; database validation is over-engineering for a prompting problem (Domain 4 §4.2).",
      "distractorRationale": [
        "Over-engineering — adds external infrastructure when a prompting fix addresses the root cause",
        "correct",
        "Probabilistic control — 'never hallucinate' is a vague meta-instruction the model can't reliably follow",
        "Blame the wrong component — temperature controls randomness, not the pressure to fill required-ish fields"
      ],
      "ref": "Domain 4 §4.2 few-shot for reduced extraction hallucination; null output examples"
    },
    {
      "id": "D5-001",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "case-facts-block-survives-summarization",
      "cluster": "",
      "stem": "A customer support agent handles refund requests across multi-turn conversations. After 30+ turns, the agent confidently tells a customer their refund is $180.00 — but the original order lookup tool returned $247.83. The team discovers the rolling conversation summary condensed the exact dollar amount into 'approximately $250.' What is the most effective fix?",
      "options": [
        "Extract transactional facts (customer ID, order ID, amounts, dates, commitments) into a persistent case-facts block kept outside summarized history and included verbatim in each prompt",
        "Implement sentiment analysis to detect when customers mention specific numbers, triggering a separate fact-storage call",
        "Add a system prompt instruction telling the model to always preserve exact dollar amounts in summaries",
        "Switch to a model with a 1M-token context window so the full conversation history never needs summarization"
      ],
      "answer": 0,
      "explanation": "Progressive summarization destroys high-precision tokens like dollar amounts, dates, and percentages. The correct pattern is a persistent case-facts block (structured, typed facts) kept outside the summarized history, so later turns always see the exact $247.83 regardless of how much conversation is compacted. Domain 5 §5.1 explicitly warns against rolling summaries for transactional facts.",
      "distractorRationale": [
        "correct",
        "Sentiment analysis is unrelated to number preservation and adds unnecessary ML infrastructure (over-engineering + sentiment-as-proxy archetype)",
        "Prompt instructions have a non-zero failure rate and cannot guarantee preservation during server-side compaction (probabilistic-control-for-a-hard-requirement archetype)",
        "A larger context window does not fix the problem — context rot means accuracy degrades as tokens grow regardless of window size (over-engineering + 'bigger window fixes attention' trap from exam-strategy.md)"
      ],
      "ref": "Domain 5 §5.1 (progressive summarization risks, case-facts block pattern); exam-strategy principle #1, #3"
    },
    {
      "id": "D5-002",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "stratified-validation-per-type-field",
      "cluster": "",
      "stem": "An extraction pipeline processes insurance claim documents and achieves 97% overall accuracy. The team proposes fully automating all extractions where the model reports confidence ≥ 0.9. What should the architect recommend before approving this automation?",
      "options": [
        "Deploy the automation immediately and route only extractions with confidence < 0.5 to human review, since 0.9 confidence is well above threshold",
        "Validate accuracy by document type and field against a labeled validation set — a 97% aggregate can mask near-random performance on specific document types or fields",
        "Accept the proposal since 97% overall accuracy exceeds the industry standard, but add a monthly spot-check of 50 random extractions",
        "Train a separate confidence-calibration classifier on top of the model's raw confidence scores to improve routing accuracy"
      ],
      "answer": 1,
      "explanation": "Domain 5 §5.5 warns that aggregate accuracy hides per-type/field failures. A model at 97% overall can be near-random on a specific document type. Field-level confidence must be calibrated against a labeled validation set before it can be trusted for automation decisions. Stratified sampling within each stratum (doc type, field, source) is required.",
      "distractorRationale": [
        "Self-reported model confidence is explicitly called unreliable in Domain 5 §5.2 and §5.5 — a raw 0.9 score is meaningless until calibrated against labeled data (confidence-as-proxy archetype)",
        "correct",
        "A monthly spot-check of 50 random samples will not catch failures concentrated in rare document types — this is the 'aggregate accuracy masks per-type failure' anti-pattern (heuristic-guess-on-ambiguity archetype)",
        "Training a separate classifier is over-engineered before basic stratified validation has been performed (over-engineering archetype)"
      ],
      "ref": "Domain 5 §5.5 (aggregate accuracy, stratified sampling, field-level confidence calibration); exam-strategy principle #3"
    },
    {
      "id": "D5-003",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "structured-error-context-partial-results",
      "cluster": "",
      "stem": "A multi-agent research system's web-search subagent encounters a timeout when querying an academic database. The subagent has already retrieved partial results (3 of 8 expected papers). What should the subagent return to the coordinator?",
      "options": [
        "Return structured error context including failure_type: 'timeout', the attempted query, partial results (the 3 papers retrieved), and alternatives such as 'retry with extended timeout' or 'query cached snapshot'",
        "Return an empty result set marked as successful, since the 3 partial papers might confuse the coordinator's synthesis logic",
        "Propagate the timeout exception directly to terminate the entire research workflow, since incomplete data could lead to inaccurate conclusions",
        "Return a generic status message 'Academic database temporarily unavailable — please try again later' after exhausting retries"
      ],
      "answer": 0,
      "explanation": "Domain 5 §5.3 and Sample Q8 specify that subagents should return structured error context (failure type, attempted query, partial results, alternatives) so the coordinator can make intelligent recovery decisions. The coordinator can use the 3 papers and decide whether to retry, route to an alternative source, or synthesize with a coverage annotation.",
      "distractorRationale": [
        "correct",
        "Returning empty results marked as success is the 'silent suppression' anti-pattern — the coordinator synthesizes over missing data without knowing data is missing (silent-suppression archetype)",
        "Terminating the entire workflow on a single subagent failure is the 'total termination' anti-pattern — one flaky call kills an otherwise-recoverable run (silent-suppression/total-termination symmetric anti-pattern)",
        "A generic status message hides all actionable context — was it a timeout (retry), auth error (route around), or empty result (accept)? The coordinator cannot recover intelligently (blame-the-wrong-component archetype via information hiding)"
      ],
      "ref": "Domain 5 §5.3 (structured error context, Sample Q8); exam-strategy principle #5"
    },
    {
      "id": "D5-004",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "easy",
      "concept": "escalate-immediately-explicit-human-request",
      "cluster": "",
      "stem": "A customer says: 'I want to speak to a manager right now.' The agent's lookup shows the issue is a simple order-status inquiry that could be resolved in one tool call. What should the agent do?",
      "options": [
        "Resolve the simple issue first, then ask if the customer still wants a manager, since it's a one-click fix",
        "Check the model's self-reported confidence about whether escalation is warranted before deciding",
        "Run sentiment analysis to determine if the customer's anger level warrants escalation or if they're just venting",
        "Escalate immediately to a human agent — the customer has explicitly requested a human"
      ],
      "answer": 3,
      "explanation": "Domain 5 §5.2 states: 'Customer explicitly requests a human — escalate immediately, don't try to resolve first.' This is an enumerated escalation trigger that overrides case simplicity. The escalation_policy block specifies this under <escalate_immediately>.",
      "distractorRationale": [
        "The escalation policy explicitly states to escalate immediately on an explicit human request — attempting to resolve first violates the customer's stated preference regardless of case simplicity (heuristic-guess-on-ambiguity archetype)",
        "Self-reported model confidence is explicitly called poorly calibrated and unreliable per Domain 5 §5.2 (confidence/sentiment-as-proxy archetype)",
        "Sentiment is NOT a reliable proxy for escalation decisions per Domain 5 §5.2 — and in this case the trigger is explicit, not inferred (confidence/sentiment-as-proxy archetype)",
        "correct"
      ],
      "ref": "Domain 5 §5.2 (escalation triggers, escalate immediately on explicit human request)"
    },
    {
      "id": "D5-005",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "annotate-conflict-source-attribution",
      "cluster": "",
      "stem": "A research system's analysis subagent finds that Source A reports 'market growth of 12%' (published January 2026) while Source B reports 'market growth of 8%' (published July 2025). The synthesis agent must reconcile this for the final report. What is the correct approach?",
      "options": [
        "Select the more recent value (12%) since it supersedes older data, and omit the 8% figure to avoid confusing the reader",
        "Flag this as a data quality issue and terminate the synthesis, returning an error to the coordinator requesting human adjudication",
        "Average the two values (10%) and report that as the consensus figure with a footnote mentioning variation",
        "Annotate the conflict with full source attribution including publication dates, noting the discrepancy is likely temporal rather than contradictory, and preserve both values in the report"
      ],
      "answer": 3,
      "explanation": "Domain 5 §5.6 specifies: annotate conflicts with source attribution rather than arbitrarily selecting one value. Require publication/collection dates in structured outputs so temporal differences aren't misread as contradictions. The structured claim-source mapping pattern explicitly includes 'conflicts_with' fields with temporal context.",
      "distractorRationale": [
        "Arbitrarily selecting one value destroys provenance — Domain 5 §5.6 explicitly warns against this; the coordinator or reader should decide how to reconcile (heuristic-guess-on-ambiguity archetype)",
        "Terminating the entire synthesis over a reconcilable discrepancy is the 'total termination on single failure' anti-pattern — temporal discrepancies are normal and annotatable (over-engineering archetype)",
        "Averaging conflicting values from different time periods creates a fabricated number with no source attribution — this is worse than keeping both (silent-suppression archetype — hides the conflict)",
        "correct"
      ],
      "ref": "Domain 5 §5.6 (conflicting statistics, temporal data, claim-source mappings); confusable-pairs D5 'annotate conflict vs pick one value'"
    },
    {
      "id": "D5-006",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "ask-disambiguating-identifier-not-guess",
      "cluster": "",
      "stem": "A customer lookup returns three records matching the name 'Sarah Chen' — accounts in Portland, Austin, and Chicago. The customer hasn't provided an order ID. What should the agent do?",
      "options": [
        "Request an additional identifier (order ID, email address, or last 4 digits of payment method) to disambiguate — never select heuristically",
        "Present all three accounts to the customer with full details and ask them to confirm which is theirs",
        "Select the most recently active account as the most likely match and proceed with the interaction",
        "Ask the model to assess which account is most probable based on the conversation context and tone"
      ],
      "answer": 0,
      "explanation": "Domain 5 §5.2 states: 'When a lookup returns multiple matches, request additional identifiers (order ID, email, last 4 digits) rather than heuristically selecting the most likely one. Guessing risks acting on the wrong account.' The clarify_first policy requires asking for disambiguation.",
      "distractorRationale": [
        "correct",
        "Presenting full account details (addresses, payment info) to an unverified caller exposes PII of potentially unrelated customers — this is a security anti-pattern not endorsed by the escalation policy (over-provisioning archetype)",
        "Heuristically selecting the most recently active account risks acting on the wrong account — Domain 5 §5.2 explicitly prohibits this (heuristic-guess-on-ambiguity archetype)",
        "Using the model's assessment of probability is self-reported confidence as proxy — poorly calibrated and explicitly listed as unreliable in §5.2 (confidence/sentiment-as-proxy archetype)"
      ],
      "ref": "Domain 5 §5.2 (multiple customer matches); confusable-pairs D5 'ask for another identifier vs heuristic guess'"
    },
    {
      "id": "D5-007",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "sonnet-4-5-is-200k-not-1m",
      "cluster": "",
      "stem": "A team is building an extraction pipeline targeting Sonnet 4.5 for cost optimization. They assume a 1M-token context window and plan to batch 50 large documents (each ~15K tokens) into a single prompt. The pipeline fails with context overflow. What is the root cause?",
      "options": [
        "Prompt caching must be enabled to access the full 1M-token context window on any model",
        "The 50 documents exceed the maximum batch size of the Message Batches API which limits input to 200K tokens per request",
        "Sonnet 4.5 has a 200K-token context window, not 1M — the 1M default applies only to Opus 4.8/4.7/4.6, Sonnet 5, and Sonnet 4.6",
        "The 1M-token window requires the beta header context-1m-2025-08-07 which the team forgot to include"
      ],
      "answer": 2,
      "explanation": "Domain 5 §5.1 explicitly states: 'Sonnet 4.5 and most other models are 200K' while '1M is the default (no beta header) on Opus 4.8/4.7/4.6, Sonnet 5, and Sonnet 4.6.' 50 documents × 15K = 750K tokens, which exceeds Sonnet 4.5's 200K limit.",
      "distractorRationale": [
        "Prompt caching changes cost/latency, NOT window capacity — cached tokens still occupy the window and count toward it per Domain 5 §5.1 (non-existent-feature archetype — misattributing caching's function)",
        "The Message Batches API processes each request independently; there is no shared 200K input limit across a batch — this is fabricated (non-existent-feature archetype)",
        "correct",
        "The beta header context-1m-2025-08-07 is outdated — 1M is now the default with no beta header on supported models; and regardless, Sonnet 4.5 doesn't support 1M at all (non-existent-feature archetype — outdated feature reference)"
      ],
      "ref": "Domain 5 §5.1 (context window sizes, Sonnet 4.5 = 200K); Key exam takeaways"
    },
    {
      "id": "D5-008",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "lost-in-middle-positioning-fix",
      "cluster": "",
      "stem": "A research system processes 30 source documents for a synthesis report. The coordinator places all documents in a single prompt with the query 'Summarize the key findings across all sources.' The final report accurately covers documents 1–5 and 26–30 but misses critical findings from documents 12–18. What architectural change addresses this?",
      "options": [
        "Implement a confidence threshold that triggers re-processing when the model reports low certainty about middle sections",
        "Add a system prompt instruction requiring the model to read every document equally before synthesizing",
        "Switch to a model with a larger context window to ensure all 30 documents receive equal attention",
        "Place key-findings summaries at the beginning of the input with explicit section headers, and put the query at the end — addressing the 'lost in the middle' U-shaped attention pattern"
      ],
      "answer": 3,
      "explanation": "Domain 5 §5.1 describes the 'lost in the middle' effect (Liu et al.): performance is highest for information at the beginning or end and degrades significantly for middle-placed content — a U-shaped curve. The fix is positioning: key-findings summaries at the top with headers, longform data following, query at the end (up to ~30% improvement on multi-doc tasks).",
      "distractorRationale": [
        "Self-reported model confidence is poorly calibrated per Domain 5 §5.2 and cannot reliably detect attention failures (confidence/sentiment-as-proxy archetype)",
        "Prompt instructions cannot override the architectural attention limitations of transformers — this is probabilistic and doesn't address the root cause (probabilistic-control-for-a-hard-requirement archetype)",
        "A larger context window does not fix attention quality — the U-shaped recall pattern is inherent to transformer architecture regardless of window size (over-engineering + 'larger context window fixes attention' archetype from exam-strategy.md)",
        "correct"
      ],
      "ref": "Domain 5 §5.1 (lost in the middle, U-shaped curve, positioning guidance); confusable-pairs D5 'bigger context window vs better curation'"
    },
    {
      "id": "D5-009",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "compaction-beta-header-summarization-risk",
      "cluster": "",
      "stem": "A support agent's context is approaching its limit during a complex multi-issue conversation. The agent has already resolved two of three issues, with specific dollar amounts and case numbers committed to the customer. The team wants to use server-side compaction to continue the session. Which beta header enables this, and what is the primary risk?",
      "options": [
        "Beta header context-management-2025-06-27 — risk: context editing may delete the entire conversation history beyond the last 3 message pairs",
        "No beta header needed — compaction is automatic on all models and preserves all numerical values by default",
        "Beta header compact-2026-01-12 — risk: compaction resets the model's personality and system prompt, requiring re-injection after each compaction event",
        "Beta header compact-2026-01-12 — risk: compaction may summarize away committed transactional facts like dollar amounts and case numbers unless they are preserved in a persistent case-facts block"
      ],
      "answer": 3,
      "explanation": "Domain 5 §5.1 identifies server-side compaction (beta header compact-2026-01-12) as the primary context-management strategy. Compaction and context editing are separate features with separate beta headers. The risk with compaction is exactly the progressive summarization problem: it may condense transactional facts into vague prose unless a case-facts block persists them outside the summarized history.",
      "distractorRationale": [
        "context-management-2025-06-27 is the context editing header (clearing old tool results), NOT compaction — these are explicitly called out as separate features in Domain 5 §5.1 (non-existent-feature archetype via conflation of separate betas)",
        "Compaction requires the beta header compact-2026-01-12 and does NOT automatically preserve numerical values — that's precisely the problem case-facts blocks solve (non-existent-feature archetype)",
        "Compaction does not reset the system prompt — this is fabricated behavior not documented anywhere in the study material (non-existent-feature archetype)",
        "correct"
      ],
      "ref": "Domain 5 §5.1 (compaction beta header, context editing beta header, separate features); Key exam takeaways"
    },
    {
      "id": "D5-010",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Structured Data Extraction",
      "difficulty": "hard",
      "concept": "trim-tool-outputs-relevant-fields",
      "cluster": "",
      "stem": "An extraction pipeline processes medical records. Each record returns 45 fields from the source tool, but downstream processing only needs 5 (patient ID, diagnosis code, procedure date, provider, and billed amount). After processing 200 records in a session, the model begins hallucinating diagnosis codes. What is the architectural fix?",
      "options": [
        "Trim tool outputs to the ~5 return-relevant fields immediately after each tool call, preventing 40 irrelevant fields per record from accumulating in context and causing degradation",
        "Add a validation step that checks each diagnosis code against a lookup table and retries extraction when codes don't match",
        "Increase the context window by upgrading to a model that supports 1M tokens, providing room for all 45 fields across 200 records",
        "Enable prompt caching on the system prompt so that repeated field definitions don't consume context budget"
      ],
      "answer": 0,
      "explanation": "Domain 5 §5.1 explicitly states: 'Pass raw 40-field tool payloads forward' is an anti-pattern. The correct pattern is to 'trim verbose tool outputs to the ~5 return-relevant fields.' At 200 records × 40 extra fields, the model is experiencing context rot — accuracy degrades as token count grows. The fix targets the root cause: excessive low-signal tokens.",
      "distractorRationale": [
        "correct",
        "Validation and retry addresses the symptom (bad codes) not the root cause (context degradation from accumulated irrelevant data) — and retrying with the same degraded context will produce the same hallucinations (blame-the-wrong-component archetype)",
        "A larger context window does not fix context rot — accuracy degrades as tokens grow regardless of window size; 200 × 45 fields of mostly irrelevant data causes attention dilution (over-engineering + 'bigger window fixes attention' archetype)",
        "Prompt caching changes cost/latency, NOT window occupancy — cached tokens still count toward the context window per Domain 5 §5.1 (non-existent-feature archetype — misattributing caching's function)"
      ],
      "ref": "Domain 5 §5.1 (trim tool outputs, context rot, everything counts toward the window); confusable-pairs D5 'trim to relevant fields vs pass raw payload'"
    },
    {
      "id": "D5-011",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "subagent-structured-output-budget-constrained",
      "cluster": "",
      "stem": "A research coordinator dispatches a financial-analysis subagent that processes 50K tokens of earnings data. The subagent needs to pass results to a synthesis subagent with a limited context budget. What is the correct output strategy for the financial-analysis subagent?",
      "options": [
        "Return structured data (key facts, citations, relevance scores, and metadata including dates and source locations) rather than verbose prose, enabling the synthesis agent to work within its budget",
        "Summarize findings into a single paragraph of prose, omitting source citations to save tokens for the synthesis agent",
        "Return the full 50K-token analysis verbatim so the synthesis agent has complete context and can select what's relevant",
        "Compress the output using prompt caching so it occupies zero additional tokens in the synthesis agent's context"
      ],
      "answer": 0,
      "explanation": "Domain 5 §5.1 states: 'Modify upstream agents to return structured data (key facts, citations, relevance scores) when downstream context budgets are limited.' Also require subagents to include metadata (dates, source locations, methodological context) to support accurate downstream synthesis.",
      "distractorRationale": [
        "correct",
        "Summarizing to prose without citations destroys source attribution — Domain 5 §5.6 requires preserving claim-source mappings for provenance (silent-suppression archetype — loses provenance)",
        "Passing 50K tokens verbatim to a budget-constrained synthesis agent causes context rot and may overflow its window — this is the 'pass raw payload' anti-pattern (over-provisioning archetype)",
        "Prompt caching does NOT make tokens 'occupy zero additional tokens' — cached tokens still count toward the context window per Domain 5 §5.1 (non-existent-feature archetype)"
      ],
      "ref": "Domain 5 §5.1 (structured data for downstream budgets, subagent metadata); §5.6 (source attribution)"
    },
    {
      "id": "D5-012",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "easy",
      "concept": "sentiment-not-proxy-for-complexity",
      "cluster": "",
      "stem": "A customer calls about a billing dispute. They are calm and polite but their case involves a policy exception (competitor price-match when policy only covers own-site adjustments). The agent's escalation logic currently routes based on customer tone — angry customers get escalated, calm ones are handled by the agent. What is wrong with this approach?",
      "options": [
        "The agent should always attempt resolution regardless of sentiment or policy gaps, escalating only after two failed attempts",
        "The agent should use its self-reported confidence level instead of sentiment to determine whether escalation is warranted",
        "The approach is correct — calm customers prefer self-service and should not be escalated unnecessarily",
        "Sentiment is not a reliable proxy for case complexity — an angry customer may have a one-click fix while a calm customer may hit a genuine policy gap requiring escalation"
      ],
      "answer": 3,
      "explanation": "Domain 5 §5.2 explicitly states: 'Sentiment is NOT a reliable proxy for case complexity — an angry customer may have a one-click fix; a calm one may hit a genuine policy gap.' The correct trigger here is 'policy exception/gap' (an enumerated escalation criterion), not tone.",
      "distractorRationale": [
        "Policy gaps are an explicit escalation trigger — attempting resolution when policy doesn't cover the case wastes the customer's time and risks unauthorized actions (heuristic-guess-on-ambiguity archetype)",
        "Self-reported model confidence is explicitly called unreliable and poorly calibrated in Domain 5 §5.2 — substituting one bad proxy for another doesn't fix the root cause (confidence/sentiment-as-proxy archetype)",
        "This reinforces the flawed assumption that calm = simple, which Domain 5 §5.2 directly refutes (confidence/sentiment-as-proxy archetype)",
        "correct"
      ],
      "ref": "Domain 5 §5.2 (unreliable proxies, sentiment ≠ complexity); confusable-pairs D5 'explicit escalation criteria vs sentiment/confidence proxy'"
    },
    {
      "id": "D5-013",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "empty-result-not-access-failure",
      "cluster": "",
      "stem": "A research subagent queries a database and receives a valid response: an empty result set (no records match the filter criteria). The subagent's error-handling code treats this as an access failure and retries 3 times before returning a timeout error to the coordinator. What is the architectural flaw?",
      "options": [
        "The coordinator should be redesigned to handle timeout errors by automatically re-dispatching to an alternative subagent",
        "The subagent should retry 5 times instead of 3 before escalating, to handle transient network issues more robustly",
        "The subagent conflates a valid empty result with an access failure — an empty result is a legitimate answer (isError: false), not an error; retrying it wastes budget and can loop",
        "The subagent should suppress the empty result and return a generic 'no data available' message to avoid confusing the coordinator"
      ],
      "answer": 2,
      "explanation": "Domain 5 §5.3 explicitly distinguishes: 'Access failure ≠ empty result. A timeout/503/auth error means retry or route around (retryable). A valid empty result (no orders match) is a legitimate answer, NOT an error — retrying it wastes budget and can loop.' The subagent is incorrectly classifying a valid response as an error.",
      "distractorRationale": [
        "Redesigning the coordinator addresses the symptom (handling bad timeout errors) rather than the root cause (the subagent's incorrect error classification) (blame-the-wrong-component archetype)",
        "More retries make the problem worse — the result is already valid; retrying a correct empty response is the exact waste Domain 5 §5.3 warns about (over-engineering archetype)",
        "correct",
        "Suppressing the result is the 'silent suppression' anti-pattern — the coordinator needs to know 'no records match' is a valid finding, not that data is unavailable (silent-suppression archetype)"
      ],
      "ref": "Domain 5 §5.3 (access failure vs valid empty result); confusable-pairs D5 'access failure vs valid empty result'"
    },
    {
      "id": "D5-014",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "compact-vs-fresh-session-context-rot",
      "cluster": "",
      "stem": "A long-running extraction session in Claude Code has processed hundreds of files. The model starts referencing 'typical patterns' instead of the specific class names and file paths it discovered earlier in the session. The architect must decide between running /compact or starting a fresh session. What is the correct guidance?",
      "options": [
        "Switch to a model with a 1M-token context window since the degradation indicates the 200K window has been exceeded",
        "Continue in the current session without intervention — the model will self-correct once it reaches the end of context and triggers automatic compaction",
        "Always start a fresh session since /compact destroys all prior context and the model loses everything it learned",
        "Use /compact to reduce context by summarizing verbose discovery output while preserving the session's accumulated findings — starting fresh loses all discovered state unless a structured summary is injected into the new session"
      ],
      "answer": 3,
      "explanation": "Domain 5 §5.4 recommends /compact to reduce context by summarizing history during extended exploration when context fills with verbose discovery output. /clear is for unrelated tasks. Starting fresh is appropriate only when prior tool results are stale, and requires injecting a structured summary (Domain 1 §5 'resume vs start-fresh-with-summary'). The model's 'typical patterns' behavior is context rot — a symptom of accumulated low-signal tokens.",
      "distractorRationale": [
        "Upgrading the model doesn't fix context rot — accuracy degrades as tokens grow regardless of window size; the solution is curation not capacity (over-engineering + 'bigger window fixes attention' archetype)",
        "There is no documented 'automatic compaction' triggered by reaching end of context without the beta header — the model will continue degrading without intervention (non-existent-feature archetype)",
        "/compact summarizes history, it does not destroy all context — this mischaracterizes the feature (non-existent-feature archetype — fabricated behavior)",
        "correct"
      ],
      "ref": "Domain 5 §5.4 (context degradation, /compact, scratchpad files); §5.1 (context rot)"
    },
    {
      "id": "D5-015",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "everything-counts-toward-window",
      "cluster": "",
      "stem": "An extraction pipeline defines 25 tools (each with detailed JSON schemas) in its system configuration. The team notices context overflow errors despite input documents totaling only 120K tokens on a 200K-window model. What is the most likely cause?",
      "options": [
        "The 200K limit applies only to user messages — system prompts and tool definitions use a separate reserved allocation",
        "The model's extended-thinking feature doubles the effective input size, so 120K of documents becomes 240K internally",
        "Prompt caching is disabled, causing tool definitions to be re-tokenized on every request and counted multiple times",
        "Tool definitions count toward the context window — 25 detailed tool schemas plus the system prompt, output tokens, and extended-thinking tokens all consume window capacity alongside input documents"
      ],
      "answer": 3,
      "explanation": "Domain 5 §5.1 states: 'Everything counts toward the window: the system prompt, every message (including tool results, images, documents), tool definitions, and the model's own output including extended-thinking tokens.' With 25 detailed tool schemas plus system prompt plus output plus thinking tokens, the remaining budget for input documents is significantly less than 200K.",
      "distractorRationale": [
        "There is no separate reserved allocation for system prompts or tool definitions — everything shares the same context window per Domain 5 §5.1 (non-existent-feature archetype)",
        "Extended thinking tokens count toward the window but do not 'double' the input — they are separate output tokens that consume budget, not a multiplier on input (non-existent-feature archetype)",
        "Prompt caching changes cost/latency but tokens are never 'counted multiple times' — cached or not, they occupy the window exactly once per request (non-existent-feature archetype)",
        "correct"
      ],
      "ref": "Domain 5 §5.1 (everything counts toward the window); Key exam takeaways"
    },
    {
      "id": "D5-016",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "prompt-caching-not-context-management",
      "cluster": "",
      "stem": "A team enables prompt caching on their support agent's system prompt and tool definitions to reduce costs. They claim this also 'frees up context window space' for longer customer conversations. Is this claim correct?",
      "options": [
        "Correct — cached tokens are moved to a separate memory tier that does not count against the model's attention budget",
        "Incorrect — prompt caching changes what you pay for repeated prefixes but cached tokens still occupy the context window and count toward it; caching is a cost/latency optimization, not a context-management strategy",
        "Correct — cached tokens are stored server-side and do not consume context window capacity on subsequent requests",
        "Partially correct — cached tokens occupy half their normal window space, effectively doubling available context for new content"
      ],
      "answer": 1,
      "explanation": "Domain 5 §5.1 explicitly states: 'Prompt caching changes what you pay for repeated prefixes — cached tokens still occupy the window and still count toward it. Caching is a cost/latency optimization, not a context-management strategy.' The team's claim conflates billing savings with context capacity.",
      "distractorRationale": [
        "There is no 'separate memory tier' — all tokens in the prompt are in the same attention context regardless of caching status (non-existent-feature archetype)",
        "correct",
        "Cached tokens are NOT excluded from the context window — they are processed identically by the model's attention mechanism regardless of billing treatment (non-existent-feature archetype)",
        "There is no 'half space' discount for cached tokens in the context window — this is fabricated (non-existent-feature archetype)"
      ],
      "ref": "Domain 5 §5.1 (prompt caching ≠ context management); Key exam takeaways"
    },
    {
      "id": "D5-017",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "memory-tool-cross-session",
      "cluster": "",
      "stem": "A multi-session research workflow spans 5 sessions over 3 days. Each session discovers partial findings that must be available to subsequent sessions. The team wants to use Claude's native memory tool. Which statement correctly describes its behavior?",
      "options": [
        "The memory tool automatically summarizes each session's full conversation into a single memory entry, accessible via a recall API in subsequent sessions",
        "The memory tool requires the compact-2026-01-12 beta header to function and is only available during compaction events",
        "The memory tool (GA, memory_20250818) provides client-side file operations in a /memories directory that persists across conversations — Claude can save progress, checklists, and findings that survive session boundaries",
        "The memory tool stores key-value pairs in the model's weights that persist until explicitly deleted, requiring no external file system"
      ],
      "answer": 2,
      "explanation": "Domain 5 §5.1 describes the memory tool as 'GA (memory_20250818): client-side file ops in a /memories directory that persist across conversations; pairs with context editing (Claude is warned near the clearing threshold so it can save context first).' The multi-session manifest pattern shows progress.md and checklist.md files that restore state across sessions.",
      "distractorRationale": [
        "The memory tool does not automatically summarize conversations — it provides file read/write operations that the model uses deliberately to persist structured information (non-existent-feature archetype)",
        "The memory tool is GA with its own identifier (memory_20250818) and is separate from compaction (compact-2026-01-12) — these are independent features per Domain 5 §5.1 (non-existent-feature archetype via conflation)",
        "correct",
        "The memory tool uses file operations, not model weights — nothing persists 'in weights' at inference time (non-existent-feature archetype)"
      ],
      "ref": "Domain 5 §5.1 (memory tool GA, /memories directory, cross-session); §5.4 (multi-session manifest pattern)"
    },
    {
      "id": "D5-018",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "hard",
      "concept": "context-editing-specifics",
      "cluster": "",
      "stem": "A support agent uses context editing (beta header context-management-2025-06-27) to manage long conversations. After 100K input tokens, old tool results begin to be cleared. The team notices that a critical order lookup from early in the conversation was deleted by context editing, causing the agent to re-query unnecessarily. How should the architecture be adjusted?",
      "options": [
        "Persist critical tool results in a case-facts block outside the editable history — context editing clears old tool results by default (trigger 100K, keep 3 recent pairs) but a persistent facts block is never cleared",
        "Configure context editing to keep all tool results by setting keep to unlimited, clearing only thinking blocks",
        "Disable context editing entirely and rely on server-side compaction alone, since compaction preserves all tool results verbatim",
        "Increase the context editing trigger threshold to 500K so tool results are never cleared during normal conversations"
      ],
      "answer": 0,
      "explanation": "Domain 5 §5.1 describes context editing as clearing old tool results (default trigger 100K input tokens, keep 3 recent pairs). The solution is the same case-facts pattern from §5.1: extract critical transactional data into a persistent block that survives both summarization AND context editing. The memory tool integration warns Claude near the threshold so it can save context first.",
      "distractorRationale": [
        "correct",
        "There is no documented 'keep unlimited' setting for context editing that selectively clears only thinking blocks — the feature clears tool results OR thinking blocks per its configuration (non-existent-feature archetype)",
        "Compaction does NOT preserve all tool results verbatim — it summarizes them, which is precisely the progressive summarization risk Domain 5 §5.1 warns about (non-existent-feature archetype — fabricated compaction behavior)",
        "The trigger threshold is a configuration parameter but setting it to 500K on a 200K model is nonsensical — and even on a 1M model, this just delays the problem rather than solving it architecturally (over-engineering archetype)"
      ],
      "ref": "Domain 5 §5.1 (context editing, trigger 100K, keep 3, case-facts block persistence)"
    },
    {
      "id": "D5-019",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "coverage-annotations-graceful-degradation",
      "cluster": "",
      "stem": "A research coordinator receives results from 4 subagents: market-analysis (success), competitor-intel (success), regulatory-scan (timeout with partial results), and patent-search (auth error, no results). The coordinator must produce a synthesis report. What is the correct approach?",
      "options": [
        "Retry both failed subagents indefinitely until all 4 return complete results, since an incomplete report is worse than a delayed one",
        "Terminate the report generation and return an error to the user stating that 2 of 4 sources failed, requiring manual intervention before synthesis can proceed",
        "Synthesize available findings and structure the report with explicit coverage annotations indicating which sections are well-supported versus which topic areas have gaps due to unavailable sources",
        "Synthesize all available data without mentioning the gaps — the two successful sources provide sufficient coverage and noting failures would undermine reader confidence"
      ],
      "answer": 2,
      "explanation": "Domain 5 §5.3 specifies: 'Structure synthesis output with coverage annotations indicating which findings are well-supported vs which topic areas have gaps due to unavailable sources.' This is the graceful degradation pattern — use what's available, annotate what's missing, let the consumer decide.",
      "distractorRationale": [
        "Retrying indefinitely on an auth error (which is not transient/retryable by nature) wastes budget and delays delivery — auth errors require route-around or escalation, not retry (over-engineering archetype)",
        "Terminating the entire workflow when 2 of 4 sources are available is the 'total termination on single failure' anti-pattern — the system can produce a useful (annotated) partial result (over-engineering archetype)",
        "correct",
        "Synthesizing without mentioning gaps is the 'silent suppression' anti-pattern — the reader will assume full coverage when regulatory and patent data are missing, potentially making uninformed decisions (silent-suppression archetype)"
      ],
      "ref": "Domain 5 §5.3 (coverage annotations, graceful degradation); exam-strategy principle #5"
    },
    {
      "id": "D5-020",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "provenance-claim-source-mapping",
      "cluster": "",
      "stem": "A synthesis subagent receives findings from three upstream research subagents. Each subagent returned prose summaries like 'Market growth is strong according to multiple reports.' The final report cannot trace any claim to a specific source document. What architectural change prevents this?",
      "options": [
        "Train a separate citation-extraction model that retroactively identifies sources from the prose summaries",
        "Add a post-processing step that uses a search engine to find likely sources for each claim in the final report",
        "Instruct the synthesis agent to add generic citations like '[Source: research database]' to maintain an appearance of attribution",
        "Require upstream subagents to output structured claim-source mappings (source URLs, document names, relevant excerpts, publication dates) that downstream agents preserve and merge through synthesis"
      ],
      "answer": 3,
      "explanation": "Domain 5 §5.6 states: 'Source attribution is lost during summarization unless preserved deliberately. Require subagents to output structured claim-source mappings (source URLs, document names, relevant excerpts) that downstream agents preserve and merge through synthesis.' The fix is architectural — upstream output format must include provenance.",
      "distractorRationale": [
        "Training a separate model is over-engineered before fixing the upstream output format, which is the root cause (over-engineering archetype)",
        "Retroactive source-finding is unreliable and may attribute claims to wrong sources — provenance must be preserved at generation time, not reconstructed after (over-engineering archetype)",
        "Generic citations without actual source identification provide false confidence and no verifiability — this is a form of silent suppression of the provenance gap (silent-suppression archetype)",
        "correct"
      ],
      "ref": "Domain 5 §5.6 (source attribution, structured claim-source mappings); confusable-pairs D5 'preserve claim-source mapping vs summarize to prose'"
    },
    {
      "id": "D5-021",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "render-content-types-appropriately",
      "cluster": "",
      "stem": "A multi-source synthesis report combines financial quarterly data, breaking news summaries, and technical architecture findings. The current implementation converts everything to uniform bullet-point prose. A reviewer notes that the financial comparisons are hard to parse and the architecture details lack structure. What is the correct fix?",
      "options": [
        "Render content types appropriately in synthesis: financial data as tables, news as prose, and technical findings as structured lists — rather than converting everything to a uniform format",
        "Use only prose for all content types since the report is intended for human readers who prefer narrative flow",
        "Add a formatting post-processor that applies the same standardized template to all sections regardless of content type",
        "Convert all content to structured JSON for maximum machine-readability and consistency across all content types"
      ],
      "answer": 0,
      "explanation": "Domain 5 §5.6 explicitly states: 'Render content types appropriately in synthesis: financial data as tables, news as prose, technical findings as structured lists — rather than converting everything to a uniform format.' Different content types have different optimal representations for comprehension.",
      "distractorRationale": [
        "correct",
        "All-prose loses the comparative clarity that tables provide for numerical data and the scanability that structured lists provide for technical details — uniform format is the stated anti-pattern (heuristic-guess-on-ambiguity archetype)",
        "A standardized template applied uniformly is exactly the anti-pattern Domain 5 §5.6 warns against — different content requires different rendering (over-engineering archetype)",
        "Converting everything to JSON optimizes for machines, not human readers — the report is for consumption and financial tables are far more readable than nested JSON objects (over-engineering archetype)"
      ],
      "ref": "Domain 5 §5.6 (render content types appropriately)"
    },
    {
      "id": "D5-022",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "scratchpad-note-files",
      "cluster": "",
      "stem": "A codebase exploration agent has been investigating a legacy monolith for 45 minutes. Early in the session, it discovered that the PaymentProcessor class delegates to RefundHandler via an event bus (not direct call). Now, when asked about the refund flow, the agent says 'typically, payment processors call refund handlers directly.' What technique prevents this degradation?",
      "options": [
        "Increase the model's temperature to 0.0 so it relies strictly on discovered facts rather than probabilistic generation",
        "Enable prompt caching on the initial discovery results so they remain fresh in the model's attention",
        "Have the agent maintain a scratchpad/note file recording key findings and reference it for subsequent questions — counteracting context degradation where the model reverts to generic 'typical patterns'",
        "Add a system prompt instruction stating 'always reference specific discovered facts, never use generic patterns'"
      ],
      "answer": 2,
      "explanation": "Domain 5 §5.4 states: 'In long sessions, models begin giving inconsistent answers and referencing typical patterns instead of the specific classes/files discovered earlier — a symptom of context rot.' The recommended technique is: 'Scratchpad/note files — have agents maintain files recording key findings, referencing them for subsequent questions to counteract degradation.'",
      "distractorRationale": [
        "Temperature 0.0 does not prevent context rot — the model still has degraded access to middle-buried earlier findings regardless of sampling strategy (non-existent-feature archetype — temperature doesn't affect attention)",
        "Prompt caching does not keep tokens 'fresh in attention' — it's a billing optimization; cached tokens degrade in attention the same as uncached ones at the same position (non-existent-feature archetype)",
        "correct",
        "A system prompt instruction cannot override architectural attention limitations — this is probabilistic control that doesn't address the root cause of lost context (probabilistic-control-for-a-hard-requirement archetype)"
      ],
      "ref": "Domain 5 §5.4 (scratchpad/note files, context degradation symptoms)"
    },
    {
      "id": "D5-023",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "subagent-delegation-condensed-summary",
      "cluster": "",
      "stem": "A coordinator agent needs to understand the test coverage across a 500-file repository. Running file-by-file discovery in the coordinator's own context would consume ~80K tokens of verbose tool output. What is the recommended architecture?",
      "options": [
        "Use prompt caching to make the 80K tokens of tool output cost-free, eliminating the need for delegation",
        "Split the work across 10 parallel coordinator instances, each exploring 50 files, then merge their full outputs",
        "Load all 500 files into the coordinator's 1M-token context window since it has sufficient capacity for the full exploration",
        "Spawn a subagent to investigate the test coverage question — the subagent burns tens of thousands of tokens in its own context but returns only a condensed 1,000–2,000-token structured summary to the coordinator"
      ],
      "answer": 3,
      "explanation": "Domain 5 §5.4 recommends: 'Subagent delegation for verbose exploration — spawn subagents to investigate specific questions while the main agent preserves high-level coordination; a subagent may burn tens of thousands of tokens but returns only a condensed 1,000–2,000-token summary.' This keeps the coordinator's context clean for synthesis and decision-making.",
      "distractorRationale": [
        "Prompt caching reduces cost but tokens still occupy the window and degrade attention — it does not eliminate the context rot problem (non-existent-feature archetype — misattributing caching's function)",
        "10 parallel coordinators with full outputs still require merging 80K+ tokens somewhere — the problem is not parallelism but keeping the coordination context clean (over-engineering archetype)",
        "Loading 80K of verbose tool output into the coordinator causes context rot — 'more context ≠ better' and the coordinator needs clean context for high-level decisions, not raw exploration data (over-provisioning archetype)",
        "correct"
      ],
      "ref": "Domain 5 §5.4 (subagent delegation, condensed 1-2K summaries, coordinator preservation)"
    },
    {
      "id": "D5-024",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "structured-state-persistence-manifest-resume",
      "cluster": "",
      "stem": "A multi-agent research workflow crashes mid-execution after completing 3 of 5 planned analysis phases. When the system restarts, it must resume from phase 4 without re-running the completed work. What pattern enables this crash recovery?",
      "options": [
        "Re-run all 5 phases from scratch since partial state from a crashed session cannot be trusted for accuracy",
        "Each agent exports state to a known location; the coordinator loads a manifest on resume and injects it into agent prompts — structured state persistence with files like progress.md (what's done, what's next) updated at end of every phase",
        "Rely on the model's memory of the prior session since conversation history is automatically preserved across crashes",
        "Store the full conversation history in a database and replay all messages to the model on restart to reconstruct its internal state"
      ],
      "answer": 1,
      "explanation": "Domain 5 §5.4 describes structured state persistence for crash recovery: 'each agent exports state to a known location; the coordinator loads a manifest on resume and injects it into agent prompts.' The memory-tool guidance reinforces this: 'ASSUME INTERRUPTION… you risk losing any progress not recorded in your memory directory.' The multi-session manifest pattern uses progress.md and checklist.md.",
      "distractorRationale": [
        "Re-running from scratch wastes completed work and ignores the checkpointing principle from Domain 5 §5.3: 'combine model adaptability with deterministic safeguards like retry logic and regular checkpoints' (over-engineering archetype)",
        "correct",
        "Conversation history is NOT automatically preserved across crashes — sessions are ephemeral unless state is explicitly persisted to files/storage (non-existent-feature archetype)",
        "Replaying full conversation history is extremely expensive, may exceed context limits, and the model processes it as new input rather than 'remembering' — injecting a structured summary is far more efficient (over-engineering archetype)"
      ],
      "ref": "Domain 5 §5.4 (structured state persistence, manifest-on-resume, memory-tool guidance, multi-session pattern)"
    },
    {
      "id": "D5-025",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "field-level-confidence-calibration",
      "cluster": "",
      "stem": "An extraction system reports confidence scores for each extracted field. The team routes fields with confidence ≥ 0.85 to auto-acceptance and fields below to human review. After deployment, they discover that 'date_of_service' fields at 0.85 confidence are actually correct only 60% of the time, while 'patient_name' fields at 0.85 confidence are correct 95% of the time. What does this reveal?",
      "options": [
        "Field-level confidence must be calibrated against a labeled validation set per field — a raw 0.85 score means different things for different fields; a single threshold across all fields produces inconsistent quality",
        "The threshold should be raised to 0.95 globally to catch the poorly-calibrated date_of_service field",
        "The confidence model is broken and should be replaced with a separate trained classifier that produces calibrated probabilities",
        "Date fields are inherently harder to extract so they should always be routed to human review regardless of confidence"
      ],
      "answer": 0,
      "explanation": "Domain 5 §5.5 states: 'Field-level confidence must be calibrated against a labeled validation set — a raw confidence score is meaningless until you've shown 0.9 confidence ≈ ~90% empirical accuracy for that field.' The discovery shows different fields have different calibration curves — a universal threshold is inappropriate.",
      "distractorRationale": [
        "correct",
        "Raising the global threshold is a blunt fix that will send many correctly-extracted patient_name fields (95% accuracy at 0.85) to unnecessary human review, wasting reviewer capacity (over-engineering archetype)",
        "Training a separate classifier is over-engineered before field-specific threshold calibration has been tried — the existing confidence scores may be useful once properly calibrated per field (over-engineering archetype)",
        "Blanket-routing all date fields ignores that some date extractions may be highly accurate at higher confidence levels — the solution is calibration, not categorical exclusion (heuristic-guess-on-ambiguity archetype)"
      ],
      "ref": "Domain 5 §5.5 (field-level confidence calibration, labeled validation set)"
    },
    {
      "id": "D5-026",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "easy",
      "concept": "clear-between-unrelated-tasks",
      "cluster": "",
      "stem": "A developer uses Claude Code for two completely unrelated tasks in sequence: first debugging a payment service, then writing documentation for an auth module. After switching tasks, the model occasionally references payment service patterns when answering auth module questions. What is the correct action?",
      "options": [
        "Start adding explicit 'ignore previous context' instructions at the beginning of each new question about the auth module",
        "Use /compact to summarize the payment debugging into a shorter form before starting the auth documentation task",
        "Use /clear between unrelated tasks to reset context — /compact is for reducing context within the same ongoing task, while /clear removes irrelevant prior context entirely",
        "Continue in the same session since the model should be able to distinguish between the two topics based on the current question"
      ],
      "answer": 2,
      "explanation": "Domain 5 §5.4 distinguishes: '/compact — reduce context by summarizing history during extended exploration when context fills with verbose discovery output; /clear between unrelated tasks.' The payment debugging context is entirely irrelevant to auth documentation and actively causes confusion — /clear is the correct tool.",
      "distractorRationale": [
        "Prompt instructions cannot override the model's attention to prior context tokens that are physically present in the window — this is probabilistic and doesn't remove the interference (probabilistic-control-for-a-hard-requirement archetype)",
        "/compact summarizes but preserves context — the payment debugging context would remain (in condensed form) and continue to influence responses about the unrelated auth module (blame-the-wrong-component archetype — wrong tool for the job)",
        "correct",
        "The model cannot reliably distinguish which prior context is relevant when unrelated topics share similar vocabulary (e.g., both involve services, APIs, error handling) — this is context rot in action (heuristic-guess-on-ambiguity archetype)"
      ],
      "ref": "Domain 5 §5.4 (/compact vs /clear); Key exam takeaways"
    },
    {
      "id": "D5-027",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "query-at-end-30-percent",
      "cluster": "",
      "stem": "A research system aggregates 15 source documents (total ~200K tokens) and appends the synthesis query at the beginning: 'Based on the following documents, identify the top 3 emerging trends...' followed by all documents. The output quality is mediocre. What positioning change could improve response quality by up to ~30%?",
      "options": [
        "Reduce the documents to their first paragraphs only, keeping the query at the beginning, to minimize context rot",
        "Repeat the query both at the beginning and end of the documents to reinforce what the model should focus on",
        "Place the query in the middle of the documents to ensure equal attention to documents before and after the query",
        "Place the longform documents at the top with key-findings summaries and explicit section headers, then put the synthesis query at the end — queries at the end can improve response quality by up to ~30% on complex multi-doc inputs"
      ],
      "answer": 3,
      "explanation": "Domain 5 §5.1 states: 'Put longform data at the top (queries at the end can improve response quality by up to ~30% on complex multi-doc inputs); structure documents with XML + metadata.' This leverages the U-shaped attention pattern: the model attends most strongly to the beginning (where the data now sits) and the end (where the query now sits).",
      "distractorRationale": [
        "Reducing documents to first paragraphs destroys potentially relevant information — the fix is positioning, not aggressive truncation (silent-suppression archetype — loses data)",
        "Repeating the query consumes additional tokens without addressing the positioning problem and has no documented benefit — the ~30% improvement comes from data-at-top + query-at-end specifically (over-engineering archetype)",
        "Placing the query in the middle is the worst possible position per the 'lost in the middle' U-shaped attention curve — middle-placed content receives the least attention (blame-the-wrong-component archetype — makes the problem worse)",
        "correct"
      ],
      "ref": "Domain 5 §5.1 (query at end, ~30% improvement, longform data at top); Key exam takeaways"
    },
    {
      "id": "D5-028",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "escalation-policy-gap-vs-offer-resolution",
      "cluster": "",
      "stem": "A customer contacts support asking for a price adjustment because a competitor offers the same product for 15% less. The company's policy covers own-site price drops within 30 days but says nothing about competitor price matching. The agent's tools can process refunds and adjustments for own-site matches. What should the agent do?",
      "options": [
        "Deny the request and explain that the policy only covers own-site price adjustments, offering to monitor for future own-site drops",
        "Process a 15% adjustment using the available refund tool since the customer's request is reasonable and the tool technically supports it",
        "Escalate to a human agent — the request involves a policy gap (competitor price-match when policy only addresses own-site adjustments), which is an explicit escalation trigger",
        "Use the model's judgment to determine whether this case warrants an exception and process accordingly"
      ],
      "answer": 2,
      "explanation": "Domain 5 §5.2 lists 'Policy exceptions or gaps — not merely complex cases, but situations policy doesn't cover or that require an exception (e.g., competitor price matching when policy only addresses own-site adjustments)' as an explicit escalation trigger. The agent should not deny (that's a policy decision for humans) nor process an unauthorized exception.",
      "distractorRationale": [
        "Denying the request is making a policy decision the agent isn't authorized to make — the policy has a gap (no mention of competitor matching), which means a human should decide, not the agent (heuristic-guess-on-ambiguity archetype)",
        "Processing an unauthorized adjustment because 'the tool technically supports it' violates the principle that available tools ≠ authorized actions — this is a policy gap requiring human judgment (probabilistic-control-for-a-hard-requirement archetype)",
        "correct",
        "Using the model's judgment for policy exceptions is exactly what Domain 5 §5.2 warns against — models cannot reliably make policy-exception decisions; that's why policy gaps trigger escalation (confidence/sentiment-as-proxy archetype)"
      ],
      "ref": "Domain 5 §5.2 (policy gap escalation trigger, competitor price-match example); confusable-pairs D5 'escalate immediately vs offer resolution first'"
    },
    {
      "id": "D5-029",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "silent-suppression-synthesis",
      "cluster": "",
      "stem": "A coordinator receives results from 3 subagents for a competitive analysis report. The market-data subagent encountered a rate-limit error but, to avoid delaying the report, returns an empty dataset marked as successful (isError: false, results: []). The synthesis agent produces a report stating 'No significant market data was found for this quarter.' What failure mode does this represent?",
      "options": [
        "Over-engineering — the system should have a separate monitoring service that detects rate-limit errors independently of the subagent pipeline",
        "Correct behavior — the subagent properly handled the rate-limit error by returning an empty result, and the synthesis agent accurately reported what it received",
        "Blame-the-wrong-component — the synthesis agent should have detected the empty result was suspicious and requested a retry",
        "Silent suppression — the subagent returned an empty result marked as success, causing the coordinator to synthesize a confident but incorrect conclusion ('no market data') over what is actually missing data due to a rate-limit failure"
      ],
      "answer": 3,
      "explanation": "Domain 5 §5.3 describes two symmetric anti-patterns, one being 'silently suppressing errors (returning empty results as success) — the coordinator synthesizes a confident answer over missing data.' The rate-limit is an access failure (retryable) that should have been returned as isError:true with failure_type:'rate_limited' so the coordinator could retry or degrade gracefully with a coverage annotation.",
      "distractorRationale": [
        "Adding separate monitoring infrastructure doesn't fix the architectural flaw that the subagent misclassifies errors as empty results — the root cause is in the subagent's error handling (over-engineering archetype)",
        "This is NOT correct behavior — a rate-limit error is an access failure, not a valid empty result; marking it as success violates the 'access failure ≠ empty result' distinction from Domain 5 §5.3 (heuristic-guess-on-ambiguity archetype)",
        "The synthesis agent cannot reliably distinguish 'legitimately no data' from 'data unavailable due to error' when both arrive as empty successful results — the fix must be upstream in the subagent's error reporting (blame-the-wrong-component archetype — blaming the wrong layer)",
        "correct"
      ],
      "ref": "Domain 5 §5.3 (silent suppression anti-pattern, access failure vs empty result)"
    },
    {
      "id": "D5-030",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "compaction-tuning-recall-then-precision",
      "cluster": "",
      "stem": "A team is tuning their Claude Code workflow for a long-running extraction task. They want to configure compaction behavior to retain maximum useful context. What is the recommended tuning priority?",
      "options": [
        "Disable compaction entirely and rely on manual /clear commands to manage context, since automated summarization cannot be trusted for extraction tasks",
        "Maximize recall first, then precision — ensure compaction retains all potentially relevant information before optimizing for conciseness",
        "Maximize precision first, then recall — aggressively compact to the smallest possible summary to preserve context budget for new work",
        "Balance recall and precision equally from the start using an F1-score optimization approach"
      ],
      "answer": 1,
      "explanation": "Domain 5 §5.4 recommends: 'tune compaction by maximizing recall first, then precision.' This ensures no critical information is lost during compaction before optimizing for conciseness. Losing a critical fact is worse than retaining some redundancy.",
      "distractorRationale": [
        "Disabling compaction entirely means context will eventually fill and degrade without any management — the model will hit context rot; manual /clear loses all history rather than preserving key findings (over-engineering archetype)",
        "correct",
        "Precision-first compaction risks discarding critical context that cannot be recovered — in extraction tasks, losing a discovered pattern or field mapping is more costly than keeping some redundancy (silent-suppression archetype — premature information loss)",
        "F1 balancing is a machine-learning concept not applicable to compaction tuning — the study material gives a clear sequential priority: recall then precision (over-engineering archetype)"
      ],
      "ref": "Domain 5 §5.4 (compaction tuning: maximize recall first, then precision)"
    },
    {
      "id": "D5-031",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "subagent-metadata-requirements",
      "cluster": "",
      "stem": "A research subagent returns findings to the coordinator as: 'The renewable energy market is growing rapidly, with solar installations increasing significantly in recent years.' The coordinator cannot assess recency, source quality, or scope. What output requirement was violated?",
      "options": [
        "The coordinator should infer the recency from the subagent's query parameters rather than requiring it in the output",
        "The subagent must include metadata — dates, source locations, and methodological context — in structured outputs to support accurate downstream synthesis and temporal disambiguation",
        "The subagent should have used more specific language like 'very rapidly' and 'extremely significantly' to convey magnitude",
        "The subagent should include its self-assessed confidence score so the coordinator can weight the finding appropriately"
      ],
      "answer": 1,
      "explanation": "Domain 5 §5.1 states: 'require subagents to include metadata (dates, source locations, methodological context) in structured outputs to support accurate downstream synthesis.' Domain 5 §5.6 reinforces: 'require publication/collection dates in structured outputs so temporal differences aren't misread as contradictions.' The finding lacks all temporal and source context.",
      "distractorRationale": [
        "Inferring recency from query parameters is unreliable — the subagent may have found older cached results, or the source may be outdated; actual publication dates in the output are the only trustworthy signal (blame-the-wrong-component archetype — wrong layer to fix)",
        "correct",
        "Vague intensifiers ('very', 'extremely') add no precision — the problem is missing structured metadata (dates, percentages, sources), not insufficient adjectives (heuristic-guess-on-ambiguity archetype)",
        "Self-reported model confidence is explicitly called poorly calibrated in Domain 5 §5.2 — what's needed is source metadata, not a confidence score (confidence/sentiment-as-proxy archetype)"
      ],
      "ref": "Domain 5 §5.1 (subagent metadata requirements); §5.6 (publication/collection dates, temporal data)"
    },
    {
      "id": "D5-032",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "work-one-feature-mark-complete-after-verification",
      "cluster": "",
      "stem": "A multi-session support workflow uses the memory tool to track resolution of a 3-issue customer case across sessions. After session 2, the agent marks issue #2 (shipping address change) as complete in progress.md because it called the update_address tool successfully. In session 3, it discovers the address change was rejected by a downstream validation system. What practice was violated?",
      "options": [
        "Work one feature at a time and mark complete only after end-to-end verification — the agent marked the issue complete based on the tool call succeeding without verifying the downstream outcome",
        "The agent should never mark anything complete in progress files since downstream systems can always reject changes later",
        "The agent should have processed all 3 issues in a single session to avoid cross-session state inconsistencies",
        "The memory tool should automatically verify tool-call outcomes before allowing status updates to progress files"
      ],
      "answer": 0,
      "explanation": "Domain 5 §5.4 states in the multi-session manifest pattern: 'Work one feature at a time; mark complete only after end-to-end verification.' The agent violated this by marking issue #2 complete based solely on the tool call succeeding (a local operation) without confirming the change propagated through the full system.",
      "distractorRationale": [
        "correct",
        "Never marking anything complete would make progress tracking useless — the correct practice is marking complete AFTER verification, not never (over-engineering archetype)",
        "Forcing all issues into one session ignores that multi-session workflows are a legitimate and recommended pattern (memory tool, progress.md) — the issue is premature completion marking, not session boundaries (over-engineering archetype)",
        "The memory tool provides file operations, not automated verification — it's a persistence mechanism; verification logic is the architect's responsibility (non-existent-feature archetype)"
      ],
      "ref": "Domain 5 §5.4 (multi-session manifest pattern: work one feature, mark complete after e2e verification)"
    },
    {
      "id": "CG-001",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "plan-mode-vs-direct-execution",
      "cluster": "",
      "stem": "A developer asks Claude Code to restructure a monolithic Express application into three microservices, affecting 40+ files with multiple valid service-boundary decisions. What is the correct first step?",
      "options": [
        "Start with direct execution to generate the refactoring quickly and review afterward",
        "Ask Claude to generate all three microservices in parallel using subagents",
        "Enter plan mode so Claude researches and proposes an approach before making any file edits",
        "Switch to a higher-tier model with a larger context window to handle all files at once"
      ],
      "answer": 2,
      "explanation": "Plan mode is designed for multi-file, architectural changes with multiple valid approaches. It lets Claude research and propose before committing to edits, preventing costly rework. The complexity is stated up front in the requirements.",
      "distractorRationale": [
        "Direct execution on a 40-file architectural change risks costly rework — plan mode prevents this by proposing before editing",
        "Subagent parallelization doesn't address the need to decide the approach first — you'd parallelize implementation after the plan",
        "correct",
        "Over-engineering archetype: a larger context window doesn't improve decision quality for architectural choices"
      ],
      "ref": "Domain 3 §3.4, exam-strategy principle #3"
    },
    {
      "id": "CG-002",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "easy",
      "concept": "ci-headless-mode",
      "cluster": "",
      "stem": "A team's CI pipeline runs Claude Code to analyze pull requests for security issues, but the job hangs indefinitely waiting for input. What is the correct fix?",
      "options": [
        "Add the -p flag to the claude command",
        "Set the environment variable CLAUDE_HEADLESS=true before invoking Claude",
        "Redirect stdin from /dev/null to prevent interactive prompts",
        "Add the --batch flag to enable non-interactive processing"
      ],
      "answer": 0,
      "explanation": "The -p (--print) flag is the correct way to run Claude Code non-interactively. It reads the prompt, prints the result to stdout, and exits without waiting for user input — exactly what CI pipelines require.",
      "distractorRationale": [
        "correct",
        "Non-existent feature archetype: CLAUDE_HEADLESS=true does not exist",
        "Redirecting stdin from /dev/null is a Unix workaround that doesn't properly address Claude Code's command syntax",
        "Non-existent feature archetype: --batch flag does not exist"
      ],
      "ref": "Domain 3 §3.6, Sample Q10"
    },
    {
      "id": "CG-003",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "skill-vs-claude-md",
      "cluster": "",
      "stem": "A team has a 200-line deployment procedure that developers invoke 2-3 times per sprint. Currently it lives in the project CLAUDE.md. Developers report that Claude Code sessions feel slow and occasionally ignore unrelated coding conventions. What is the correct fix?",
      "options": [
        "Split the deployment procedure into a path-scoped rule triggered by deployment config files",
        "Move the deployment procedure into a skill at .claude/skills/deploy/SKILL.md",
        "Shorten the CLAUDE.md by removing all coding conventions and keeping only the deployment steps",
        "Use @import to reference the deployment procedure from a separate file"
      ],
      "answer": 1,
      "explanation": "Skills are on-demand task-specific workflows that cost zero tokens until invoked. Moving a long procedure from always-loaded CLAUDE.md to a skill eliminates the context bloat causing slowness and rule-ignoring, while keeping it available when needed.",
      "distractorRationale": [
        "Path-scoped rules are for conventions tied to file types, not for on-demand procedures — and deployment isn't triggered by reading a file",
        "correct",
        "Removing coding conventions loses always-needed standards; the procedure is the problem, not the conventions",
        "@import does NOT save context/tokens — imports are expanded at launch. This is a common exam trap"
      ],
      "ref": "Domain 3 §3.3, confusable-pairs: Skills vs CLAUDE.md/rules"
    },
    {
      "id": "CG-004",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "hard",
      "concept": "independent-review-instance",
      "cluster": "independent-review-instance",
      "stem": "A CI pipeline uses Claude Code to generate unit tests for new code, then immediately asks the same session to review those tests for quality. The team notices the reviews rarely flag issues even when tests are clearly inadequate. What is the root cause and fix?",
      "options": [
        "The review prompt lacks few-shot examples — add examples of bad tests to catch",
        "The model needs a higher-tier model for review tasks — switch to Opus for the review step",
        "The session's context window is full — add /compact between generation and review",
        "The generating session is biased toward its own work — use an independent review instance"
      ],
      "answer": 3,
      "explanation": "An independent review instance is more effective at reviewing code than the same session that generated it. The generating session retains its own reasoning context and is biased toward code it just wrote — it won't challenge its own decisions.",
      "distractorRationale": [
        "Few-shot examples help with format/criteria but don't address the fundamental self-review bias — a fresh instance catches more regardless",
        "Over-engineering archetype: the issue is architectural (self-review bias), not model capability",
        "Context window fullness would cause different symptoms (degraded responses, not biased approval); /compact doesn't fix reasoning bias",
        "correct"
      ],
      "ref": "Domain 3 §3.6, Domain 4 §4.6, confusable-pairs: Independent review vs self-review"
    },
    {
      "id": "CG-005",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "claude-md-hierarchy",
      "cluster": "",
      "stem": "A new team member joins and reports that Claude Code doesn't follow the team's TypeScript formatting rules (2-space indent, trailing commas). Other team members have no issues. The rules are confirmed to exist. Where are the rules most likely located?",
      "options": [
        "In a .claude/rules/typescript.md file with an incorrect paths: glob",
        "In a skill with context: fork that isolates the rules from the main session",
        "In the user-level ~/.claude/CLAUDE.md on other team members' machines",
        "In the project's CLAUDE.local.md which is gitignored"
      ],
      "answer": 2,
      "explanation": "If rules work for existing team members but not a new joiner, the rules are in user-level ~/.claude/CLAUDE.md (personal, not version-controlled, not shared). The fix is to move them to project-level .claude/CLAUDE.md so they're committed to VCS and available to everyone.",
      "distractorRationale": [
        "An incorrect glob would affect all team members equally, not just new joiners",
        "A context: fork skill isolates output, not rules — and skills are project-scoped (shared via VCS), so all members would have it",
        "correct",
        "CLAUDE.local.md is gitignored but exists per-machine — a new member wouldn't have it, but this is for personal overrides, not team standards"
      ],
      "ref": "Domain 3 §3.1, confusable-pairs: Project CLAUDE.md vs user ~/.claude/CLAUDE.md"
    },
    {
      "id": "CG-006",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "hard",
      "concept": "subagent-context-isolation",
      "cluster": "subagent-context-isolation",
      "stem": "A developer configures a code-reviewer subagent to review authentication modules. The coordinator has already read and analyzed the project's security policy document. The subagent produces a review that ignores all policy-specific requirements. What is the root cause?",
      "options": [
        "The coordinator should use resume instead of spawning a subagent to maintain shared context",
        "The subagent's model is too weak — upgrade it to Opus for better comprehension",
        "The subagent's tool restrictions prevent it from reading the security policy file",
        "The subagent doesn't inherit the coordinator's conversation history — the security policy must be passed explicitly in the Agent tool's prompt"
      ],
      "answer": 3,
      "explanation": "Subagents have isolated context — they do NOT inherit the coordinator's conversation history, tool results, or system prompt. The only parent-to-child channel is the Agent tool's prompt string. All needed context (including the security policy content or file path) must be passed explicitly.",
      "distractorRationale": [
        "Resume continues the same session; it doesn't create a scoped subagent. This conflates two different patterns",
        "Blame-the-wrong-component archetype: model capability isn't the issue — context isolation is",
        "Tool restrictions (tools: [Read, Grep]) would still allow reading the file — the issue is the subagent doesn't know to look for it without being told",
        "correct"
      ],
      "ref": "Domain 1 §2, confusable-pairs: Subagent context isolation"
    },
    {
      "id": "CG-007",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "easy",
      "concept": "iterative-refinement-examples",
      "cluster": "",
      "stem": "A developer asks Claude Code to implement a date parser but the output handles edge cases inconsistently across runs. Prose instructions like 'handle invalid dates gracefully' produce different behavior each time. What is the most effective fix?",
      "options": [
        "Provide 2-3 concrete input/output examples showing expected behavior for edge cases",
        "Add a system prompt instruction saying 'be consistent with edge case handling'",
        "Switch to plan mode so Claude thinks through edge cases before implementing",
        "Increase the temperature to 0 for deterministic output"
      ],
      "answer": 0,
      "explanation": "Concrete input/output examples are the most effective way to communicate expected transformations when prose is interpreted inconsistently. They teach the model the exact decision boundary for edge cases, producing consistent output across runs.",
      "distractorRationale": [
        "correct",
        "Probabilistic control archetype: vague instructions like 'be consistent' drift between runs — they're the problem, not the fix",
        "Plan mode helps with architectural decisions, not with communicating specific edge-case behavior — the model still needs to know what 'gracefully' means",
        "Non-existent feature / out-of-scope: temperature is an API parameter not a Claude Code config, and doesn't address the ambiguity problem"
      ],
      "ref": "Domain 3 §3.5, Domain 4 §4.2"
    },
    {
      "id": "CG-008",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "context-degradation-exploration",
      "cluster": "",
      "stem": "During a long code generation session exploring a large codebase, Claude Code starts referencing 'typical patterns' instead of the specific classes it discovered earlier. What is the recommended mitigation?",
      "options": [
        "Start a completely new session and re-explore the entire codebase from scratch",
        "Add all discovered class names to CLAUDE.md so they persist across the session",
        "Use /compact to summarize history and free context, or delegate verbose exploration to subagents that return condensed summaries",
        "Increase the model's context window by switching to a 1M-token model"
      ],
      "answer": 2,
      "explanation": "/compact reduces context by summarizing history during extended exploration. Alternatively, delegating verbose exploration to subagents preserves high-level coordination in the main agent while subagents return only condensed 1-2K token summaries. Both address context rot without losing progress.",
      "distractorRationale": [
        "Starting fresh loses all progress and requires expensive re-exploration — /compact and subagent delegation preserve key findings",
        "CLAUDE.md loads at session start and adds to context cost; it doesn't solve mid-session degradation from accumulated tool results",
        "correct",
        "Larger context window archetype: bigger window does NOT improve attention quality — accuracy degrades as tokens grow regardless of window size"
      ],
      "ref": "Domain 5 §5.4, confusable-pairs: Bigger context window vs better curation"
    },
    {
      "id": "CG-009",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "rules-path-scoping",
      "cluster": "",
      "stem": "A project has React component conventions (use hooks, no class components) and Terraform conventions (always tag resources, use modules). These apply to files spread across many directories. What is the best way to configure Claude Code?",
      "options": [
        "Put both sets of conventions in the project CLAUDE.md since they're always needed",
        "Create subdirectory CLAUDE.md files in each React and Terraform directory",
        "Create two skills — one for React work and one for Terraform work",
        "Create two .claude/rules/ files with paths: globs — one for **/*.tsx and one for terraform/**/*"
      ],
      "answer": 3,
      "explanation": "Path-scoped rules in .claude/rules/ with glob patterns are designed for conventions tied to file types spread across directories. They load only when matching files are touched (saving tokens) and span multiple directories with a single file — which subdirectory CLAUDE.md cannot do.",
      "distractorRationale": [
        "Loading both convention sets in every session wastes context when working on only React or only Terraform files — path-scoped rules load lazily",
        "Subdirectory CLAUDE.md only applies to one directory subtree — React files spread across many directories would need dozens of copies",
        "Skills are for on-demand task-specific workflows/procedures, not for always-applicable conventions triggered by file type",
        "correct"
      ],
      "ref": "Domain 3 §3.2, confusable-pairs: .claude/rules/ glob vs per-directory CLAUDE.md"
    },
    {
      "id": "CG-010",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "hard",
      "concept": "structured-output-ci",
      "cluster": "structured-output-ci",
      "stem": "A CI pipeline uses Claude Code with -p to extract function signatures from source files and post them as structured PR annotations. The team needs guaranteed valid JSON output with specific fields (name, params, returnType). What is the correct approach?",
      "options": [
        "Use tool_choice: any with a tool definition containing the required schema",
        "Use --output-format json with --json-schema to constrain the structured output",
        "Parse Claude's text output with a JSON regex extractor and retry on parse failure",
        "Add a system prompt instruction saying 'always respond with valid JSON containing name, params, and returnType fields'"
      ],
      "answer": 1,
      "explanation": "--output-format json combined with --json-schema constrains Claude Code's output to the specified schema, with the result landing in the structured_output field. This is the native Claude Code CI mechanism for guaranteed schema-compliant structured output in non-interactive mode.",
      "distractorRationale": [
        "tool_choice is a Messages API parameter, not a Claude Code CLI feature — this conflates the API with the CLI tool",
        "correct",
        "Over-engineering: regex extraction is fragile and retry loops add latency/cost; native schema constraint eliminates the problem at generation time",
        "Probabilistic control archetype: prompt instructions have a non-zero failure rate for format compliance — insufficient for CI that needs guaranteed valid JSON"
      ],
      "ref": "Domain 3 §3.6, Domain 4 §4.3"
    },
    {
      "id": "CG-011",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "context-fork-skill",
      "cluster": "",
      "stem": "A team creates a skill that analyzes the entire codebase architecture and produces a verbose 15,000-token report. When invoked, the report floods the main conversation context, causing subsequent coding tasks to degrade. What skill configuration fixes this?",
      "options": [
        "Add allowed-tools: Read,Grep,Glob to restrict the skill's tool access",
        "Move the skill to ~/.claude/skills/ so it runs at user scope instead of project scope",
        "Split the skill into 5 smaller skills that each analyze one module",
        "Add context: fork to run the skill in an isolated subagent context"
      ],
      "answer": 3,
      "explanation": "context: fork runs the skill in an isolated subagent context with no access to conversation history. Its verbose output stays isolated and only a summary returns to the main conversation, preventing context pollution from exploratory/verbose tasks.",
      "distractorRationale": [
        "Restricting tools limits what the skill can do but doesn't prevent its output from flooding the main context",
        "User vs project scope controls who has the skill, not how its output is handled — it would still flood the context",
        "Over-engineering: splitting adds maintenance burden without solving the core problem of verbose output polluting the main conversation",
        "correct"
      ],
      "ref": "Domain 3 §3.3, confusable-pairs: context: fork vs default skill context"
    },
    {
      "id": "CG-012",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "hard",
      "concept": "hook-prerequisite-gate",
      "cluster": "",
      "stem": "A Claude Code workflow generates database migration scripts. Company policy requires that every migration must have a corresponding rollback script before it can be applied. Despite clear CLAUDE.md instructions, Claude occasionally applies migrations without generating rollbacks first. What is the correct fix?",
      "options": [
        "Switch to plan mode for all migration tasks so Claude always plans before executing",
        "Enhance the CLAUDE.md instructions with few-shot examples showing the correct migration-then-rollback sequence",
        "Add a routing classifier that detects migration intent and enforces the sequence",
        "Implement a PreToolUse hook that denies the Bash tool for migration-apply commands unless a rollback file exists"
      ],
      "answer": 3,
      "explanation": "When a requirement is hard (policy compliance with financial/data consequences), use a programmatic prerequisite gate — a PreToolUse hook returning deny unless the precondition is met. Prompt instructions have a non-zero failure rate and are insufficient for deterministic enforcement.",
      "distractorRationale": [
        "Plan mode proposes before editing but doesn't enforce ordering constraints — Claude could still plan to skip the rollback",
        "Probabilistic control archetype: few-shot examples improve compliance rates but cannot guarantee it — the scenario states instructions are already being skipped",
        "Over-engineering archetype: a routing classifier adds ML infrastructure before simpler deterministic enforcement has been tried",
        "correct"
      ],
      "ref": "Domain 1 §6-7, Sample Q1, exam-strategy principle #1"
    },
    {
      "id": "CG-013",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "easy",
      "concept": "memory-command-diagnosis",
      "cluster": "",
      "stem": "A developer notices that Claude Code follows different coding standards depending on which directory they launch it from. What is the canonical way to diagnose which configuration files are actually loaded in the current session?",
      "options": [
        "Inspect the .claude/settings.json file for loaded rule paths",
        "Run /memory to list all loaded CLAUDE.md, rules, and memory files",
        "Check ~/.claude/config.json for the active configuration",
        "Run claude --show-config to display the merged configuration"
      ],
      "answer": 1,
      "explanation": "/memory lists all CLAUDE.md, CLAUDE.local.md, and rules files loaded in the current session and lets you open/edit them. It is the canonical way to verify which memory files are loaded and diagnose inconsistent behavior across sessions.",
      "distractorRationale": [
        "settings.json controls permissions, not the loaded rule/memory configuration",
        "correct",
        "Non-existent feature: ~/.claude/config.json is not the configuration mechanism — CLAUDE.md hierarchy is",
        "Non-existent feature: --show-config flag does not exist in Claude Code"
      ],
      "ref": "Domain 3 §3.1"
    },
    {
      "id": "CG-014",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "session-resume-stale-results",
      "cluster": "",
      "stem": "A developer spent an hour having Claude Code analyze a complex codebase, then closed the session. Overnight, a teammate merged significant refactoring changes. The developer wants to continue the analysis the next morning. What is the correct approach?",
      "options": [
        "Fork the old session to preserve the baseline and explore the refactored code in the fork",
        "Resume the session but inform Claude of the specific files that changed for targeted re-analysis",
        "Start a fresh session and re-explore the entire codebase from scratch",
        "Resume the session with --resume since the analysis context is preserved in the transcript"
      ],
      "answer": 1,
      "explanation": "When prior context is mostly valid but some tool results are stale due to file changes, resume the session and inform the agent of specific file changes for targeted re-analysis. This preserves the hour of analysis work while updating only what changed.",
      "distractorRationale": [
        "Forking branches conversation history for alternatives, not for updating stale data — and the original analysis isn't an 'alternative' to discard",
        "correct",
        "Starting fresh loses the entire hour of analysis work unnecessarily — most of the codebase is unchanged",
        "Resuming without informing about changes means Claude will reference stale file contents from the transcript — its analysis of modified files will be wrong"
      ],
      "ref": "Domain 1 §5, Domain 5 §5.4, confusable-pairs: Resume vs start-fresh-with-summary"
    },
    {
      "id": "CG-015",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "single-vs-sequential-messages",
      "cluster": "",
      "stem": "A developer has three unrelated bugs to fix: a null pointer in auth.ts, a missing import in utils.ts, and a typo in config.ts. What is the most effective way to have Claude Code address them?",
      "options": [
        "Describe all three bugs in a single detailed message so Claude can reconcile any interactions",
        "Fix them sequentially — describe one bug, let Claude fix it, then describe the next",
        "Create three parallel subagents to fix all bugs simultaneously",
        "Enter plan mode and have Claude plan fixes for all three before executing any"
      ],
      "answer": 1,
      "explanation": "Sequential iteration is correct for independent problems — fix them one at a time so each gets full attention and verification. A single message is for interdependent/interacting problems where Claude needs to reconcile them together.",
      "distractorRationale": [
        "Single detailed message is for interacting/interdependent problems — these bugs are in separate files with no interaction, so bundling wastes the reconciliation benefit",
        "correct",
        "Over-engineering: spawning three subagents for simple single-file fixes adds complexity without benefit — each fix is trivial",
        "Plan mode is for complex architectural decisions with multiple valid approaches, not for straightforward independent bug fixes"
      ],
      "ref": "Domain 3 §3.5, confusable-pairs: Single detailed message vs sequential fixes"
    },
    {
      "id": "CG-016",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "hard",
      "concept": "import-no-token-savings",
      "cluster": "",
      "stem": "A team's CLAUDE.md has grown to 3,000 tokens and developers want to reduce context costs. They propose splitting it into modular files and using @import to reference only the relevant sections. Will this achieve their goal?",
      "options": [
        "No — @import is deprecated in favor of skills which provide true lazy loading",
        "Yes — @import loads referenced files on demand, reducing token usage when sections aren't needed",
        "No — @import expands all referenced files at launch; use path-scoped .claude/rules/ files instead for token savings",
        "Yes — @import with max depth 4 limits recursive expansion and caps total token usage"
      ],
      "answer": 2,
      "explanation": "@import helps organization but does NOT reduce token/context cost — imports are expanded and loaded at launch. For actual token savings, use path-scoped .claude/rules/ files (load only when matching files are touched) or skills (zero cost until invoked).",
      "distractorRationale": [
        "@import is not deprecated; it works alongside skills. Skills do provide lazy loading, but the claim that @import is deprecated is false",
        "This is the common exam trap — @import does NOT provide on-demand/lazy loading; all imports expand at launch",
        "correct",
        "Max depth 4 prevents infinite recursion but doesn't provide token savings — all referenced content still loads at launch"
      ],
      "ref": "Domain 3 §3.1, confusable-pairs: @import vs path-scoped rules"
    },
    {
      "id": "CG-017",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "parallel-subagents",
      "cluster": "",
      "stem": "A code generation workflow needs to simultaneously run a style checker, a security scanner, and a test coverage analyzer on the same codebase. Each is independent and produces its own report. What is the correct architecture in the Claude Agent SDK?",
      "options": [
        "Create a single comprehensive analysis subagent with access to all three tool sets",
        "Run three separate Claude Code sessions and merge their outputs externally",
        "Chain the three checks sequentially in a fixed pipeline with gate checks between each step",
        "Have the coordinator emit multiple Agent tool_use blocks in a single response to run them concurrently"
      ],
      "answer": 3,
      "explanation": "Multiple Agent tool_use blocks in a single response trigger concurrent execution — independent subtasks finish in the time of the slowest rather than the sum. This is the SDK expression of the parallelization pattern for independent tasks.",
      "distractorRationale": [
        "Over-provisioning archetype: a single agent with all tool sets loses the separation of concerns and specialized instructions that make each check effective",
        "Running external sessions loses SDK orchestration benefits (error handling, result aggregation, context passing) and adds operational complexity",
        "Sequential chaining is for ordered dependencies — these checks are independent, so serial execution wastes time",
        "correct"
      ],
      "ref": "Domain 1 §3, confusable-pairs: Fixed pipeline vs dynamic decomposition"
    },
    {
      "id": "CG-018",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "medium",
      "concept": "few-shot-code-review",
      "cluster": "",
      "stem": "A CI-integrated Claude Code reviewer produces inconsistent severity ratings — sometimes flagging style issues as HIGH and missing actual null-pointer bugs. Detailed prose criteria exist but output still varies between runs. What is the most effective improvement?",
      "options": [
        "Replace the text criteria with a trained severity classifier that pre-filters findings",
        "Increase the review prompt length with more detailed descriptions of each severity level",
        "Provide 2-4 few-shot examples showing correct severity assignments with reasoning for each level",
        "Add a confidence threshold filter so only HIGH-confidence findings are reported"
      ],
      "answer": 2,
      "explanation": "Few-shot examples with reasoning are the single most effective technique for getting consistent, correctly-formatted output when instructions alone produce inconsistent results. They teach the decision boundary between severity levels through concrete cases.",
      "distractorRationale": [
        "Over-engineering archetype: a trained classifier adds ML infrastructure before simpler prompt optimization — and it's out of scope for the exam",
        "More prose instructions are the problem, not the solution — the scenario states detailed criteria already exist but produce inconsistent results",
        "correct",
        "Confidence/sentiment proxy archetype: self-reported confidence is poorly calibrated and a hard filter suppresses genuine findings (lowers recall)"
      ],
      "ref": "Domain 4 §4.1-4.2, exam-strategy principle #2"
    },
    {
      "id": "CG-019",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "easy",
      "concept": "explore-subagent",
      "cluster": "",
      "stem": "During a multi-phase code generation task, the initial discovery phase produces 20,000+ tokens of verbose file listings and dependency analysis that fills the context window before implementation begins. What built-in feature prevents this?",
      "options": [
        "Using context: fork on a custom skill dedicated to the discovery phase",
        "The Explore subagent isolates verbose discovery output in a separate context and returns summaries",
        "The /clear command removes all prior context while preserving CLAUDE.md instructions",
        "Setting max_tokens on the discovery phase limits how much output is generated"
      ],
      "answer": 1,
      "explanation": "The built-in Explore subagent isolates verbose discovery output in a separate context window and returns only summaries to the main conversation. It prevents context window exhaustion during multi-phase tasks by keeping verbose exploration contained.",
      "distractorRationale": [
        "context: fork on a custom skill works similarly but requires creating a skill; the Explore subagent is the built-in purpose-designed solution for this exact pattern",
        "correct",
        "/clear removes ALL context including valuable findings — it's for switching between unrelated tasks, not for preserving key discoveries while discarding verbose output",
        "max_tokens limits generation length but doesn't solve the problem of verbose results consuming the main context — the output still arrives"
      ],
      "ref": "Domain 3 §3.4"
    },
    {
      "id": "CG-020",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Code Generation with Claude Code",
      "difficulty": "hard",
      "concept": "multi-session-state-persistence",
      "cluster": "",
      "stem": "A team builds a multi-session code generation workflow where Claude Code generates a feature over several days. Between sessions, teammates may modify related files. The workflow must resume correctly after each break. What is the recommended state management pattern?",
      "options": [
        "Use fork_session at each resumption point to preserve the ability to roll back to any prior state",
        "Maintain a progress.md manifest recording what's done, what's next, and key decisions; each session reads it on start and updates it on end",
        "Store all intermediate state in CLAUDE.md so it's always loaded regardless of session",
        "Rely on session transcript persistence — resume with --resume and Claude will automatically detect file changes"
      ],
      "answer": 1,
      "explanation": "A structured manifest (progress.md or /memories/) that records completed work, pending items, and key decisions enables reliable multi-session workflows. Each session reads it to restore state without re-exploring, and updates it at the end. This survives file changes and session loss.",
      "distractorRationale": [
        "Fork creates conversation branches for exploring alternatives, not for managing sequential workflow state across sessions — each fork is a divergent path, not a checkpoint",
        "correct",
        "CLAUDE.md is for persistent instructions/conventions, not for mutable workflow state that changes every session — it would grow unbounded and bloat every session's context",
        "Session transcripts contain stale tool results when files change between sessions — Claude will reference outdated file contents without being informed of changes"
      ],
      "ref": "Domain 5 §5.4, Domain 1 §5"
    },
    {
      "id": "CI-001",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "headless-mode-flags",
      "cluster": "",
      "stem": "A team integrates Claude Code into their GitHub Actions workflow to generate test suggestions on every PR. The pipeline hangs indefinitely during the Claude Code step. The command used is: `claude \"Generate unit tests for changed files\"`. What is the correct fix?",
      "options": [
        "Add the --batch flag to indicate the command is running inside a CI pipeline",
        "Pipe /dev/null into stdin to prevent the interactive prompt from blocking",
        "Add the -p flag to run in non-interactive mode so Claude prints output and exits without waiting for user input",
        "Set the environment variable CLAUDE_HEADLESS=true before the command to enable batch mode"
      ],
      "answer": 2,
      "explanation": "The -p (--print) flag is the correct way to run Claude Code non-interactively. It reads the prompt, prints the result to stdout, and exits without waiting for input — exactly what CI pipelines require.",
      "distractorRationale": [
        "--batch is a non-existent flag — another made-up feature distractor",
        "While piping /dev/null is a generic Unix workaround, it doesn't properly address Claude Code's command syntax and may produce unexpected behavior",
        "correct",
        "CLAUDE_HEADLESS is a non-existent environment variable — this is a made-up feature distractor"
      ],
      "ref": "Domain 3 §3.6, exam-strategy non-existent-feature archetype"
    },
    {
      "id": "CI-002",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "structured-output-ci",
      "cluster": "structured-output-ci",
      "stem": "A CI pipeline uses Claude Code to analyze PRs and post inline comments. The team needs machine-parseable output to map findings to specific file locations. Which combination of flags produces structured JSON output suitable for automated comment posting?",
      "options": [
        "Use -p with --output-format text and parse the natural language output with regex",
        "Use -p with --output-format json and --json-schema to constrain the output structure, with results landing in the structured_output field",
        "Use -p with --output-format json to get machine-parseable structured findings",
        "Use -p with --stream-json to get real-time structured events that can be posted as they arrive"
      ],
      "answer": 1,
      "explanation": "For CI pipelines that need to map findings to specific file locations, --output-format json combined with --json-schema provides the most reliable machine-parseable output. The schema constrains the structure and results land in the structured_output field, making automated posting straightforward.",
      "distractorRationale": [
        "Parsing natural language with regex is fragile and unreliable — structured output exists precisely to avoid this",
        "correct",
        "While --output-format json alone gives structured output, without --json-schema the structure is unconstrained and may vary between runs, making reliable field extraction difficult",
        "stream-json is for event streams, not for producing a final structured result suitable for posting inline comments"
      ],
      "ref": "Domain 3 §3.6, Domain 4 §4.3"
    },
    {
      "id": "CI-003",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "false-positive-reduction",
      "cluster": "",
      "stem": "A team's automated Claude Code review pipeline flags ~40% false positives in the 'comment accuracy' category, causing developers to ignore all findings. The current prompt says: \"Check that code comments are accurate and flag any issues.\" What is the most effective fix?",
      "options": [
        "Replace the vague instruction with an explicit categorical criterion: \"Flag a comment ONLY when the behavior it claims contradicts the actual behavior of the code it describes\"",
        "Train a separate ML classifier on historical true/false positive data to filter Claude's output",
        "Add \"be conservative — only flag high-confidence issues\" to the prompt to reduce noise",
        "Increase the model's temperature to 0 to make outputs more deterministic and consistent"
      ],
      "answer": 0,
      "explanation": "Explicit categorical criteria define exactly what constitutes a flaggable issue, eliminating the model's fuzzy interpretation. 'Contradicts actual behavior' is testable and concrete, unlike 'accurate' which shifts between runs.",
      "distractorRationale": [
        "correct",
        "Over-engineering: building ML infrastructure before fixing the root cause (a vague prompt) — the exam rewards lowest-effort root-cause fixes first",
        "Meta-instructions about confidence drift between runs and suppress genuine findings — the model has no calibrated notion of its own certainty, leading to lower recall",
        "Temperature is an API parameter unrelated to Claude Code's CI integration and doesn't address the root cause of vague criteria"
      ],
      "ref": "Domain 4 §4.1, exam-strategy principle #2 (root cause, lowest effort)"
    },
    {
      "id": "CI-004",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "allowedTools-ci",
      "cluster": "",
      "stem": "A CI pipeline runs Claude Code with `-p` to review PRs, but the job intermittently hangs. Investigation reveals Claude attempts to use the Bash tool and waits for permission approval. Which fix prevents the hang while maintaining review capability?",
      "options": [
        "Add a PostToolUse hook that auto-approves all tool calls in CI environments",
        "Remove all tool access so Claude can only analyze code from the prompt context",
        "Add --allowedTools \"Read,Grep,Glob\" to pre-approve read-only tools so unattended runs don't hang on permission prompts",
        "Set --permission-mode plan to prevent any tool execution"
      ],
      "answer": 2,
      "explanation": "--allowedTools pre-approves specific tools so unattended CI runs don't hang waiting for interactive permission prompts. Restricting to Read, Grep, and Glob gives Claude the ability to explore code without write/execute risk.",
      "distractorRationale": [
        "PostToolUse fires after a tool returns, not before — it cannot approve pending permission requests. A PreToolUse hook could, but --allowedTools is the simpler, correct mechanism",
        "Removing all tool access severely limits review quality — Claude needs to read files to provide meaningful review feedback",
        "correct",
        "Plan mode prevents edits but still allows read tools; it doesn't address the permission-prompt hang for tools Claude tries to use — and it's meant for interactive exploration, not CI"
      ],
      "ref": "Domain 3 §3.6, Domain 1 §7 (hooks vs allowedTools)"
    },
    {
      "id": "CI-005",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "multi-pass-review",
      "cluster": "",
      "stem": "A team's automated review pipeline analyzes PRs averaging 12–15 changed files in a single Claude Code invocation. Developers report inconsistent depth — some files get thorough analysis while others get superficial comments, and occasionally findings contradict each other across files. What architectural change best addresses this?",
      "options": [
        "Run the same single-pass review three times and take the consensus findings",
        "Switch to a model with a larger context window so all files fit comfortably in a single pass",
        "Split the review into focused per-file analysis passes plus a separate cross-file integration pass that checks data flow and API contract consistency",
        "Require developers to submit smaller PRs with fewer than 5 files each"
      ],
      "answer": 2,
      "explanation": "Multi-pass review (per-file local + cross-file integration) directly addresses attention dilution. Each file gets focused analysis, and the cross-file pass catches integration issues without competing for attention with local concerns.",
      "distractorRationale": [
        "Three-run consensus would suppress genuine bugs caught intermittently (a bug found 1/3 times gets dropped) and triples cost without fixing the root cause",
        "A larger context window does not fix attention quality — 'lost in the middle' means the model's attention budget degrades regardless of window size. Bigger window ≠ better attention.",
        "correct",
        "Shifting burden to developers is not an engineering solution and doesn't address the fundamental attention dilution problem in the review tool"
      ],
      "ref": "Domain 4 §4.6, confusable-pairs 'bigger context window vs better curation', exam-strategy Q12"
    },
    {
      "id": "CI-006",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "independent-review-instance",
      "cluster": "independent-review-instance",
      "stem": "A team uses Claude Code in two CI steps: (1) generate implementation code, then (2) review the generated code for bugs. Both steps run in the same session using --continue. The review step rarely finds issues. What is the most likely cause and fix?",
      "options": [
        "The same session retains its own reasoning context from generation, making it biased toward confirming its earlier work — use an independent review instance with no prior session context",
        "The model is too deterministic at temperature 0 and needs higher temperature for creative bug-finding",
        "The review prompt needs more explicit criteria about what to look for",
        "The generated code is simply high quality and the review is working correctly"
      ],
      "answer": 0,
      "explanation": "A model reviewing its own work in the same session retains the reasoning that produced the code and tends to confirm rather than challenge. An independent instance (fresh context, no prior reasoning) catches subtle issues the generating session misses.",
      "distractorRationale": [
        "correct",
        "Temperature is an API parameter not directly relevant to Claude Code CI invocations, and the issue isn't lack of creativity but bias from retained context",
        "While explicit criteria help, the root cause here is the shared session context creating self-review bias — even perfect criteria won't overcome the model confirming its own reasoning",
        "Assuming correctness without evidence ignores the well-documented self-review limitation — independent review consistently finds more issues"
      ],
      "ref": "Domain 3 §3.6, Domain 4 §4.6 (self-review limitation), confusable-pairs 'independent review vs self-review'"
    },
    {
      "id": "CI-007",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "batch-api-appropriateness",
      "cluster": "",
      "stem": "An engineering manager proposes migrating two Claude-powered CI workflows to the Message Batches API for cost savings: (1) a pre-merge security scan that blocks PR merging until clear, and (2) a weekly code-health report generated every Sunday night. Which migration is appropriate?",
      "options": [
        "Migrate neither — CI workflows require real-time responses that batch cannot provide",
        "Migrate both — the 50% cost savings justifies the switch for all workflows",
        "Migrate only the pre-merge security scan since it processes more volume and benefits more from batching",
        "Migrate only the weekly code-health report; keep the pre-merge security scan on the synchronous API"
      ],
      "answer": 3,
      "explanation": "The Batch API has up to a 24-hour processing window with no latency SLA, making it unsuitable for blocking workflows like pre-merge checks where developers are waiting. The weekly overnight report is latency-tolerant and benefits from the 50% discount.",
      "distractorRationale": [
        "The weekly report has no real-time requirement and genuinely benefits from batch processing's 50% cost savings",
        "The pre-merge scan blocks developer workflow — 'often faster' isn't acceptable for a blocking check since the 24h ceiling is the only guarantee",
        "Volume doesn't determine batch appropriateness — workflow latency sensitivity does. A blocking pre-merge scan cannot tolerate potential 24h delays regardless of volume",
        "correct"
      ],
      "ref": "Domain 4 §4.5, exam-strategy Q11, confusable-pairs 'batch vs synchronous'"
    },
    {
      "id": "CI-008",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "parallel-review-subagents",
      "cluster": "",
      "stem": "A CI pipeline needs to run three independent review checks on every PR: style compliance, security scanning, and test coverage analysis. Each check takes ~30 seconds sequentially (90s total). The team wants to reduce wall-clock time. Using the Agent SDK, what is the correct approach?",
      "options": [
        "Use a single agent with all three review prompts concatenated into one system message for efficiency",
        "Run three sequential query() calls in the CI script, each with a different system prompt for the review type",
        "Create a fixed pipeline with prompt chaining: style → security → coverage, passing each result to the next",
        "Define three subagents and have the coordinator emit all three Agent tool_use blocks in a single response so they execute concurrently"
      ],
      "answer": 3,
      "explanation": "Multiple Agent tool_use blocks emitted in a single coordinator response execute concurrently — independent subtasks finish in the time of the slowest rather than the sum. This is the SDK's native parallelization pattern for independent work.",
      "distractorRationale": [
        "A single concatenated prompt creates attention dilution across three unrelated concerns and doesn't parallelize execution",
        "Sequential calls take the sum of all durations (90s) rather than the max (~30s) — doesn't achieve the stated goal of reducing wall-clock time",
        "A fixed sequential pipeline is for dependent steps where order matters — these checks are independent and should run concurrently, not sequentially",
        "correct"
      ],
      "ref": "Domain 1 §3 (parallel subagents), §8 (fixed pipeline vs parallelization)"
    },
    {
      "id": "CI-009",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "claude-md-ci-context",
      "cluster": "",
      "stem": "A team's CI-invoked Claude Code test generator produces low-value tests that duplicate existing coverage and don't use the project's test fixtures. The CI command is: `claude -p \"Generate tests for the changed files\" --allowedTools \"Read,Write,Bash\"`. What is the most effective improvement?",
      "options": [
        "Add project context via CLAUDE.md documenting testing standards, available fixtures, and existing test patterns, and provide existing test files so generation avoids duplicate scenarios",
        "Add --output-format json --json-schema with a test-structure schema to constrain output format",
        "Switch to a higher-tier model (Opus) for better test generation intelligence",
        "Increase max_tokens to allow longer, more comprehensive test output"
      ],
      "answer": 0,
      "explanation": "CLAUDE.md provides persistent project context to CI-invoked Claude Code. Documenting testing standards, available fixtures, and existing patterns directly addresses both issues: Claude learns what fixtures to use and what's already covered.",
      "distractorRationale": [
        "correct",
        "Output format constraints don't address the content quality problem — structuring bad tests as JSON doesn't make them valuable",
        "Over-engineering: a model upgrade doesn't fix lack of project context — even the best model can't know about project-specific fixtures it was never told about",
        "Longer output doesn't improve relevance — it just produces more low-value tests"
      ],
      "ref": "Domain 3 §3.6 (CLAUDE.md for CI context), exam-strategy principle #3 (reject over-engineering)"
    },
    {
      "id": "CI-010",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "few-shot-review-criteria",
      "cluster": "",
      "stem": "A team's automated PR review flags many 'potential null dereference' findings that developers consistently dismiss because the code uses Kotlin's null-safety system. The review prompt lists 'null dereference' as a flaggable category. What is the most effective fix to reduce these false positives while maintaining genuine bug detection?",
      "options": [
        "Add few-shot examples showing acceptable Kotlin null-safety patterns alongside genuine null-safety bugs (e.g., unsafe casts, platform types) to teach the model the distinction",
        "Remove 'null dereference' entirely from the flaggable categories since the language handles it",
        "Add \"be conservative and only flag null issues you are very confident about\" to the prompt",
        "Build a static analysis pre-filter that removes all null-related findings before posting"
      ],
      "answer": 0,
      "explanation": "Few-shot examples showing acceptable patterns alongside genuine bugs teach the model to generalize the distinction. This preserves detection of real null-safety issues (unsafe casts, platform types from Java interop) while eliminating false positives on idiomatic Kotlin.",
      "distractorRationale": [
        "correct",
        "Removing the category entirely loses detection of genuine Kotlin null-safety bugs like !! operators, unsafe casts, and Java platform-type misuse",
        "Meta-instructions about confidence drift and suppress recall — the model has no calibrated certainty measure, so 'very confident' means different things across runs",
        "A static analysis pre-filter is over-engineering — the problem is a vague prompt criterion, fixable with examples rather than additional infrastructure"
      ],
      "ref": "Domain 4 §4.1-§4.2 (explicit criteria + few-shot), exam-strategy 'confidence as proxy' archetype"
    },
    {
      "id": "CI-011",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "duplicate-comment-prevention",
      "cluster": "",
      "stem": "A CI pipeline runs Claude Code review on every push to a PR branch. After 3 pushes, the PR has accumulated duplicate review comments pointing out the same issues that were already flagged and remain unaddressed. What is the correct approach to prevent duplicate findings?",
      "options": [
        "Use --continue to resume the prior review session so Claude remembers what it already flagged",
        "Store all prior comments in a database and use a deduplication service to filter Claude's output",
        "Only run the review on the final commit before merge, not on intermediate pushes",
        "Include prior review findings in the prompt context and instruct Claude to report only new or still-unaddressed issues"
      ],
      "answer": 3,
      "explanation": "Including prior findings in context and instructing Claude to report only new/unaddressed issues is the documented pattern for re-running reviews after new commits. This preserves incremental review value while eliminating noise.",
      "distractorRationale": [
        "Resuming the prior session carries stale tool results from old file versions and biases the review toward its earlier analysis rather than fresh evaluation of current code",
        "A separate deduplication service is over-engineering — the problem is solvable with prompt context management, the simpler root-cause fix",
        "Only reviewing the final commit loses the value of incremental feedback during development and delays bug detection",
        "correct"
      ],
      "ref": "Domain 3 §3.6 (prior findings in context), Domain 5 §5.1 (stale tool results)"
    },
    {
      "id": "CI-012",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "hook-enforcement-ci",
      "cluster": "",
      "stem": "A team's CI review pipeline must never approve a PR that modifies authentication files without a security team reviewer. Currently this is enforced by a system prompt instruction: \"If auth files are changed, always recommend adding a security reviewer.\" The team reports the instruction is followed ~92% of the time. What should replace it?",
      "options": [
        "Switch to a higher-tier model that follows instructions more reliably",
        "Implement a PreToolUse hook or programmatic check that inspects the changed files and deterministically blocks approval or adds the security reviewer requirement when auth files are modified",
        "Add few-shot examples showing the correct behavior when auth files are present in the diff",
        "Strengthen the prompt with uppercase emphasis and repetition: \"ALWAYS — NEVER skip this — MANDATORY security reviewer for auth files\""
      ],
      "answer": 1,
      "explanation": "A programmatic gate (hook or code check) provides deterministic enforcement — 100% compliance vs the 92% probabilistic compliance from prompt instructions. For security requirements, non-zero failure rates are unacceptable.",
      "distractorRationale": [
        "Over-engineering: a model upgrade doesn't provide deterministic guarantees either — all prompt-based approaches have non-zero failure rates regardless of model capability",
        "correct",
        "Few-shot examples improve consistency but remain probabilistic — they can't guarantee 100% compliance, which is required for security controls",
        "Emphasis and repetition in prompts does not make compliance deterministic — it may marginally improve the rate but still leaves a non-zero failure probability for a security control"
      ],
      "ref": "Domain 1 §6-§7 (programmatic enforcement > prompt, PreToolUse hooks), exam-strategy principle #1"
    },
    {
      "id": "CI-013",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "test-generation-iterative",
      "cluster": "",
      "stem": "A team uses Claude Code in CI to generate tests for new code. The generated tests compile but frequently fail because they don't account for edge cases specific to the codebase (null database connections in test environments, timezone-dependent date handling). What is the most effective prompt improvement?",
      "options": [
        "Generate more tests by increasing the output length, hoping broader coverage catches edge cases",
        "Use a separate validation step that retries failed test generation up to 5 times",
        "Add \"make sure to handle all edge cases\" to the generation prompt",
        "Provide 2-3 concrete input/output examples showing the specific edge cases (null connections, timezone handling) with expected behavior, and instruct Claude to run the tests after implementing"
      ],
      "answer": 3,
      "explanation": "Concrete input/output examples are the most effective way to communicate expected transformations. Showing specific edge cases with expected behavior teaches Claude the project's testing patterns, and requiring test execution enables iterative self-correction.",
      "distractorRationale": [
        "More output without better guidance just produces more tests with the same blind spots — quantity doesn't fix a quality/context problem",
        "Blind retries without providing the specific failure information don't help — retry-with-feedback needs the error context to guide correction",
        "Vague instructions like 'handle all edge cases' give no specific information about which edge cases exist in this codebase — the model can't know about null DB connections without being told",
        "correct"
      ],
      "ref": "Domain 3 §3.5 (concrete I/O examples, test-driven iteration), Domain 4 §4.4 (retry needs error context)"
    },
    {
      "id": "CI-014",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "disable-noisy-category",
      "cluster": "",
      "stem": "A CI review pipeline reports findings across 5 categories: security, correctness, performance, style, and documentation. Metrics show the 'documentation' category has an 85% false-positive rate — developers have stopped reading ANY findings from the tool, including valid security and correctness issues. What is the immediate correct action?",
      "options": [
        "Temporarily disable the documentation category entirely to restore developer trust, then re-enable it after tightening its criteria",
        "Switch to a consensus approach: run the review 3 times and only post findings that appear in all 3 runs",
        "Add \"only flag documentation issues you are absolutely certain about\" to reduce the documentation false-positive rate",
        "Remove all categories except security since that's the highest-value one"
      ],
      "answer": 0,
      "explanation": "A high-false-positive category erodes trust in the entire tool — developers stop reading everything, including valid security findings. Temporarily disabling the noisy category restores trust; then tightened criteria and improved prompts can bring it back.",
      "distractorRationale": [
        "correct",
        "Three-run consensus is expensive (3x cost), slow, and would suppress genuine issues caught intermittently while not addressing the root cause (vague documentation criteria)",
        "Meta-instructions about certainty are poorly calibrated and drift — they don't reliably reduce false positives and may suppress genuine documentation issues",
        "Removing all other categories loses valuable correctness and performance findings — the problem is one noisy category, not the other four"
      ],
      "ref": "Domain 4 §4.1 (high-false-positive category → disable temporarily), exam-strategy principle #2"
    },
    {
      "id": "CI-015",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "hard",
      "concept": "context-trim-review",
      "cluster": "",
      "stem": "A CI review pipeline processes large PRs by feeding the full diff (often 50K+ tokens of raw unified diff) into a single Claude Code invocation. Reviews of files appearing late in the diff are consistently superficial or miss bugs that per-file reviews catch. What is the root cause and correct architectural fix?",
      "options": [
        "The diff format is inefficient — convert to a custom compact format that uses fewer tokens",
        "The model's context window is too small — upgrade to a model with a 1M-token window to fit the full diff comfortably",
        "Add \"pay equal attention to all files regardless of their position in the diff\" to the system prompt",
        "The 'lost in the middle' effect causes attention degradation on files buried deep in a long input — split into per-file analysis passes with key findings summarized at the top of any cross-file pass"
      ],
      "answer": 3,
      "explanation": "The 'lost in the middle' effect means model performance degrades for content in the middle of long inputs (U-shaped recall curve). Files late in a 50K diff get less attention. Per-file passes ensure focused analysis; cross-file passes with summaries at the top follow the positioning guidance.",
      "distractorRationale": [
        "A compact format reduces token count but doesn't address the fundamental attention-degradation problem on long sequential inputs — the same positional bias would apply",
        "A larger context window does not fix attention quality — the U-shaped recall curve (lost in the middle) persists regardless of window size. Bigger window ≠ better attention.",
        "Prompt instructions cannot override the model's architectural attention limitations — 'pay equal attention' is not mechanically enforceable and the model cannot comply even if instructed",
        "correct"
      ],
      "ref": "Domain 5 §5.1 (lost in the middle), Domain 4 §4.6 (multi-pass), confusable-pairs 'bigger context window vs better curation'"
    },
    {
      "id": "CUR-001",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "currency-native-structured-outputs",
      "cluster": "",
      "stem": "Your structured data extraction pipeline currently uses a tool_use block with a strict JSON schema to force Claude to return valid JSON. A teammate suggests switching to the newer output_config.format parameter (constrained decoding). Which statement BEST describes the current state of these two approaches?",
      "options": [
        "output_config.format is still in beta and requires a feature flag; tool_use with strict: true remains the only production-ready path for guaranteed structured output.",
        "output_config.format replaced tool_use entirely — Anthropic deprecated strict: true on tool schemas when native structured outputs shipped.",
        "output_config.format and tool_use strict: true are identical mechanisms under the hood; the only difference is which field you put the schema in.",
        "output_config.format is GA and guarantees schema-compliant response output via constrained decoding; tool_use with strict schemas still works but validates tool input, not the final response body — both are valid approaches for different use cases."
      ],
      "answer": 3,
      "explanation": "Native structured outputs (output_config.format) is now GA. It uses constrained decoding to guarantee schema-compliant response output, which is separate from strict: true on tool schemas (which validates tool input). The exam guide only mentions tool_use + JSON schemas, but the current reality is both approaches exist and serve different purposes. The guide's framing is outdated but not wrong — it's incomplete.",
      "distractorRationale": [
        "Presents the outdated exam-guide framing as still current — output_config.format is GA, not beta.",
        "Anthropic did not deprecate tool_use strict schemas; both coexist.",
        "They are architecturally different: output_config constrains the response body, strict tool schemas constrain tool-call arguments.",
        "correct"
      ],
      "ref": "README currency note (native structured outputs GA) + Domain 4 §intro currency note"
    },
    {
      "id": "CUR-002",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "currency-1m-context-default",
      "cluster": "",
      "stem": "You are designing a customer support agent that handles complex multi-turn cases. The team is debating which Claude model to use and how to handle context limits. Which statement about context window sizes is CURRENTLY accurate?",
      "options": [
        "Claude Opus 4.8/4.7/4.6, Sonnet 5, and Sonnet 4.6 have 1M-token context by default (no beta header needed); Sonnet 4.5 remains at 200K.",
        "All Claude models now support 1M tokens by default; there is no longer any 200K variant.",
        "1M tokens requires the context-1m-2025-08-07 beta header on all models; without it you get 200K.",
        "Sonnet 4.5 has 1M tokens; older Opus models are capped at 200K unless you opt into the beta."
      ],
      "answer": 0,
      "explanation": "Current reality: 1M-token context is the default (no beta header) on Opus 4.8/4.7/4.6, Sonnet 5, and Sonnet 4.6. Sonnet 4.5 remains at 200K. The exam guide's older framing implied beta headers were needed. This is a direct currency fact from the README and Domain 5.",
      "distractorRationale": [
        "correct",
        "Not all models have 1M — Sonnet 4.5 is 200K.",
        "Presents the outdated guide framing; the beta header is no longer needed for the listed models.",
        "Inverts the reality — Sonnet 4.5 is the model that does NOT have 1M."
      ],
      "ref": "README currency note (1M-token default) + Domain 5 §5.1"
    },
    {
      "id": "CUR-003",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "currency-server-side-compaction",
      "cluster": "",
      "stem": "Your multi-agent research system runs long coordinator sessions that approach context limits. You want to adopt Anthropic's recommended primary strategy for managing context in long-running agentic work. Which approach does Anthropic currently position as the PRIMARY context-management strategy?",
      "options": [
        "Client-side progressive summarization with case-facts extraction after each tool result.",
        "Context editing (beta header context-management-2025-06-27) that clears old tool results and thinking blocks.",
        "Server-side compaction (beta header compact-2026-01-12) — automatic server-side summarization of earlier conversation near the limit.",
        "The GA memory tool (memory_20250818) that persists facts to a /memories directory across conversations."
      ],
      "answer": 2,
      "explanation": "Anthropic positions server-side compaction as the PRIMARY context-management strategy for long-running/agentic work. It's a separate feature from context editing (different beta header) and from the memory tool (which persists across conversations but doesn't manage within-conversation context growth). Client-side summarization is valid but is the old approach — server-side compaction is now the recommended primary strategy.",
      "distractorRationale": [
        "Client-side summarization is a valid technique but is the older approach; Anthropic now recommends server-side compaction as primary.",
        "Context editing is a separate beta feature that clears specific content types — it complements compaction but is not the primary strategy Anthropic recommends.",
        "correct",
        "The memory tool persists across conversations and pairs with context editing, but is not the primary within-conversation management strategy."
      ],
      "ref": "README currency note (native context management shipped) + Domain 5 §5.1 native features"
    },
    {
      "id": "CUR-004",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Multi-Agent Research System",
      "difficulty": "medium",
      "concept": "currency-task-renamed-agent",
      "cluster": "",
      "stem": "Your multi-agent research system uses Claude Code to spawn subagents via tool_use. A new team member notices the coordinator emits tool calls with name \"Agent\" but the system:init tools list shows \"Task\". They ask which is correct. What is the accurate explanation?",
      "options": [
        "\"Agent\" is a different tool for a different purpose — \"Task\" spawns subagents while \"Agent\" configures the coordinator itself.",
        "The tool was renamed from \"Task\" to \"Agent\" in Claude Code v2.1.63; both names still appear in different SDK surfaces — treat them as the same tool and ensure allowedTools includes whichever name your version emits.",
        "The rename only applies to the Python SDK; the TypeScript SDK still uses \"Task\" exclusively.",
        "\"Task\" is deprecated and will stop working; migrate all allowedTools entries to \"Agent\" immediately."
      ],
      "answer": 1,
      "explanation": "The subagent-spawning tool was renamed from Task to Agent in Claude Code v2.1.63. Current SDK releases emit 'Agent' in tool_use blocks but still surface 'Task' in system:init and permission_denials. The exam guide uses 'the Task tool' — both names refer to the same tool. allowedTools must include whichever name appears in your version.",
      "distractorRationale": [
        "They are the same tool with a renamed surface, not two different tools.",
        "correct",
        "The rename applies across the SDK, not just one language binding.",
        "Task is not deprecated — it still appears in SDK surfaces and the exam guide uses it; both names work."
      ],
      "ref": "README currency note (Task→Agent rename) + Domain 1 §3 terminology note"
    },
    {
      "id": "CUR-005",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "currency-stop-reason-7-values",
      "cluster": "",
      "stem": "Your agentic developer tool hits an unexpected stop_reason value: model_context_window_exceeded. The team hasn't seen this before and debates what it means. Which statement is CORRECT about the current set of stop_reason values?",
      "options": [
        "model_context_window_exceeded is a client-side SDK exception, not a stop_reason value — the API never returns it in the response body.",
        "model_context_window_exceeded is identical to max_tokens — both mean the output was truncated because the response exceeded the max_tokens parameter.",
        "There are 7 stop_reason values; model_context_window_exceeded means the entire context window filled up (distinct from max_tokens which means the per-response output cap was hit) — the correct handler is to compact/trim history, not increase max_tokens.",
        "There are 6 stop_reason values total; model_context_window_exceeded is not a valid value — the API returns max_tokens for all truncation scenarios."
      ],
      "answer": 2,
      "explanation": "stop_reason now has 7 values (end_turn, tool_use, max_tokens, model_context_window_exceeded, stop_sequence, pause_turn, refusal). The guide originally listed 6 — model_context_window_exceeded was missing. It means the whole context window filled up, which is distinct from max_tokens (your per-response output cap). The correct response is to compact/trim history, not to increase max_tokens.",
      "distractorRationale": [
        "It is a real API-level stop_reason value returned in the response body, not a client-side exception.",
        "They are distinct: max_tokens = output cap too low; model_context_window_exceeded = whole window full. Different causes, different handlers.",
        "correct",
        "Presents the outdated guide framing (6 values); the 7th value is real and documented."
      ],
      "ref": "README currency note (7 stop_reason values) + Domain 1 §1 stop_reason table"
    },
    {
      "id": "CUR-006",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "currency-batch-api-server-side-loop",
      "cluster": "",
      "stem": "Your CI system runs an overnight batch of 10,000 code-review requests using the Message Batches API. Each request uses Claude's built-in web_search server tool. A colleague warns that batch requests cannot do multi-turn tool calling, citing the exam guide. Is this concern valid?",
      "options": [
        "No — the Batch API now supports full client-side tool round-trips; the exam guide's caveat was removed entirely when batches went GA.",
        "Yes — the Batch API supports tools but limits each request to exactly one tool call; multi-step chains are blocked.",
        "No — server-side tools (web search, code execution, MCP connectors) run the full agentic loop within each batched request; the limitation is that YOUR client code cannot execute tools mid-request and feed results back within a single batched call.",
        "Yes — the Batch API processes each request as a single Messages call with no tool execution of any kind; you must pre-fetch all web results before submitting."
      ],
      "answer": 2,
      "explanation": "The Batch API now runs the full server-side agentic loop — all server tools work and the batch worker runs the same loop as the synchronous API. The limitation is client-side round-trips only: you can't have your own code execute a tool mid-request within one batched call. The exam guide's blanket 'no multi-turn tool calling' is outdated — it now applies only to client-side tools.",
      "distractorRationale": [
        "Client-side round-trips are still not supported in batch; only the server-tool limitation was lifted.",
        "No single-call limit exists; the server-side loop runs multiple iterations per turn.",
        "correct",
        "Presents the outdated blanket claim — server tools DO execute within batched requests."
      ],
      "ref": "README currency note (Batch API full server-side loop) + Domain 4 §4.5"
    },
    {
      "id": "OOS-001",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "out-of-scope-fine-tuning",
      "cluster": "",
      "stem": "Your customer support agent achieves 72% first-contact resolution, below the 80% target. Analysis shows the agent frequently misclassifies refund-eligible vs. non-eligible cases, applying the wrong tool. What is the most appropriate first step to improve resolution rate?",
      "options": [
        "Fine-tune the model on 10,000 labeled customer-support transcripts so it learns the refund eligibility boundary",
        "Add a PreToolUse hook that validates refund eligibility criteria against order data before allowing process_refund to execute",
        "Deploy an embedding-based retrieval system that finds the most similar past case and copies its resolution",
        "Rewrite the tool descriptions for process_refund and escalate_to_human with explicit eligibility criteria and boundary examples"
      ],
      "answer": 3,
      "explanation": "The root cause is tool misrouting due to unclear descriptions — the lowest-effort, highest-leverage fix is improving tool descriptions with explicit criteria (Principle #2). Fine-tuning is explicitly out of scope for this exam and is over-engineered for a description clarity problem. The embedding/RAG option invokes out-of-scope vector-DB infrastructure. The hook option addresses enforcement but not the root cause of misclassification.",
      "distractorRationale": [
        "Fine-tuning is out of scope for this exam and is a disproportionate response when tool descriptions haven't been optimized yet",
        "A PreToolUse hook enforces a gate but doesn't fix the underlying misclassification — the agent would still attempt wrong tools and get denied, degrading UX",
        "Embedding models and vector-DB implementation are out of scope; this adds ML infrastructure before simpler prompt/arch fixes",
        "correct"
      ],
      "ref": "exam-strategy out-of-scope boundary (fine-tuning, embeddings) + Principle #2 (root cause, lowest effort)"
    },
    {
      "id": "OOS-002",
      "domain": 4,
      "domainName": "Prompt Engineering & Structured Output",
      "scenario": "Structured Data Extraction",
      "difficulty": "medium",
      "concept": "out-of-scope-streaming",
      "cluster": "",
      "stem": "You are building a structured data extraction pipeline that processes invoices and outputs validated JSON. The pipeline must handle thousands of documents per day at minimal cost. Some documents are time-sensitive (< 2 seconds), others can wait overnight. How should you architect the processing split?",
      "options": [
        "Use the streaming API with server-sent events for all documents to minimize perceived latency, parsing partial JSON tokens as they arrive",
        "Process all documents via a fine-tuned extraction model trained on your invoice schema for maximum accuracy and speed",
        "Route time-sensitive documents through the synchronous Messages API and batch overnight documents through the Message Batches API at 50% cost savings",
        "Implement prompt caching with a custom token-counting algorithm to predict exactly which documents fit in a single cached prefix"
      ],
      "answer": 2,
      "explanation": "Principle #7: match the API to the workflow's latency requirements. Synchronous for latency-sensitive, Batches API for tolerant workloads at 50% savings. Streaming implementation details, token-counting algorithms, and fine-tuning are all explicitly out of scope.",
      "distractorRationale": [
        "Streaming API / server-sent events implementation is explicitly out of scope; partial JSON parsing adds fragility and doesn't address the cost optimization requirement",
        "Fine-tuning / training custom models is explicitly out of scope and over-engineers the solution when the standard API already supports structured output",
        "correct",
        "Token-counting algorithms and prompt-caching internals are out of scope; the exam expects you to know caching exists but not implement counting logic"
      ],
      "ref": "exam-strategy out-of-scope boundary (streaming, token-counting, fine-tuning) + Principle #7 (match API to workflow)"
    },
    {
      "id": "OOS-003",
      "domain": 2,
      "domainName": "Tool Design & MCP Integration",
      "scenario": "Developer Productivity with Claude",
      "difficulty": "hard",
      "concept": "out-of-scope-computer-use",
      "cluster": "",
      "stem": "A developer productivity agent needs to help engineers validate that their UI changes render correctly after a code modification. The agent already has Read, Write, Bash, Grep, and Glob tools. What is the best approach to add visual verification capability?",
      "options": [
        "Add Claude's vision/image-analysis capability to interpret rendered screenshots and describe any visual anomalies in natural language",
        "Enable Claude's computer-use capability to launch a browser, navigate to the local dev server, and visually compare screenshots pixel-by-pixel",
        "Implement an embedding-based perceptual similarity model that computes vector distances between baseline and current screenshots",
        "Design an MCP tool called run_visual_regression that invokes the project's existing screenshot-comparison test suite and returns a structured diff report"
      ],
      "answer": 3,
      "explanation": "The correct architectural pattern is to design a well-scoped MCP tool that wraps an existing test suite and returns structured results. Computer use, vision/image analysis, and embedding models are all explicitly out of scope for this exam. The tool design follows Domain 2 principles: clear name, deterministic execution, structured output.",
      "distractorRationale": [
        "Vision / image analysis capabilities are explicitly out of scope for this exam",
        "Computer use (browser automation, desktop interaction) is explicitly out of scope for this exam",
        "Embedding models and vector-DB implementation details are explicitly out of scope",
        "correct"
      ],
      "ref": "exam-strategy out-of-scope boundary (computer-use, vision, embeddings) + domain-2 tool design principles"
    },
    {
      "id": "OOS-004",
      "domain": 3,
      "domainName": "Claude Code Configuration & Workflows",
      "scenario": "Claude Code for Continuous Integration",
      "difficulty": "medium",
      "concept": "out-of-scope-billing-auth",
      "cluster": "",
      "stem": "Your team is deploying Claude Code as an automated PR reviewer in CI. The nightly review job processes ~200 PRs and you need to ensure the system stays within budget while maximizing review coverage. What is the correct architectural approach?",
      "options": [
        "Route the nightly batch through the Message Batches API for 50% cost savings, and define explicit categorical review criteria to minimize wasted tokens on false positives",
        "Configure API key rotation with OAuth2 client-credentials flow, setting per-key rate limits that cap spend at the nightly budget divided by key count",
        "Set up billing alerts with programmatic spend caps at the account level, using the billing API's webhook to terminate the CI job mid-run when the threshold is hit",
        "Implement a token-counting pre-filter that estimates each PR's token cost and skips PRs that would exceed the remaining budget allocation"
      ],
      "answer": 0,
      "explanation": "The Batches API provides 50% cost savings for non-latency-sensitive workloads (Principle #7), and explicit review criteria reduce wasted tokens on false positives (Domain 4 §4.1). API auth/billing/account management, rate limits, token-counting algorithms, and pricing calculations are all explicitly out of scope.",
      "distractorRationale": [
        "correct",
        "API auth / billing / account management (OAuth, API-key rotation, auth-protocol details) is explicitly out of scope",
        "Rate limits, quotas, billing APIs, and pricing calculations are explicitly out of scope",
        "Token-counting algorithms are explicitly out of scope; this also treats the symptom (cost) rather than the root cause (inefficient processing)"
      ],
      "ref": "exam-strategy out-of-scope boundary (billing/auth, rate limits, token-counting) + Principle #7 + domain-4 §4.1"
    },
    {
      "id": "OOS-005",
      "domain": 5,
      "domainName": "Context Management & Reliability",
      "scenario": "Multi-Agent Research System",
      "difficulty": "hard",
      "concept": "out-of-scope-embeddings-pricing",
      "cluster": "",
      "stem": "Your multi-agent research system's coordinator accumulates context from search, analysis, and synthesis subagents over long sessions. After 15 subagent calls, the coordinator hits the context window limit and loses early findings. How should you solve this?",
      "options": [
        "Upgrade to a higher-tier model with a larger context window and pre-compute the cost difference to justify the pricing increase to stakeholders",
        "Build a vector database with embeddings of all subagent outputs so the coordinator can retrieve relevant past findings via semantic similarity search",
        "Use structured-fact extraction to compress subagent outputs into key findings before appending to the coordinator's context, and leverage server-side compaction when the window fills",
        "Calculate the exact token count of each subagent response using the tokenizer and implement a sliding-window eviction policy based on per-message token budgets"
      ],
      "answer": 2,
      "explanation": "Domain 5 teaches context-window optimization via structured-fact extraction (trim verbose tool outputs to essential facts) and server-side compaction as the primary strategy when the window fills. Embeddings/vector-DB, token-counting algorithms, and pricing calculations are all out of scope. Larger context window is the 'lost in the middle' trap (Principle #3, Archetype: larger context window fixes attention).",
      "distractorRationale": [
        "Pricing calculations are out of scope, and 'larger context window' is a known distractor archetype — bigger window ≠ better attention quality",
        "Embedding models and vector-DB implementation details are explicitly out of scope for this exam",
        "correct",
        "Token-counting algorithms / tokenization specifics are explicitly out of scope"
      ],
      "ref": "exam-strategy out-of-scope boundary (embeddings, token-counting, pricing) + domain-5 context optimization + Principle #3 (reject over-engineering)"
    },
    {
      "id": "OOS-006",
      "domain": 1,
      "domainName": "Agentic Architecture & Orchestration",
      "scenario": "Customer Support Resolution Agent",
      "difficulty": "medium",
      "concept": "out-of-scope-vision-cloud-provider",
      "cluster": "",
      "stem": "Your customer support agent receives requests where customers attach photos of damaged products to support their refund claims. The agent has tools for get_customer, lookup_order, process_refund, and escalate_to_human. How should the system handle image-based claims?",
      "options": [
        "Use an embedding model to encode the damage photo and compare cosine similarity against a database of known damage patterns for automated classification",
        "Integrate Claude's vision capability to analyze the damage photos inline during the conversation and auto-approve refunds when damage is visually confirmed",
        "Design an escalate_to_human tool invocation with structured context (order ID, claim type: 'photo-damage', photo attachment references) so a human reviewer handles image-based claims",
        "Deploy an AWS Rekognition instance with a custom damage-detection model and connect it as an MCP tool the agent calls"
      ],
      "answer": 2,
      "explanation": "When the agent encounters a case type it cannot handle (image analysis is out of scope for this exam's agent capabilities), the correct pattern is structured escalation to a human with full context preserved. Vision/image analysis, specific cloud-provider configs (AWS Rekognition), and embedding models are all explicitly out of scope.",
      "distractorRationale": [
        "Embedding models are explicitly out of scope for this exam",
        "Vision / image analysis capabilities are explicitly out of scope for this exam",
        "correct",
        "Specific cloud-provider configurations (AWS/GCP/Azure) are explicitly out of scope"
      ],
      "ref": "exam-strategy out-of-scope boundary (vision, cloud-provider, embeddings) + domain-1 escalation patterns"
    }
  ]
}