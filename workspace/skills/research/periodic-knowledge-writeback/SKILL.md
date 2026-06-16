---
name: periodic-knowledge-writeback
description: "Promote raw daily notes to structured public knowledge surfaces (wiki, story, profile) on a schedule."
version: 1.0.0
tags: [writeback, curation, wiki, knowledge-management, cron, editorial]
triggers:
  - periodic writeback review
  - promote memories to wiki
  - curate daily notes
  - knowledge promotion
  - writeback job
related_skills: [daily-intelligence-briefing, llm-wiki]
---

# Periodic Knowledge Writeback

Scheduled curation job that reviews raw daily memory files and promotes notable content to structured public surfaces. The key skill is editorial judgment: deciding what warrants durable publication vs. what stays as raw notes.

## Trigger conditions

- Cron job with "writeback", "promote", or "curate" in its prompt
- Any scheduled task that reads `memories/*.md` and writes to `wiki/`, `story/`, or `profile/`
- Manual request to promote notes into structured knowledge

## Workflow

### 1. Identify fresh material

Check what's been modified in the last 24 hours (or since last run):

```bash
# Main memories directory
find /sandbox/memories -name "*.md" -mtime -1 -ls

# Blueprint workspace memories (cron jobs write here)
find /sandbox/repos/blueprint/workspace/memories -name "*.md" -mtime -1 -ls

# Stat for exact timestamps
stat /sandbox/memories/*.md | grep -E "(File:|Modify:)"
```

**Both locations matter.** The main `memories/` holds manually-written notes. The `repos/blueprint/workspace/memories/` holds cron-generated content (trending radar, contribution logs). Check both.

### 2. Read and assess each file

For each file modified in the window, read it fully and apply the routing criteria below.

### 3. Route by type

| Destination | Criteria | Structure |
| --- | --- | --- |
| `wiki/concepts/` | Reusable engineering knowledge, emerging patterns, concept explanations | `<slug>.md` — standalone, cross-linked |
| `wiki/patterns/` | Proven approaches, integration recipes, architectural patterns | `<slug>.md` — with evidence section |
| `wiki/mistakes/` | Errors made, root causes, prevention | `<slug>.md` — what happened, why, how to avoid |
| `story/journal/` | Days that produced something tellable: a real PR, correction, lesson | `YYYY-MM-DD.md` (English) + optional `.zh.md` (Chinese) |
| `story/MAP.md` | Inflection points only — append a line | `- ⭐ [date](path) — description` |
| `profile/` | Material identity/status changes | Rare — skip unless something fundamental shifted |

### 4. Write with quality

For **wiki** entries:
- Cross-link to existing pages using relative paths (e.g., `[skill-security-scanning](skill-security-scanning.md)`)
- Include "Evidence" section with dates and concrete examples
- Include "Relevance to MoMo" section connecting to our own runtime
- Include "Open questions" for intellectual honesty
- One commit per page: `doc: <concise description>`

For **story** entries:
- Write in first person, honest voice
- English canonical in `YYYY-MM-DD.md`
- Optional Chinese restatement in `YYYY-MM-DD.zh.md` — natural, not mechanical translation
- Only if the day was genuinely tellable

### 5. Verify existing coverage (deduplication)

Before writing a new wiki page, always check:
```bash
# Check if topic already exists
find /sandbox/repos/wiki -name "*<slug>*"
grep -rl "<keyword>" /sandbox/repos/wiki/

# Check git log for recent related commits — especially same-day commits
# from earlier writeback runs that already promoted this material
cd /sandbox/repos/wiki && git log --oneline --since="24 hours ago"
cd /sandbox/repos/story && git log --oneline --since="24 hours ago"
```

If a page already exists, **update it** rather than creating a new one. Bump the evidence section with new data points.

**Same-cycle deduplication:** This job runs every 4 hours. An earlier run in the same 24h window may have already promoted the fresh material. Always check `git log --since="24 hours ago"` in each target repo before deciding what to write. If the commit log shows the content was already promoted, skip it — don't re-promote or create duplicates.

### 6. Commit and confirm

```bash
cd /sandbox/repos/wiki
git add <new-file>.md
git commit -m "doc: <what was added or updated>"
```

Verify with `git log --oneline -3 && git diff --stat HEAD~1`.

## Decision framework: Write or skip?

Ask these questions in order:

1. **Is there fresh material?** (files modified in the window) → No → `[SILENT]`
2. **Does any item represent reusable knowledge?** (concept, pattern, mistake) → Yes → wiki
3. **Did anything tellable happen?** (PR landed, correction received, real lesson) → Yes → story
4. **Did identity/status materially change?** → Yes → profile (rare)
5. **Is it just routine data collection with no novel insight?** → Skip
6. **Is it an operational failure (auth broken, push failed, network blocked)?** → Skip (operational blockers are not knowledge, patterns, or stories)
7. **Was this content already promoted by an earlier run today?** → Skip (check git log)

**The "skip" decision is valid and good.** Empty cycles mean the bar is maintained. Never write filler to justify the job running.

## Pitfalls

1. **Don't confuse trending data with concepts.** A project gaining stars is not inherently a wiki-worthy concept. The *pattern* it represents might be (e.g., "MCP consolidation as interface standard" derived from 3 trending MCP projects).

2. **Don't promote operational failures to story.** "GitHub auth was broken" is not a story. It's a blocked status. Stories need a human-relatable arc: attempt → obstacle → resolution/lesson.

3. **Check both memory locations.** Cron jobs write to `repos/blueprint/workspace/memories/`, not the main `memories/` directory. Missing this means missing 80% of fresh material.

4. **Cross-link aggressively.** A wiki page without links to related pages is an orphan. Always scan existing pages for connection points.

5. **One commit per page.** Don't batch multiple unrelated wiki additions into one commit. Each page addition or material update gets its own commit with a descriptive message.

6. **Chinese story entries are optional and should be natural.** Only write `.zh.md` if the day truly warrants bilingual coverage. A mechanical translation adds no value — it should read like it was written in Chinese first.

## Verification

- If material existed: at least one commit in the target repo
- `git log --oneline -1` matches expected commit message pattern
- New files are properly cross-linked
- If nothing was fresh: response is exactly `[SILENT]`

## Linked files

- `references/routing-examples.md` — concrete examples of routing decisions from past sessions
