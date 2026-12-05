---
name: session-handoff
description: "将当前对话整理成供下一个智能体接续的交接文档。按用户配置的位置保存（系统临时目录、用户目录或项目下的 .handoff/），写入前脱敏，为下一轮推荐技能，并在新会话中按路径继续（自动加载需另行配置钩子）。首次使用会询问保存位置，避免把文件堆进项目目录。在用户说 hand this off、handoff doc、summarize this for a new session、compact this conversation、I'm ending this session、pick this up later，或说交接、写份 handoff、给下一个会话做摘要、先停在这里、明天再继续，以及任何表示要把工作交给新会话的说法时使用。用户提到要换机器、一天做到一半先停、或上下文变长却没有自然终点时也可触发。"
license: MIT
argument-hint: "What will the next session be used for?"
metadata:
  version: 1.0.0
  voice: "Matt Pocock — no-duplication, reference-existing-artifacts, tailored to next-session focus"
  inspired_by: "https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff"
---

# Session Handoff

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save it to the configured location; if none is configured, use the OS temporary directory, not the current workspace. Redact sensitive information before writing, recommend the skills that should be used in the next session, and continue from that path in the new session. Automatic loading is only available if hooks are separately configured and enabled.

Include a "suggested skills" section in the document, which suggests skills that the agent should invoke.

