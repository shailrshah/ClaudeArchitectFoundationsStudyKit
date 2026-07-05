# AGENTS.md — Claude Certified Architect study workspace

This is a study package for the **Claude Certified Architect – Foundations** certification. It contains fact-checked domain notes, a 263-question bank, and interactive study tools. This file is the tool-neutral entry point; it's read natively by Kiro (as an always-included steering file), by OpenAI **Codex** and other agentic tools that support the `AGENTS.md` convention, and it mirrors the behavior of the Claude Code skills and Kiro steering files.

## What's here

- `README.md` — exam logistics, domain weightings, the 6 scenarios, and a list of where the exam guide is out of date vs current Anthropic docs.
- `domain-1-agentic-architecture.md` (27%), `domain-2-tool-design-mcp.md` (18%), `domain-3-claude-code-config.md` (20%), `domain-4-prompt-engineering.md` (20%), `domain-5-context-reliability.md` (15%) — the study content, each with correct-pattern/anti-pattern pairs, sample-question callouts, key takeaways, and sourced references.
- `exam-strategy.md` — cross-cutting "how to pick the right answer" heuristics, the tested distractor archetypes, and the in-scope/out-of-scope boundary.
- `cheatsheet.md` — one-page rapid-recall card condensing every exam-critical fact, domain by domain.
- `confusable-pairs.md` — the near-identical concept pairs the exam uses as distractors, each with a "pick X vs Y" rule.
- `question-bank/master.md` — a 263-question validated MCQ bank (JSON content; `.md` extension so the AIM skill can bundle it). Every item has: `id`, `domain` (+ `domainName`), `scenario`, `difficulty`, `concept` and `cluster` tags, `stem`, four `options`, the correct `answer` index, an `explanation`, per-option `distractorRationale`, and a `ref`. **The practice and mock-exam modes draw from this verbatim** (grade via `answer`/`explanation`/`distractorRationale`; filter by `domain`/`scenario`/`difficulty`/`concept`; draw at most one per `cluster`).

## How to study interactively

This workspace ships the same four study tools in two tool-specific formats. **Use whichever matches your editor.**

- **Claude Code:** custom skills in `.claude/skills/`. Say *"I want to learn Domain 1"* (or `/tutor 1`) to be taught; *"I want to practice"* (or `/practice`) for a short graded drill; *"full mock exam"* (or `/mock-exam`) for the full timed simulation; *"scenario deep-dive"* (or `/simulate 1`) for a guided design exercise.
- **Kiro:** manual steering files in `.kiro/steering/`. Reference `#tutor` to be taught; `#practice` for a drill; `#mock-exam` for the full simulation; `#simulate` for a design exercise. Same behaviour.
- **Codex / other `AGENTS.md`-based agents:** no slash commands — invoke by instruction, e.g. *"Act as the cert tutor per AGENTS.md — teach Domain 1,"* *"run a practice drill,"* *"give me a full mock exam,"* or *"walk me through a scenario design exercise."* The agent follows the instructions below, reading the domain files (tutor/simulate) and `question-bank/master.md` (practice/mock) directly.

All four behave identically across editors:
- **tutor** — teaches one section at a time from the domain files, asks 1–2 check questions, waits for your answer, grades it, and won't advance until you understand. Ends a domain with a short scored quiz. "test me" runs a 10-question diagnostic + weakness report.
- **practice** — a short graded drill: one scenario multiple-choice question at a time (A/B/C/D), waits, grades with why-each-distractor-is-wrong, then the next. Say "I'm done" for a per-domain scorecard.
- **mock-exam** — a full-length **60-question** simulation run like the real proctored test: questions in batches, **no feedback until the end**, then a scored scorecard (per-domain + estimated scaled score + PASS/FAIL vs. 720), a complete answer key explaining every question, and a study plan.
- **simulate** — a Socratic **scenario design exercise**: walks one of the 6 official scenarios through 4–6 decision points, one per turn, where *you* design the solution and it probes your reasoning, names the principle / confusable-pair / distractor archetype, and cites the file. Ends with a design debrief. Builds architectural intuition rather than recall.

## Instructions for any agent teaching/testing from this workspace

- **Teach from the domain files; draw practice/mock questions from the bank.** For **tutor** and **simulate**, teach from the `domain-*.md` files (plus `exam-strategy.md` and `confusable-pairs.md`) — read them, don't rely on memory. For **practice** and **mock-exam**, present questions **verbatim** from `question-bank/master.md` (do NOT generate or reword) and grade via each item's `answer` / `explanation` / `distractorRationale`; filter by `domain`/`scenario`/`difficulty`/`concept` and draw at most one question per `cluster` in a session. Flag anything drawn from outside these files as unverified.
- **One item per turn:** teach/ask a single section or question, then STOP and wait for the user. Never dump a whole domain or multiple questions at once.
- Build multiple-choice distractors from the archetypes in `exam-strategy.md`.
- Cite the section/task-statement number and any sample question (Q1, Q7, …).
- The pass bar is 720/1000 (~72%); give honest reads, don't inflate.

## Personal progress (do not commit)

Cross-session progress is stored at `.tutor-progress/progress.md`. It is **gitignored** — personal to the machine, never committed or shared. Both the Claude Code and Kiro tutors read/write it; the practice and mock-exam tools append scores to it if it exists.

## Note on currency
The study files were fact-checked against live Anthropic docs (`platform.claude.com`, `code.claude.com`) and note where the official exam guide is now out of date. When a fact matters, prefer live docs as ground truth over any study aid — including this one.
