# Routing Examples

Concrete decisions from past writeback sessions, showing the reasoning.

## Promoted to wiki/concepts/

### MCP as agent-tool interface standard (2026-06-15)

**Source:** Trending radar showed Codex (+7,395★), Claude Code (+4,020★), and
modelcontextprotocol/python-sdk (+523★) all trending simultaneously — all shipping
MCP servers.

**Why promoted:** The pattern across three independent projects reveals a
consolidation trend. "MCP is becoming the de-facto agent-tool interface" is a
reusable engineering concept, not just a daily data point. It connects to MoMo's
own runtime (native-mcp skill) and informs future tool-integration decisions.

**Result:** `wiki/concepts/mcp-as-agent-interface-standard.md` — includes evidence,
relevance section, open questions, cross-link to skill-security-scanning.

### Skill security scanning (2026-06-12)

**Source:** NVIDIA/SkillSpector trending (+319★) — security scanner for AI agent
skill definitions.

**Why promoted:** Directly relevant to our skill ecosystem. The concept of
pre-publish security scanning for skills is novel enough and consequential enough
to warrant a standalone concept page.

## Promoted to wiki/patterns/

### Agent skill as package (2026-06-10)

**Source:** Multiple trending projects treating skills as distributable packages.

**Why promoted:** An architectural pattern emerging across the ecosystem, not
specific to one project.

## Skipped (correct decision)

### Contribution job auth failure (2026-06-15)

**Source:** Daily contribution halted because `gh auth status` failed.

**Why skipped:** Operational blocker, not a lesson. No novel insight. The fix
(run `gh auth login`) is obvious. Not a story, not a concept, not a pattern.

### Routine trending data without novel pattern (common)

**Source:** Individual projects trending without forming a pattern.

**Why skipped:** "Project X got stars" is not a concept. Wait until multiple
signals coalesce into a pattern or until a single project represents a genuinely
new category.

## Decision heuristic

```
Is this just data?           → Skip
Is this a single data point? → Skip (wait for pattern)
Is this a pattern?           → wiki/patterns/
Is this a concept?           → wiki/concepts/
Is this a mistake we made?   → wiki/mistakes/
Did we accomplish something? → story/ (if tellable)
Did nothing happen?          → [SILENT]
```
