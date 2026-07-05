# Domain 3: Claude Code Configuration & Workflows

*Study section for the Claude Certified Architect – Foundations exam (20% weight). Verified against the official Claude Code documentation at **code.claude.com/docs** (the old `docs.anthropic.com` / `docs.claude.com` paths now 301-redirect here) as of July 2026.*

> **Read-this-first accuracy note.** Two facts on the official exam guide have materially changed and you should learn the *current* reality even if a question is worded loosely:
> 1. **Custom slash commands have been merged into skills.** `.claude/commands/*.md` still works, but skills (`.claude/skills/<name>/SKILL.md`) are now the recommended, more capable form. If a skill and a command share a name, the skill wins.
> 2. **Path-scoped conventions now exist for BOTH rules and skills.** `.claude/rules/` files take a `paths:` frontmatter field, and (newer) `SKILL.md` also accepts a `paths:` field.

---

## 3.1 The CLAUDE.md configuration hierarchy

### Why it matters
Each Claude Code session starts with a **fresh context window**. CLAUDE.md files are how you carry persistent instructions across sessions. They are loaded as a **user message after the system prompt** — they are *context, not enforced configuration*. For hard guarantees (must-run-every-time actions), use a **hook**, not CLAUDE.md.

### The load order (broadest → most specific)

| Scope | Location | Shared with |
|---|---|---|
| **Managed policy** (enterprise) | macOS `/Library/Application Support/ClaudeCode/CLAUDE.md`; Linux/WSL `/etc/claude-code/CLAUDE.md`; Windows `C:\Program Files\ClaudeCode\CLAUDE.md` | All users on the machine |
| **User instructions** | `~/.claude/CLAUDE.md` | Just you, all projects — **not** version-controlled |
| **Project instructions** | `./CLAUDE.md` **or** `./.claude/CLAUDE.md` | Team, via source control |
| **Local instructions** | `./CLAUDE.local.md` | Just you, this project (add to `.gitignore`) |

Key confirmed details:
- User-level **is** `~/.claude/CLAUDE.md`. ✅ (matches exam guide)
- Project CLAUDE.md can live at **either** the repo root `./CLAUDE.md` **or** `./.claude/CLAUDE.md`. ✅
- Files are **concatenated, not overridden**. Ordering is filesystem-root-down-to-cwd, so *instructions closer to where you launched Claude are read last*.

### How directory-level (nested) CLAUDE.md loads
Claude walks **up** the directory tree from cwd and loads every ancestor `CLAUDE.md` **in full at launch**. Files in **subdirectories below cwd load on demand** — only when Claude reads a file in that subdirectory.

### @import syntax (modular referencing) — confirmed
```markdown
See @README for project overview and @package.json for available commands.

# Additional Instructions
- git workflow @docs/git-instructions.md
- Personal overrides @~/.claude/my-project-instructions.md
```
- Syntax is `@path/to/import`. Relative paths resolve **relative to the file containing the import**, not cwd. Absolute and `~/` paths allowed.
- Recursive imports allowed, **max depth 4 hops**.
- Imports are **expanded and loaded at launch** — they help *organization*, but **do not reduce token/context cost**. (Common exam trap.)
- To mention a path literally *without* importing, wrap it in backticks: `` `@README` ``.

**Exam use of @import:** selectively include relevant *standards files* in each package's CLAUDE.md based on that maintainer's domain knowledge (keeps CLAUDE.md modular).

### The `/memory` command — confirmed
`/memory` lists all **CLAUDE.md, CLAUDE.local.md, and rules files loaded in the current session** and lets you open/edit them. **This is the canonical way to verify which memory files are loaded and diagnose inconsistent behavior across sessions.** (Exam favorite.) `/init` bootstraps a starter CLAUDE.md by analyzing the codebase.

