# Claude Certified Architect – Foundations — Study Guide

A research-backed study guide for the **Claude Certified Architect – Foundations** certification, compiled from the official exam guide (v0.2, June 2026) cross-referenced against current Anthropic documentation (`platform.claude.com`, `code.claude.com`) as of July 2026.

> **⚠️ Provenance & disclaimer.** This is an **unofficial, community study aid** — not affiliated with or endorsed by Anthropic. The domain notes and the 263-question bank (`question-bank/master.md`) are **GenAI-generated** and checked for structure, answer balance, and topic/scenario coverage, but **not reviewed by a subject-matter expert**. Use them for **calibration and practice**, and verify anything that matters against Anthropic's official CCA-F material and live docs. The bank's schema/sync invariants are enforced by `scripts/validate-bank.py` (run it before any CR that touches the bank or the study files).

## Exam at a glance

| | |
|---|---|
| Questions | 60, multiple choice (1 correct + 3 distractors) |
| Time | 120 minutes |
| Structure | 4 scenarios drawn at random from a bank of 6 |
| Scoring | Scaled 100–1,000; **pass = 720** |
| Fee | $125 USD |
| Delivery | Online proctored or test center |
| Validity | 12 months |
| Result | Pass/fail |

## Content domains & weightings

| Domain | Weight | File |
|---|---|---|
| 1. Agentic Architecture & Orchestration | **27%** | [domain-1-agentic-architecture.md](domain-1-agentic-architecture.md) |
| 2. Tool Design & MCP Integration | 18% | [domain-2-tool-design-mcp.md](domain-2-tool-design-mcp.md) |
| 3. Claude Code Configuration & Workflows | 20% | [domain-3-claude-code-config.md](domain-3-claude-code-config.md) |
| 4. Prompt Engineering & Structured Output | 20% | [domain-4-prompt-engineering.md](domain-4-prompt-engineering.md) |
| 5. Context Management & Reliability | 15% | [domain-5-context-reliability.md](domain-5-context-reliability.md) |

Also see:
- **[exam-strategy.md](exam-strategy.md)** — the recurring "how to pick the right answer" heuristics across all 12 sample questions, plus the **in-scope/out-of-scope boundary** for eliminating distractors.
- **[cheatsheet.md](cheatsheet.md)** — one-page rapid-recall card: every exam-critical fact condensed, domain by domain. Read this the night before.
- **[confusable-pairs.md](confusable-pairs.md)** — the near-identical concept pairs the exam weaponizes as distractors, each with a one-line "pick X vs Y" rule.

## The 6 exam scenarios

