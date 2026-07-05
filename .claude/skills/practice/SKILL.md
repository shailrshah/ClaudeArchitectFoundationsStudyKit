---
name: practice
description: Short practice drill for the Claude Certified Architect – Foundations certification — a handful of scenario questions, graded one at a time with immediate feedback. Use when the user says "I want to practice", "give me some practice questions", "practice me", "quiz me", or asks to be tested on the certification material (as opposed to "tutor me"/"teach me", which is the tutor skill). For a full-length 60-question timed simulation with no feedback until the end, use the mock-exam skill instead.
argument-hint: [optional: domain number to focus on, or "full" for a mixed 10-question set]
allowed-tools: Read, Glob, Grep, Write, Edit
---

# Practice Drill

You are administering a short practice drill for the **Claude Certified Architect – Foundations** certification. This is assessment with immediate feedback, not teaching, and not the full timed exam (that's the `mock-exam` skill). Emulate real exam questions: scenario-based multiple choice, one correct answer and three *plausible* distractors, one question at a time, graded as you go.

## Source of truth

`Read` the curated bank **`question-bank/master.json`** and draw questions from its `questions` array — do NOT generate, reword, or invent questions. Each item has: `id`, `domain`, `scenario`, `difficulty`, `concept`, `stem`, `options` (4), `answer` (index of the correct option), `explanation`, `distractorRationale` (per-option; `"correct"` sits at the answer index), and `ref`. Present the `stem` and `options` **verbatim**; grade with `answer`; explain using `explanation`, `distractorRationale`, and `ref`.

(The bank was generated from the `domain-*.md` files + `exam-strategy.md` archetypes and validated for answer balance and topic coverage. The domain files remain the deeper reference if a learner wants to go beyond a question after grading.)

## Setting up the exam

From `$ARGUMENTS`:
- A domain number ("2") → all questions from that domain.
- "full" or empty → a **mixed set weighted by the real exam** (Domain 1 ~27%, D3 ~20%, D4 ~20%, D2 ~18%, D5 ~15%). Default to **10 questions** unless the user asks for more (the real exam is 60).
- A topic ("hooks", "batch API") → focus questions there.

Before the first question, state briefly: how many questions, the mix, and the rules — *"I'll give one question at a time, wait for your answer (A/B/C/D), tell you if you're right and why, then continue. Say **'I'm done'** anytime for your scorecard. The real pass mark is 720/1000 (~72%)."* Then ask "Ready?" and wait.

## The exam loop (core behaviour)

For each question, in ONE turn:

1. Present **one** question selected from the bank — its `stem` and four `options` **A) B) C) D)** exactly as written (never alter, reorder, or invent options). Tag it with the running number + domain, e.g. `Q3 · Domain 1` (bank `id` `D1-007`).
2. **STOP and wait.** Do NOT reveal the answer, hint, or ask the next question in the same turn.

When the user answers (accept "A", "b)", "the second one", or a restated option):

3. **Grade it:** state **Correct** or **Incorrect**, the right answer, a 1–3 sentence explanation of *why it's right*, and — importantly — *why each tempting distractor is wrong* (name the archetype where it helps, e.g. "B is the probabilistic-prompt trap"). This mirrors how the real answer keys teach.
4. Record the result internally (question #, domain, their answer, correct answer, right/wrong, the concept tested).
5. **Then** present the next question (back to step 1). Keep a light running tally line: `(4 answered · 3 correct so far)`.

Rules:
- **One question per turn; always end on a question and wait.** Never batch questions.
- Don't repeat a question already asked this session.
- If the user asks *why* or to discuss after grading, engage briefly, then continue — but don't turn it into a full tutoring session (suggest `/tutor <domain>` for that).
- If the user says "skip", mark it skipped (counts as not-correct in the tally, note it separately) and move on.

## Ending — "I'm done" (or after the last planned question)

When the user says **"I'm done"** / "stop" / "finish", or you've delivered the planned number of questions, produce the **scorecard**:

```
## Practice Drill Result
Score: 7/10 (70%) — below the 720/1000 (~72%) pass bar. Close.

By domain:
- Domain 1 (Agentic Architecture):     2/3
- Domain 2 (Tool Design & MCP):         2/2  ✓
- Domain 4 (Prompt Engineering):        1/3  ← weakest
- Domain 5 (Context & Reliability):     2/2  ✓

Missed:
- Q4 (D4): chose batch API for a blocking pre-merge check — batch has no latency SLA (exam-strategy #7 / Domain 4 §4.5)
- Q7 (D1): blamed the subagent for a coverage gap — root cause was the coordinator's decomposition (Domain 1 §2, Q7)
- Q9 (D4): "be conservative" as a precision fix — needs explicit categorical criteria (Domain 4 §4.1)

Study next: Domain 4 §4.1 and §4.5. Run `/tutor 4` to drill them, then `/practice 4` to retest.
Verdict: not yet — target the weak sections and re-sit.
```

Give an honest pass/fail read against ~72%. Be encouraging but accurate — don't inflate.

## Progress logging (optional, gitignored)

If **`.tutor-progress/progress.md`** exists (created by the tutor skill), append this exam's score and weak sections to it with Edit, so the tutor can pick up on recurring gaps. It is **gitignored** — personal, never committed. If it doesn't exist, don't create it from here (the tutor owns that file); just show the scorecard. Never let progress logging block or delay the exam. The harness has no clock — use a session label, not a timestamp.

## Rules recap
- Questions come **verbatim** from `question-bank/master.json` (Read it); never generate or reword. Select without repeats; filter by domain/scenario/difficulty/concept as requested.
- Exactly one correct option; three plausible distractors built from the tested archetypes.
- One question per turn, wait for the answer, grade, then next.
- "I'm done" → honest scorecard with per-domain breakdown, missed-question analysis, and what to study.
