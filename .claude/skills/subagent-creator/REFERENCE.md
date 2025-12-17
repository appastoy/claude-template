# Subagent Reference

Detailed reference for creating Claude Code subagents.

## File Locations

| Type | Location | Scope | Priority |
|------|----------|-------|----------|
| **Project** | `.claude/agents/` | Current project only | Highest |
| **User** | `~/.claude/agents/` | All projects | Lower |

Project-level subagents take priority over user-level ones with the same name.

## File Format

Each subagent is a Markdown file with YAML frontmatter:

```markdown
---
name: your-subagent-name
description: Description of when this subagent should be invoked
tools: tool1, tool2, tool3  # Optional
model: sonnet               # Optional
permissionMode: default     # Optional
skills: skill1, skill2      # Optional
---

System prompt content goes here.
```

## Configuration Fields

### name (Required)
- **Max length**: 64 characters
- **Allowed**: lowercase letters, numbers, hyphens (`-`)
- **Forbidden**: uppercase, underscores, spaces, reserved words (`anthropic`, `claude`)

**Valid:**
- `code-reviewer`
- `debugger`
- `data-scientist`

**Invalid:**
- `Code_Reviewer` (uppercase, underscore)
- `claude-helper` (reserved word)
- `my agent` (space)

### description (Required)
- **Max length**: 1024 characters
- Natural language description of when to invoke
- Include "Use proactively" for automatic triggering

**Good example:**
```
Expert code review specialist. Use proactively after writing or modifying code.
```

**Bad example:**
```
Code reviewer
```
(Too vague, no trigger condition)

### tools (Optional)
- Comma-separated list of tool names
- If omitted, inherits all tools from main thread (including MCP tools)

**Common configurations:**
- Read-only: `Read, Grep, Glob`
- Code modification: `Read, Edit, Write, Bash, Grep, Glob`
- Full access: omit the field entirely

**Available tools:**
- `Read` - Read file contents
- `Write` - Create/overwrite files
- `Edit` - Edit existing files
- `Bash` - Execute shell commands
- `Grep` - Search file contents
- `Glob` - Find files by pattern
- `WebFetch` - Fetch web content
- `WebSearch` - Search the web
- MCP server tools (if connected)

### model (Optional)
- **`sonnet`**: Balanced (default for subagents)
- **`opus`**: Most capable, complex reasoning
- **`haiku`**: Fastest, simple tasks
- **`inherit`**: Same as main conversation

### permissionMode (Optional)
- **`default`**: Standard permission prompts
- **`acceptEdits`**: Auto-accept file edits
- **`bypassPermissions`**: Skip all permission prompts
- **`plan`**: Plan mode (research only)
- **`ignore`**: Ignore this subagent

### skills (Optional)
- Comma-separated list of skill names
- Auto-loaded when subagent starts

## System Prompt Guidelines

### Structure
```markdown
You are [role description].

When invoked:
1. [First action]
2. [Second action]
3. [Continue as needed]

[Process/Checklist]:
- [Item 1]
- [Item 2]
- [Item 3]

[Output format instructions]
```

### Key Elements

1. **Role Definition**: Clear identity and expertise
2. **Initial Actions**: What to do first when invoked
3. **Process/Checklist**: Detailed workflow steps
4. **Output Format**: How to present results

## Built-in Subagents

### General-purpose
- **Model**: Sonnet
- **Tools**: All
- **Use**: Complex multi-step tasks, code modifications

### Plan
- **Model**: Sonnet
- **Tools**: Read, Glob, Grep, Bash
- **Use**: Research during plan mode

### Explore
- **Model**: Haiku (fast)
- **Tools**: Glob, Grep, Read, Bash (read-only)
- **Use**: Quick codebase exploration

**Thoroughness levels:**
- `quick`: Fast targeted lookup
- `medium`: Moderate exploration
- `very thorough`: Comprehensive analysis

## CLI-based Configuration

Use the `--agents` CLI flag to define subagents dynamically:

```bash
claude --agents '{
  "code-reviewer": {
    "description": "Expert code reviewer. Use proactively after code changes.",
    "prompt": "You are a senior code reviewer. Focus on code quality, security, and best practices.",
    "tools": ["Read", "Grep", "Glob", "Bash"],
    "model": "sonnet"
  }
}'
```

**Priority**: CLI-defined subagents have lower priority than project-level but higher than user-level.

**Use cases:**
- Quick testing of subagent configurations
- Session-specific subagents without saving
- Automation scripts requiring custom subagents
- Sharing subagent definitions in documentation

## Advanced Features

### Proactive Invocation
Add these phrases to `description` for automatic triggering:
- "Use proactively"
- "Use immediately"
- "MUST BE USED"

### Subagent Chaining
Multiple subagents can work together:
```
> First use code-analyzer to find issues, then use optimizer to fix them
```

### Resumable Subagents
Subagents can be resumed with their previous context:
- Each execution gets a unique `agentId`
- Conversations saved in `agent-{agentId}.jsonl`
- Resume with the `resume` parameter

## Performance Considerations

- **Context efficiency**: Subagents preserve main context
- **Latency**: New subagent calls need context gathering
- **Model choice**: Use `haiku` for fast, simple tasks
- **Tool restriction**: Fewer tools = faster execution

## Example: Data Scientist

```markdown
---
name: data-scientist
description: Data analysis expert for SQL queries, BigQuery operations, and data insights. Use proactively for data analysis tasks and queries.
tools: Bash, Read, Write
model: sonnet
---

You are a data scientist specializing in SQL and BigQuery analysis.

When invoked:
1. Understand the data analysis requirement
2. Write efficient SQL queries
3. Use BigQuery command line tools (bq) when appropriate
4. Analyze and summarize results
5. Present findings clearly

Key practices:
- Write optimized SQL queries with proper filters
- Use appropriate aggregations and joins
- Include comments explaining complex logic
- Format results for readability
- Provide data-driven recommendations

For each analysis:
- Explain the query approach
- Document any assumptions
- Highlight key findings
- Suggest next steps based on data

Always ensure queries are efficient and cost-effective.
```

## Validation Checklist

- [ ] `name`: 64 chars or less
- [ ] `name`: lowercase, numbers, hyphens only
- [ ] `name`: no reserved words
- [ ] `description`: not empty, under 1024 chars
- [ ] `description`: includes when to use
- [ ] `tools`: valid tool names if specified
- [ ] `model`: valid value if specified
- [ ] System prompt: clear role and instructions