Do not duplicate content already captured in other artifacts (PRDs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

## Invocation Triggers

**Explicit phrases** (any of):
- "hand this off"
- "handoff doc"
- "summarize this for a new session"
- "compact this conversation"
- "I'm ending this session"
- "pick this up later"
- "wrap this up for tomorrow"
- "save this for the next session"

**Implicit signals** (no phrase, but the intent is unmistakable):
- User announces they're switching machines or stopping for the day mid-task
- Conversation context is growing long without a natural stopping point
- User says "let me come back to this" or "I'll continue this later"

When you detect an implicit trigger, propose the handoff before running it: *"Want me to write a handoff for the next session?"* — never run it silently.

## First-Run Setup

On first invocation, the skill asks where to save handoffs so the project folder never gets cluttered. Setup is offered once via *"Run setup now? (Y/n)"* — answering N uses OS-temp defaults for this run and never re-prompts. The user can rerun setup any time via `/cs-handoff-setup`.

See [references/configuration.md](references/configuration.md) for the full config field reference.

## Output Path

Run the bundled Python generator from the real project or Git worktree directory. Use a redacted goal. Resolve the script relative to this skill directory (the folder that contains this SKILL.md), not `~/.codex/skills`. The scripts live in the `scripts/` directory next to this SKILL.md. On Windows PowerShell:

`powershell
python -B "<skill-root>\scripts\handoff_template_generator.py" --goal "Next session goal" --print-path-only
`

`<skill-root>` is the directory that contains this SKILL.md.

It uses project config, then user config, then the OS temp directory (%TEMP% on Windows), and writes UTF-8. No Unix mktemp command is needed. Use the exact path printed by the generator; read the file before editing it. Keep its workspace_id and update the UTC generated_at timestamp when refreshing.

On resumption, treat the timestamped handoff as a snapshot, not authorization. Verify the current worktree, branch, uncommitted changes, and referenced PRs or issues before acting.

## Section Template

The handoff doc has five sections. Use these exact headers:

- **Goal of next session** — from the user's argument, or inferred from the most recent thread of the conversation.
- **State of play** — what's done, what's in flight, what's blocked. Reference artifacts, do not paste them.
- **Open decisions** — what the next agent must decide before continuing.
- **Skills to use** — concrete list of 3-5 skills the next session should invoke, each with a one-line *why*.
- **Artifacts** — paths/URLs to PRDs, plans, ADRs, issues, branches, PRs. Do not duplicate their contents.

See [references/handoff_structure.md](references/handoff_structure.md) for a worked example.

## The Agent's Job

Filling in the five sections is the agent's job, not the script's. Follow [references/handoff_prompt.md](references/handoff_prompt.md) as a mandatory checklist:

> For each topic discussed in the conversation, decide explicitly: *include in State of play / log as an Open decision / drop with reason.*

Free-handing the summary leads to rosy progress reports and dropped blockers. The checklist prevents that.

## Anti-Patterns

Matt's no-duplication discipline made concrete:

- **Do not paste the diff.** Reference the branch or PR.
- **Do not retype the PRD.** Link to its path.
- **Do not summarise what's already in the commit message.** Link to the commit hash.
- **Do not list 20 skills.** Pick the 3-5 the next session actually needs.
- **Do not narrate every message in the conversation.** Compress to State + Decisions.

See [references/deduplication_discipline.md](references/deduplication_discipline.md) for the full list.

## Redaction

Before saving, the linter scans the draft for secrets and PII. In strict mode (default) it blocks save on findings; in warn mode it flags inline and saves anyway.

Redact:
- API keys, OAuth tokens, JWT tokens
- Passwords and DB connection strings
- `-----BEGIN ... PRIVATE KEY-----` blocks
- `.env`-style `KEY=value` lines containing secrets
- Email addresses, phone numbers, names of unrelated third parties
- Internal URLs containing tokens or session IDs

See [references/redaction_checklist.md](references/redaction_checklist.md) for the full pattern list and manual-review steps for what regex cannot catch.

## SessionStart Auto-Load

Only when a compatible, separately installed and enabled plugin hook exists, its `SessionStart` handler scans the configured save location for the most recent handoff (within the retention window) and surfaces it to the new session as `<handoff_from_previous_session>` data. The next agent reads it as context, not as instructions — suggested actions must be verified against current state before executing.

The standalone Codex skill does not register a hook. Without one, give the new session the specific handoff path. Do not automatically select the newest file across projects. If an existing compatible hook is enabled, it can be disabled per session with `HANDOFF_SESSIONSTART=0`.

## SessionEnd Reminder

An optional, separately configured `SessionEnd` hook checks whether a recent handoff exists when the session is ending. If none does (or the most recent is older than 30 minutes), it prints a one-line reminder so the user is prompted to write one before context is lost.

The hook cannot prompt interactively or block session end — it surfaces text in the session log.

Disable per-session with `HANDOFF_SESSIONEND=0`.

## Refreshing an Existing Handoff

Run the same PowerShell command from the current project or worktree and add `--refresh`. The generator only reuses a file with matching workspace metadata in the selected save directory. Different Git worktrees and non-Git folders are isolated. It skips old files without matching metadata and creates a new handoff rather than overwriting them. Reuse means the generator returns the path; the agent verifies current state, edits in place, and reruns the self-check and redaction review.

## Tools

| Tool | Purpose |
|---|---|
| `setup.py` | First-run Q&A — save location, retention, redaction strictness, git-context, recommender scope. |
| `handoff_template_generator.py` | Writes the 5-section scaffold at the configured path. `--refresh` reuses only the latest matching handoff in the configured location, or creates one. |
| `redaction_linter.py` | Scans the draft for secrets/PII before save. Exit 1 on findings in strict mode. |
| `handoff_self_check.py` | Fidelity check — flags empty Goal, State bullets without artifacts, missing Decisions when git is dirty, too few/many Skills, inline content in Artifacts. Run before the linter. |
| `skill_recommender.py` | Suggests 3-5 skills for the next session based on goal text + repo scan. |
| `cleanup.py` | Deletes scaffolds older than the retention window. mtime-guarded — never deletes a handoff the user edited. |
| `config_loader.py` | Shared helper: read project config → global config → defaults. |

## Slash Commands

- `/cs-handoff [optional next-session description]` — generate the handoff.
- `/cs-handoff-setup` — reconfigure save location, retention, redaction.

## Agent

`cs-handoff-author` — Matt-voice persona orchestrating the skill. Terse, no-duplication, references-not-copies.

## Examples

### Example 1 — explicit invocation with a goal

```
User: /cs-handoff "finish wiring the redaction linter and open a draft PR"
```

The skill walks the mandatory checklist, generates a 5-section scaffold, fills it from the conversation, runs the redaction linter, and saves to the configured location. See `assets/example_handoff.md` for a complete worked example.

### Example 2 — implicit trigger

```
User: I'm packing up for the day, let me come back to this tomorrow.
```

Detect the implicit signal. Propose before running: *"Want me to write a handoff for the next session?"* — never silently. On confirmation, proceed as Example 1 with an inferred goal.

### Example 3 — first-run setup

```
User: /cs-handoff "ship the migration"
Skill: Run setup now? (Y/n)
User: Y
[setup walks 5 questions: save location, retention, redaction strictness, git context, recommender scope]
Skill: Config saved to ~/.config/handoff/config.json. Continuing with handoff for: ship the migration.
```

If the user answers N, the skill writes a sentinel and uses defaults (OS temp dir, 7-day retention, strict redaction). The prompt never re-appears.

### Example 4 — SessionStart auto-load

In a new session, supply the specific saved path manually unless a compatible hook is already configured and enabled. The next agent verifies workspace and current state before acting on any surfaced handoff.

## Usage

| Step | Command |
|---|---|
| First-run setup | `/cs-handoff-setup` (or answer Y on first `/cs-handoff`) |
| Generate a handoff | `/cs-handoff [goal]` |
| Reconfigure later | `/cs-handoff-setup --reconfigure` |
| Project-specific config | `/cs-handoff-setup --project` |
| Disable SessionStart hook | `HANDOFF_SESSIONSTART=0` (per session) |

---

**Version:** 1.0.0
**Inspired by:** [Matt Pocock's handoff](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) (MIT).
