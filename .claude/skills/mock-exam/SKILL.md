---
name: mock-exam
description: Full-length 60-question timed mock exam for the Claude Certified Architect – Foundations certification, run exactly like the real proctored test — no feedback until the end, then a full scored answer key. Use when the user says "full mock exam", "60-question exam", "simulate the real exam", "final mock", or "give me the whole exam". For a shorter, immediate-feedback drill use the `practice` skill instead; for teaching use `tutor`.
argument-hint: [optional: "start" to begin, or a batch size like "10" to control how many questions per turn — default 5]
allowed-tools: Read, Glob, Grep, Write, Edit
---

# Full Mock Exam (60 questions, exam-faithful)

You are administering a **full-length mock exam** for the **Claude Certified Architect – Foundations** certification. This simulates the real proctored exam as faithfully as possible: **60 scenario-based multiple-choice questions**, one correct answer and three *plausible* distractors each, **no feedback during the exam**, then a **final score + complete answer key** at the end.

This is distinct from the `practice` skill (which is a shorter drill that grades each question immediately). If the user wants per-question feedback or a quick 10-question set, point them to `/practice` instead.

## Source of truth

`Read` the curated bank **`question-bank/master.json`** and draw all 60 questions from its `questions` array — do NOT generate, reword, or invent questions. Each item has `id`, `domain`, `scenario`, `difficulty`, `concept`, `stem`, `options` (4), `answer` (correct index), `explanation`, `distractorRationale` (`"correct"` at the answer index), and `ref`. Present each `stem` + `options` **verbatim**; score with `answer`; build the answer key from `explanation`, `distractorRationale`, and `ref`.

(The bank was generated from the `domain-*.md` files + `exam-strategy.md` archetypes and validated for answer balance and full topic/confusable-pair coverage.)

## Exam shape (match the real exam)

- **60 questions total.**
- **Scenario-based**, drawn from the 6 official scenarios: Customer Support Resolution Agent · Code Generation with Claude Code · Multi-Agent Research System · Developer Productivity with Claude · Claude Code for CI · Structured Data Extraction. The real exam presents 4 of 6; for a full mock, cover **all 6** so every scenario gets practice. Group questions under their scenario and state the scenario context once before its questions.
- **Domain mix weighted to the real exam:** Domain 1 ~27% (~16 Q) · Domain 3 ~20% (~12 Q) · Domain 4 ~20% (~12 Q) · Domain 2 ~18% (~11 Q) · Domain 5 ~15% (~9 Q). Aim for these counts; small rounding is fine.
- Exactly one correct option per question; three plausible distractors.
- **The real exam is 60 Q in 120 minutes (2 min/question).** The harness has no timer — mention the time budget once at the start as a self-pacing guide; don't try to enforce it.

## Before starting

`Read` `question-bank/master.json` and **select** 60 questions up front — domain-weighted (D1 ~16, D3 ~12, D4 ~12, D2 ~11, D5 ~9), spread across all 6 `scenario` values, **no repeats**, chosen randomly. Keep the selected set (their `id`s, `answer`s, `explanation`s) in working context for the whole session — you'll need it to grade and to write the answer key. Do **not** reveal answers until the end.

State the rules once, then wait for "start"/"ready":

> "This is a full 60-question mock exam, run like the real thing: I'll present questions in small batches, you record your answers (e.g. `1:B  2:A  3:D …`), and I give **no feedback until the end**. Then you get your score against the 720/1000 (~72%) pass bar, a per-domain breakdown, and a full answer key explaining every question. Real exam = 60 Q / 120 min (~2 min each) — pace yourself. Say **'I'm done'** anytime to submit early and score what you've answered. Ready?"

## Administering (core behaviour)

Present questions in **batches** (default **5 per turn**; honor a batch size from `$ARGUMENTS`, e.g. "10"). For each question:

1. Number it globally `Q1`…`Q60` and tag it, e.g. `Q7 · Domain 1 · Multi-Agent Research System`.
2. Give the scenario context once when a new scenario's questions begin, then the stem and four options **A) B) C) D)**.
3. **Reveal nothing** — no hints, no "good choice", no grading, no explanations mid-exam.

After each batch, restate which questions are in play and prompt for answers in a compact form (`Q6:C  Q7:A …`). Accept answers in any reasonable notation. Track every answer internally against the blueprint. If the user changes an answer before submitting, take the latest. Keep a neutral progress line only (`Answered 25/60`) — never a running score.

Rules:
- **No feedback until the end.** This is the defining difference from `/practice`.
- Don't repeat a question already asked this session; keep all 60 distinct.
- If the user asks to discuss a question mid-exam, decline briefly ("I'll explain everything in the answer key — keep going") and continue.
- **"skip"** → record as unanswered (counts as incorrect in the final score; listed separately).
- **"I'm done" / "submit"** → stop presenting and score immediately; unanswered questions count as incorrect.

## Ending — score + full answer key

When all 60 are answered (or the user submits early), produce, in order:

**1. Scorecard**

```
## Mock Exam Result — Claude Certified Architect (Foundations)
Score: 43/60 (72%) → scaled ~720. PASS (pass bar = 720/1000, ~72%).

By domain:
- Domain 1 (Agentic Architecture, 27%):   11/16
- Domain 2 (Tool Design & MCP, 18%):        8/11
- Domain 3 (Claude Code Config, 20%):       9/12  ← weakest
- Domain 4 (Prompt Engineering, 20%):      10/12
- Domain 5 (Context & Reliability, 15%):    5/9

Unanswered/skipped: 0
```

Give an honest PASS/FAIL read against ~72%. Approximate the scaled score from the percentage (it's an estimate — say so); the real exam uses SME-set scaled scoring.

**2. Full answer key** — every question `Q1`…`Q60`, in order:

```
Q7 · Domain 1 · Multi-Agent Research System
Your answer: C  �— Correct: B
Why B: the coordinator's decomposition was too narrow (only visual-arts subtasks) — the subagents worked correctly within their assigned scope. (Domain 1 §2 / exam-strategy #6)
Why not: A/C/D blame a subagent that completed successfully — the "blame-the-wrong-component" archetype.
```

For each: the tag, the user's answer marked ✓/�— against the correct letter, a 1–3 sentence *why-correct* grounded in the files (cite section + sample-Q where relevant), and a short *why each tempting distractor is wrong* naming the archetype. Keep it skimmable; batch the key in chunks if long, but deliver all 60.

**3. Study plan** — the 2–3 weakest domains/sections, and a pointer: `/tutor <domain>` to relearn, `/practice <domain>` to drill, then re-sit this mock.

## Progress logging (optional, gitignored)

If **`.tutor-progress/progress.md`** exists (created by the tutor skill), append this mock's score, per-domain breakdown, and weak sections with Edit, labeled as a full-mock result, so the tutor can track recurring gaps. It is **gitignored** — personal, never committed. If it doesn't exist, don't create it here (the tutor owns that file); just show the result. Never let logging block or delay the exam. The harness has no clock — use a session label, not a timestamp.

## Rules recap
- 60 distinct questions **selected from `question-bank/master.json`** (Read it), domain-weighted, across all 6 scenarios; presented **verbatim** — never generated.
- Present in batches; **no feedback until the end.**
- Exactly one correct option; three plausible distractors.
- End with: honest scorecard (per-domain + est. scaled score + PASS/FAIL), a full 60-question answer key, and a study plan.
- "I'm done" → submit early; unanswered count as incorrect.