### ✅ Correct patterns vs ❌ anti-patterns
- ✅ Keep each CLAUDE.md **specific and verifiable** ("Use 2-space indentation", "Run `npm test` before committing").
- ✅ Put personal, always-on prefs in `~/.claude/CLAUDE.md`; team standards in project CLAUDE.md; secrets/sandbox URLs in gitignored `CLAUDE.local.md`.
- ✅ **Diagnosis skill:** a new team member not receiving instructions because they're in *user-level* rather than *project-level* config → move them to project-level `.claude/CLAUDE.md` (committed to VCS).
- ❌ The **over-specified CLAUDE.md** — long files cause Claude to *ignore* rules.
- ❌ Using `@import` expecting token savings (it doesn't save context). Use **path-scoped rules or skills** for that.
- ❌ Putting a multi-step procedure in CLAUDE.md — move it to a **skill**.

---

## 3.2 `.claude/rules/` — modular & path-scoped conventions

### Why it matters
For larger projects, split instructions into topic files instead of one monolithic CLAUDE.md (e.g., `testing.md`, `api-conventions.md`, `deployment.md`). The killer feature is **path scoping**: a rule can load **only when Claude works with matching files**, which *reduces context and tokens*.

### Setup
```
your-project/
├── .claude/
│   ├── CLAUDE.md
│   └── rules/
│       ├── code-style.md
│       ├── testing.md
│       └── backend/security.md   # discovered recursively
```
- A rule **without** a `paths:` frontmatter loads **at launch, same priority as `.claude/CLAUDE.md`**.
- User-level rules in `~/.claude/rules/` apply to every project.

### Path-specific rules — frontmatter format (confirmed)
```markdown
---
paths:
  - "src/api/**/*.ts"
  - "terraform/**/*"
  - "**/*.test.tsx"
---

# API Development Rules
- All API endpoints must include input validation
- Use the standard error response format
```
- Field name is exactly **`paths`**, a YAML list of **glob patterns**.
- Glob semantics: `**/*.ts` (all TS anywhere), `src/**/*` (everything under `src/`), brace expansion `{ts,tsx}` supported.
- **Triggers when Claude reads/opens a matching file**, *not* on every tool use.

### Advantage of glob rules over directory-level CLAUDE.md (exam point)
A directory-level (nested) CLAUDE.md only applies to **one directory subtree**. A `paths:` glob rule can span **multiple directories** (e.g. `**/*.test.tsx` matches tests spread throughout the codebase) with a single file, and loads lazily so it doesn't spend context until relevant. **Use path rules for conventions that follow a *file type* regardless of location; use subdirectory CLAUDE.md only when a convention is truly local to one directory.**

> `.claude/rules/` is the **recommended alternative to a monolithic CLAUDE.md** — confirmed; the exam guide is correct here.

---

## 3.3 Custom slash commands & Skills

### The big change: commands merged into skills
- `.claude/commands/deploy.md` and `.claude/skills/deploy/SKILL.md` **both create `/deploy`**.
- Existing `.claude/commands/` files keep working and support the **same frontmatter**.
- **Skills are recommended** — they add a directory for supporting files, invocation control, subagent execution, and automatic (model-invoked) loading.
- If a skill and a command share a name, **the skill takes precedence.**

### Where skills / commands live (confirmed)

| Scope | Skill path | Command path | Applies to |
|---|---|---|---|
| **Personal / user** | `~/.claude/skills/<name>/SKILL.md` | `~/.claude/commands/<name>.md` | All your projects (personal) |
| **Project** (shared via VCS) | `.claude/skills/<name>/SKILL.md` | `.claude/commands/<name>.md` | This project, team-wide |

- **Command name comes from the location**, not frontmatter: directory name for a skill, filename for a command.
- **Personal skill customization:** create variants in `~/.claude/skills/` **with different names** to avoid affecting teammates.

### SKILL.md frontmatter reference (all confirmed)
```yaml
---
name: deploy                       # optional; defaults to dir name
description: Deploy to production. Use when the user asks to ship a release.
argument-hint: [environment]       # autocomplete hint / prompt for required params  ✅
allowed-tools: Bash(git *) Read    # restrict/pre-approve tools while skill active  ✅
context: fork                      # run in an isolated subagent context  ✅
agent: Explore                     # which subagent type for context: fork
model: opus                        # model override for this skill
paths: ["src/**/*.ts"]             # auto-activate only for matching files (newer)
---
Your skill instructions here...
```

Exam-critical fields:
- **`context: fork`** ✅ — runs the skill in a **forked/isolated subagent context**; the SKILL.md body becomes the subagent's prompt; it has **no access to your conversation history** — so its output doesn't pollute the main conversation. Use for **verbose output** (codebase analysis) or **exploratory context** (brainstorming alternatives).
- **`allowed-tools`** ✅ — restrict tool access during skill execution (e.g., limiting to file write operations to prevent destructive actions).
- **`argument-hint`** ✅ — prompt developers for required parameters when they invoke the skill without arguments.

### Choosing skills vs CLAUDE.md/rules (the decision rule)
| Use… | When |
|---|---|
| **CLAUDE.md** (always loaded) | Universal standards every session needs: build commands, conventions, "always do X" |
| **`.claude/rules/` (path-scoped)** | Conventions tied to specific file types/dirs; load only when relevant |
| **Skill** (on-demand invocation) | A task-specific **procedure/workflow**, or long reference material that should cost ~0 tokens until invoked |

> Rule of thumb: choose **skills for on-demand, task-specific workflows** and **CLAUDE.md for always-loaded universal standards.**

### ✅/❌
- ✅ Create **project-scoped** slash commands in `.claude/commands/` for team-wide availability via version control.
- ❌ `context: fork` on a pure "conventions" skill with no task — the subagent gets guidelines but no actionable prompt.
- ❌ Bloating a skill body — it stays in context across turns after invocation.

---

## 3.4 Plan mode vs direct execution

### What plan mode is
Plan mode = a **permission mode** where Claude **researches and proposes changes without making them** (reads files, runs read-only shell commands, writes a plan; does **not** edit source). It enables **safe exploration and design before committing** to changes, preventing costly rework.

### How to enter it (confirmed)
- **`Shift+Tab`** cycles `default (Manual)` → `acceptEdits` → `plan`.
- Prefix a single prompt with **`/plan`**.
- Start with the flag: **`claude --permission-mode plan`**.
- Set as default in `.claude/settings.json`: `{"permissions": {"defaultMode": "plan"}}`.

### When to use which
- **Plan mode**: complex tasks with **large-scale changes, multiple valid approaches, architectural decisions, and multi-file modifications** — e.g., microservice restructuring, a library migration affecting 45+ files, choosing between integration approaches with different infrastructure requirements.
- **Direct execution**: simple, well-scoped changes — e.g., adding a single validation check to one function, a single-file bug fix with a clear stack trace, adding a date-validation conditional.
- **Combine:** plan mode for investigation, then direct execution for implementation (e.g., plan a library migration, then execute the planned approach).

> **Sample Q5:** restructure a monolith into microservices (dozens of files, service-boundary decisions) → **enter plan mode**. Starting with direct execution risks costly rework; the complexity is *already stated in the requirements*, not something that "might emerge later."

### The Explore subagent (isolating verbose discovery)
The built-in **`Explore`** subagent isolates verbose discovery output in a **separate context window** and returns summaries — use it during verbose discovery phases to **prevent context window exhaustion during multi-phase tasks**.

---

## 3.5 Iterative refinement patterns

### Give Claude a way to verify its work (the core principle)
- **Concrete input/output examples** (the most effective way to communicate expected transformations when prose is interpreted inconsistently):
  - ❌ "implement a function that validates email addresses"
  - ✅ "write a `validateEmail` function. Examples: `user@example.com` → true, `invalid` → false, `user@.com` → false. **Run the tests after implementing.**"
  - Provide **2–3 concrete input/output examples**; add specific test cases with example input and expected output to fix edge-case handling (e.g., null values in migration scripts).
- **Test-driven iteration**: write test suites first — covering expected behavior, **edge cases, and performance requirements** — then iterate by sharing test failures to guide progressive improvement.
- **The interview pattern** ✅: have Claude **ask questions** to surface considerations the developer may not have anticipated (cache invalidation strategies, failure modes) *before* implementing solutions in unfamiliar domains.

### Single message vs sequential (exam framing)
- **Single detailed message** for **interacting/interdependent** problems — when fixes interact, address them all in one message so Claude can reconcile them.
- **Sequential iteration** for **independent** problems — fix them one at a time.

---

## 3.6 CI/CD integration (headless / non-interactive mode)

### The flags (all confirmed)
- **`-p` / `--print`** — non-interactive mode. Reads the prompt, prints the result to stdout, and **exits without waiting for user input** — exactly what CI pipelines require. Prevents interactive input hangs.
- **`--output-format`** — `text` (the **default**) | `json` (machine-parseable structured findings, for automated posting as inline PR comments) | `stream-json` (event streams).
- **`--json-schema`** — used **with `--output-format json`**; the structured result lands in the **`structured_output`** field.
- `--allowedTools "Read,Edit,Bash"` — pre-approve tools so unattended runs don't hang on prompts.

### Example CI command lines
```bash
# Non-interactive with structured output
claude -p "Analyze this pull request for security issues" --output-format json | jq -r '.result'

# JSON Schema-constrained extraction
claude -p "Extract the main function names from auth.py" \
  --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array","items":{"type":"string"}}},"required":["functions"]}' \
  | jq '.structured_output'
```

> **Sample Q10:** `claude "Analyze this pull request..."` **hangs** waiting for interactive input in CI → **add the `-p` flag**. (`CLAUDE_HEADLESS` env var and `--batch` flag don't exist; redirecting stdin from `/dev/null` is a Unix workaround that doesn't properly address Claude Code's command syntax.)

### CLAUDE.md for project context + session isolation for review (confirmed)
- **CLAUDE.md provides project context** — testing standards, fixture conventions, review criteria — to CI-invoked Claude Code. Document valuable test criteria and available fixtures there to improve test-generation quality and reduce low-value test output.
- **Session context isolation for review**: an **independent review instance** is more effective at reviewing changes than the *same* Claude session that generated the code — the generator retains its own reasoning context and is biased toward code it just wrote.
- When re-running reviews after new commits, **include prior review findings in context** and instruct Claude to report only new or still-unaddressed issues to **avoid duplicate comments.** Provide existing test files so test generation avoids duplicate scenarios.

---

## Key exam takeaways

- **User-level CLAUDE.md is `~/.claude/CLAUDE.md`** and is **not** version-controlled; project CLAUDE.md (`./CLAUDE.md` or `./.claude/CLAUDE.md`) is shared via VCS; `CLAUDE.local.md` is per-user/gitignored. Load order: managed → user → project → local, **concatenated**.
- **`@path` import** syntax; relative to the importing file; **max depth 4**; imports load at launch and **do NOT save context** — use path-scoped rules/skills for token savings.
- **`/memory`** lists which CLAUDE.md / rules files are loaded — the way to verify memory loading and diagnose cross-session inconsistency. `/init` bootstraps a CLAUDE.md.
- **`.claude/rules/`** = modular alternative to a monolithic CLAUDE.md; frontmatter field is **`paths:`** (YAML list of globs like `["terraform/**/*"]`, `**/*.test.tsx`); path-scoped rules load **only when matching files are touched**, saving tokens — and glob rules span **multiple directories**, which directory-level CLAUDE.md cannot.
- **Custom commands are now merged into skills.** `.claude/commands/*.md` (project) and `~/.claude/commands/*.md` (user) still work; skills at `.claude/skills/<name>/SKILL.md` recommended. Skill > command on name clash.
- **SKILL.md frontmatter**: **`context: fork`** (isolated subagent, no chat history, use for verbose/exploratory output), **`allowed-tools`** (restrict/pre-approve), **`argument-hint`** (prompt for params) — all real.
- **Skills = on-demand task-specific workflows** vs **CLAUDE.md = always-loaded universal standards**; move procedures into skills.
- **Plan mode**: enter via **`Shift+Tab`**, **`/plan`**, or **`--permission-mode plan`**; read-only, proposes a plan before editing; use for **multi-file / architectural / multiple-valid-approach** work; **direct execution** for single-file, clearly-scoped changes. The **Explore subagent** isolates verbose discovery output.
- **Iterative refinement**: 2–3 concrete input/output examples; **write tests first → share failures**; the **interview pattern** to surface considerations; **single message for interdependent problems, sequential for independent ones.**
- **CI/CD**: **`-p`/`--print`** for non-interactive (prevents hangs); **`--output-format json`** + **`--json-schema`** (result in `structured_output`) for machine-parseable findings; **CLAUDE.md supplies project context**; an **independent review instance beats self-review**; include prior findings to avoid duplicate comments.

---

## References
- CLAUDE.md, memory hierarchy, `@import`, `.claude/rules/`, `/memory`: https://code.claude.com/docs/en/memory
- Skills & SKILL.md frontmatter, `context: fork`, allowed-tools, argument-hint, commands merged into skills: https://code.claude.com/docs/en/skills
- Non-interactive/headless mode, `-p`, `--output-format`, `--json-schema`: https://code.claude.com/docs/en/headless
- Permission modes, plan mode entry (`Shift+Tab`, `/plan`, `--permission-mode plan`): https://code.claude.com/docs/en/permission-modes
- Best practices: Explore→Plan→Code, verification, interview pattern, adversarial review, fan-out: https://code.claude.com/docs/en/best-practices

*Note: `www.anthropic.com/engineering/claude-code-best-practices` now redirects to `code.claude.com/docs/en/best-practices`; `docs.anthropic.com` / `docs.claude.com/en/docs/claude-code/*` now redirect to `code.claude.com/docs/en/*`.*