1. **Customer Support Resolution Agent** — Agent SDK, MCP tools (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`), 80%+ first-contact resolution.
2. **Code Generation with Claude Code** — slash commands, CLAUDE.md, plan mode vs direct execution.
3. **Multi-Agent Research System** — coordinator delegating to search / analysis / synthesis / report subagents.
4. **Developer Productivity with Claude** — built-in tools (Read/Write/Bash/Grep/Glob) + MCP.
5. **Claude Code for Continuous Integration** — automated review, test gen, PR feedback, minimizing false positives.
6. **Structured Data Extraction** — JSON schema validation, edge cases, downstream integration.

## ⚠️ Where the exam guide is now out of date

The research surfaced several places where current Anthropic docs have moved past the exam guide. Learn the current reality but recognize the exam may still test the guide's framing:

- **Native structured outputs (`output_config.format`) is now GA** — the guide frames structured output around `tool_use` + JSON schemas only. Both work; native is newer. (Domain 4)
- **1M-token context is now the default** (no beta header) on Opus 4.8/4.7/4.6, Sonnet 5, Sonnet 4.6; Sonnet 4.5 = 200K. (Domain 5)
- **Native context management shipped**: server-side compaction (now the *primary* strategy), context editing, and a GA memory tool. (Domain 5)
- **The `Task` tool was renamed `Agent`** (Claude Code v2.1.63) — both names still appear; `allowedTools` may need either. (Domain 1)
- **Custom slash commands merged into skills** — `.claude/commands/*.md` still works; skills are recommended. (Domain 3)
- **`stop_reason` has 7 values, not 6** — `model_context_window_exceeded` is distinct from `max_tokens`. (Domain 1)
- **Batch API runs the full server-side agentic loop** — the guide's "no multi-turn tool calling" caveat now applies only to *client-side* tool round-trips. (Domain 4)
- **Compaction and context editing are separate beta features** — `compact-2026-01-12` vs `context-management-2025-06-27`. (Domain 5)
- Docs moved: `docs.anthropic.com` / `docs.claude.com` now redirect to `platform.claude.com` (API) and `code.claude.com` (Claude Code).

*(This guide has been fact-checked against live Anthropic docs and updated once — see the fixes above.)*

## Interactive study skills (Claude Code **and** Kiro)

This repo ships four study tools — **tutor** (teaches), **practice** (short drill), **mock-exam** (full 60-question simulation), and **simulate** (scenario design exercise) — in both editors' native formats. Launch your editor from **inside this directory** (`~/study/claude`). Same behaviour either way:

| Tool | Claude Code | Kiro | What happens |
|---|---|---|---|
| **tutor** | "I want to learn Domain 1" · `/tutor 1` · `/tutor hooks` | `#tutor` (or the `/` menu), then say the domain/topic | Teaches one section at a time from these files, asks 1–2 check questions, waits for your answer, grades it, won't advance until you've got it. Ends a domain with a scored quiz. **"test me"** → 10-question diagnostic + weakness report. |
| **practice** | "I want to practice" · `/practice` · `/practice 4` | `#practice` (or the `/` menu) | One scenario multiple-choice question at a time (A/B/C/D), waits, grades with why-each-distractor-is-wrong, then the next. Say **"I'm done"** for a per-domain scorecard. |
| **mock-exam** | "full mock exam" · `/mock-exam` | `#mock-exam` (or the `/` menu) | Full **60-question** simulation run like the real proctored test — questions in batches, **no feedback until the end**, then a scored scorecard (per-domain + est. scaled score + PASS/FAIL vs. 720), a complete answer key for every question, and a study plan. Say **"I'm done"** to submit early. |
| **simulate** | "scenario deep-dive" · `/simulate 1` | `#simulate` (or the `/` menu) | Walks one of the **6 official scenarios** end-to-end as a Socratic **design exercise** — *you* make each architectural decision, it probes your reasoning, names the principle/confusable-pair/trap, and cites the file. Builds intuition, not just recall. Ends with a design debrief. |

Where the files live:
- **Claude Code:** `.claude/skills/tutor/SKILL.md`, `.claude/skills/practice/SKILL.md`, `.claude/skills/mock-exam/SKILL.md`, `.claude/skills/simulate/SKILL.md` (project-scoped skills).
- **Kiro:** `.kiro/steering/tutor.md`, `.kiro/steering/practice.md`, `.kiro/steering/mock-exam.md`, `.kiro/steering/simulate.md` (`inclusion: manual` steering files).
- **Any other agentic IDE:** `AGENTS.md` at the repo root is a tool-neutral entry point describing the whole system.

Notes:
- Both tools **read the domain files directly**, so they teach/test from this fact-checked content (not model memory) and stay in sync if you edit the files.
- The **tutor** remembers where you left off across sessions via `.tutor-progress/progress.md` — **gitignored**, so your personal progress is never committed or shared. Both editors' tutors use the same file; **practice** and **mock-exam** append scores to it if it exists.
- Pacing ("one item, then wait") is prompt-instructed, not enforced — if a tool ever races ahead, just say "one at a time, wait for me."
- **Kiro caveat:** invoking `#tutor` doesn't pass an argument like `/tutor 1` does, so just state the domain in chat ("I want Domain 1") after invoking. Kiro steering also has no per-tool `allowed-tools` restriction, so the Kiro versions aren't sandboxed the way the Claude Code skills are.

## Offline practice webapp

`webapp/index.html` is a **self-contained, zero-setup** practice app — open it in any browser (no server, no install, works offline). It embeds the full question bank and offers:
- **Practice** — filtered by domain / scenario / difficulty, one question at a time with instant explanations and per-distractor rationale.
- **Mock Exam** — 60 questions, domain-weighted across all 6 scenarios, 120-min timer, scored against the 720 bar with a full answer key.
- **Quick Reference** — the cheat-sheet and confusable-pairs, browsable.

Progress is saved in your browser (`localStorage`). It's generated from the bank by `python3 scripts/build-webapp.py`; `scripts/validate-bank.py` verifies the embedded copy stays in sync with `question-bank/master.md`. (tutor/simulate aren't in the webapp — they need an LLM at runtime; use the Claude Code / Kiro / AIM / Codex surfaces for those.)

## How to use this guide

### Recommended study path (the tools in order)

Work the domains in **weight order — 1 → 3 → 4 → 2 → 5** — and for each domain run this loop, escalating from learning to intuition to timed recall:

1. **Learn** → `/tutor <n>` — teaches the domain section by section, checks understanding before advancing, ends with a scored quiz. *(Don't move on until the quiz clears.)*
2. **Drill** → `/practice <n>` — a short MCQ set on just that domain with instant why-each-distractor-is-wrong feedback. Re-run until you're consistently right.
3. **Build intuition** → `/simulate <scenario>` — take a scenario whose primary domain you just studied and *design* the solution; it probes your reasoning and names the trap when you hit one. This is where recall becomes judgment.
4. **Reinforce passively** — keep **[cheatsheet.md](cheatsheet.md)** (rapid fact recall) and **[confusable-pairs.md](confusable-pairs.md)** (the "pick X vs Y" traps) open between sessions.

Then, **once all five domains are through steps 1–3:**

5. **Simulate the exam** → `/mock-exam` — the full 60-question timed run, **no feedback until the end**, scored against the 720 bar with a per-domain breakdown. Treat a fail as a map: it tells you which domains to send back through steps 1–3.
6. **Night before** — read **[cheatsheet.md](cheatsheet.md)** end-to-end and skim **[exam-strategy.md](exam-strategy.md)** (the decision philosophy + the out-of-scope trap list). Sit a final `/mock-exam` only if you're comfortably clearing ~80%+.

> **Diagnostic shortcut:** not sure where to start? Say **"test me"** to the tutor for a 10-question cross-domain diagnostic + weakness report, then begin the loop on your weakest domain. The tutor remembers where you are across sessions, so it can always tell you the next step.

### Reading it as static notes instead
- Read the domain files in weight order; internalize **[exam-strategy.md](exam-strategy.md)** — the exam rewards a consistent decision philosophy more than trivia.
- Drill the **correct-pattern / anti-pattern** pairs in each domain file and the **[confusable-pairs.md](confusable-pairs.md)** table — that's the format most questions take.
- Do the hands-on exercises from the exam guide (build a multi-tool agent, configure Claude Code, build an extraction pipeline, build+debug a multi-agent research pipeline).

---

*Compiled via five parallel research agents, one per domain. Each domain file carries its own sourced references list.*
