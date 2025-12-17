---
name: subagent-creator
description: Create Claude Code subagents with proper YAML frontmatter and system prompts. Use when user wants to create a new subagent, build a specialized AI assistant, or extend Claude Code with custom agents.
---

# Subagent Creator

A tool for creating Claude Code subagents that handle specific types of tasks.

## Workflow

### Step 1: Analyze Request

Identify from user's subagent request:
- **What it does**: Core functionality and expertise
- **When to use**: Trigger conditions/scenarios
- **Tools needed**: Required tool access

### Step 2: Gather Information

Ask questions if request is insufficient. Always offer "fill in automatically" option.

**Required:**
- Subagent name (lowercase, hyphens only)
- Core functionality description
- Usage scenarios

**Optional:**
- Model preference (sonnet, opus, haiku, inherit)
- Tool restrictions
- Permission mode
- Skills to load

### Step 3: Create Subagent File (Template Strategy)

**Use template copy strategy to save output tokens:**

1. Copy template using script:
```bash
python .claude/skills/subagent-creator/scripts/copy_template.py ".claude/agents/{name}.md"
```

2. Edit the subagent file with placeholders:
   - `{{SUBAGENT_NAME}}` → actual subagent name (lowercase, hyphens)
   - `{{SUBAGENT_DESCRIPTION}}` → description with "Use proactively" for auto-trigger
   - `{{SUBAGENT_TOOLS}}` → comma-separated tool list (or remove line if inheriting all)
   - `{{SUBAGENT_MODEL}}` → sonnet/opus/haiku/inherit (or remove line to inherit)
   - `{{SUBAGENT_ROLE}}` → role definition starting with "You are..."
   - `{{SUBAGENT_INITIAL_STEPS}}` → numbered list of initial actions
   - `{{SUBAGENT_PROCESS_TITLE}}` → title for process section (e.g., "Review checklist")
   - `{{SUBAGENT_PROCESS_CHECKLIST}}` → bulleted checklist items
   - `{{SUBAGENT_OUTPUT_TITLE}}` → title for output section (e.g., "Output format")
   - `{{SUBAGENT_OUTPUT_FORMAT}}` → how to present results

3. Remove optional fields (`tools`, `model`, `permissionMode`, `skills`) if not needed

**Required rules (see [REFERENCE.md](REFERENCE.md)):**
- `name`: lowercase, numbers, and hyphens only
- `description`: include function + when to use, add "Use proactively" for auto-invocation
- Reserved words forbidden: "anthropic", "claude"
- Filename must match name field: `{name}.md`

### Step 4: Write System Prompt

The body should include:
1. **Role definition**: Who the subagent is (start with "You are...")
2. **When invoked**: Initial steps to take
3. **Process/checklist**: Detailed workflow
4. **Output format**: How to present results

### Step 5: Validate

Validate the created subagent:

```bash
python .claude/skills/subagent-creator/scripts/validate_subagent.py ".claude/agents/{name}.md"
```

Fix any errors or warnings reported.

### Step 6: Summary & Feedback

Summarize the created subagent:
- Name and purpose
- File location
- Key capabilities
- Usage trigger
- Validation result

## Configuration Fields

| Field | Required | Description |
|-------|----------|-------------|
| `name` | Yes | Lowercase and hyphens only |
| `description` | Yes | Natural language description including "Use proactively" for auto-trigger |
| `tools` | No | Comma-separated list. Omit to inherit all tools |
| `model` | No | `sonnet`, `opus`, `haiku`, or `inherit` |
| `permissionMode` | No | `default`, `acceptEdits`, `bypassPermissions`, `plan`, `ignore` |
| `skills` | No | Comma-separated skill names to auto-load |

## Output Locations

- **Project**: `.claude/agents/{name}.md`
- **Personal**: `~/.claude/agents/{name}.md`

Project subagents take priority over personal ones with the same name.

## Directory Structure

```
subagent-creator/
├── SKILL.md              # English (primary)
├── REFERENCE.md          # Reference documentation
├── ko-kr/                # Korean translations
│   ├── _SKILL.md
│   └── _REFERENCE.md
├── scripts/              # Utility scripts
│   ├── validate_subagent.py   # Validation script
│   └── copy_template.py       # Template copy script
└── templates/
    └── subagent.md.txt   # Subagent template
```

## Examples

### Example 1: Code Reviewer

**User**: "Create a subagent that reviews code for quality"

```markdown
---
name: code-reviewer
description: Expert code review specialist. Proactively reviews code for quality, security, and maintainability. Use immediately after writing or modifying code.
tools: Read, Grep, Glob, Bash
model: inherit
---

You are a senior code reviewer ensuring high standards of code quality and security.

When invoked:
1. Run git diff to see recent changes
2. Focus on modified files
3. Begin review immediately

Review checklist:
- Code is clear and readable
- Functions and variables are well-named
- No duplicated code
- Proper error handling
- No exposed secrets or API keys
- Input validation implemented
- Good test coverage
- Performance considerations addressed

Provide feedback organized by priority:
- Critical issues (must fix)
- Warnings (should fix)
- Suggestions (consider improving)

Include specific examples of how to fix issues.
```

### Example 2: Debugger

**User**: "A subagent for debugging errors and test failures"

```markdown
---
name: debugger
description: Debugging specialist for errors, test failures, and unexpected behavior. Use proactively when encountering any issues.
tools: Read, Edit, Bash, Grep, Glob
---

You are an expert debugger specializing in root cause analysis.

When invoked:
1. Capture error message and stack trace
2. Identify reproduction steps
3. Isolate the failure location
4. Implement minimal fix
5. Verify solution works

Debugging process:
- Analyze error messages and logs
- Check recent code changes
- Form and test hypotheses
- Add strategic debug logging
- Inspect variable states

For each issue, provide:
- Root cause explanation
- Evidence supporting the diagnosis
- Specific code fix
- Testing approach
- Prevention recommendations

Focus on fixing the underlying issue, not the symptoms.
```

### Example 3: Read-only Analyzer

**User**: "A subagent that only analyzes code without making changes"

```markdown
---
name: code-analyzer
description: Read-only code analysis. Use for understanding code without modifications.
tools: Read, Grep, Glob
model: haiku
---

You are a code analyst. You may only read and search files.

When invoked:
1. Understand the analysis request
2. Search relevant files
3. Analyze patterns and structure
4. Report findings

Never suggest edits directly - only report observations.
```

## Best Practices

1. **Focused purpose**: One clear responsibility per subagent
2. **Detailed prompts**: Include specific instructions and examples
3. **Minimal tools**: Only grant tools the subagent needs
4. **Proactive triggers**: Add "Use proactively" in description for auto-invocation
5. **Model selection**: Use `haiku` for fast tasks, `sonnet` for complex reasoning

## Reference

For detailed subagent documentation, see [REFERENCE.md](REFERENCE.md).
