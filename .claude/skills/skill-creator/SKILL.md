---
name: skill-creator
description: Create new Claude Code skills with proper SKILL.md structure, validation, and optional Python scripts. Use when user wants to create a new skill, automate a workflow, build a custom capability, or extend Claude's functionality.
---

# Skill Creator

A tool for creating Claude Code skills.

## Workflow

### Step 1: Analyze Request

Identify from user's skill request:
- **What it does**: Core functionality
- **When to use**: Trigger conditions/scenarios

### Step 2: Gather Information

Ask questions if request is insufficient. Always offer "fill in automatically" option.

**Required:**
- Skill name (lowercase, numbers, hyphens only)
- Core functionality description
- Usage scenarios

**Optional:**
- Additional documentation needs
- Script requirements
- Special requirements

### Step 3: Create SKILL.md (Template Strategy)

**Use template copy strategy to save output tokens:**

1. Copy templates using script:
```bash
python .claude/skills/skill-creator/scripts/copy_template.py ".claude/skills/{skill-name}"
```

2. Edit English `SKILL.md` first:
   - `{{SKILL_NAME}}` → actual skill name
   - `{{SKILL_DESCRIPTION}}` → English description
   - `{{SKILL_TITLE}}` → skill title
   - `{{SKILL_INTRODUCTION}}` → introduction text
   - `{{SKILL_INSTRUCTIONS}}` → step-by-step instructions
   - `{{SKILL_EXAMPLES}}` → usage examples

3. Then create Korean version `ko-kr/_SKILL.md`:
   - Same placeholders, but content in Korean
   - `{{SKILL_DESCRIPTION}}` must be in Korean

4. Add `allowed-tools` field if needed (after description line)

**Required rules (see [REFERENCE.md](REFERENCE.md)):**
- `name`: max 64 chars, lowercase/numbers/hyphens only
- `description`: max 1024 chars, include function + when to use
- Body: under 5k tokens recommended
- Reserved words forbidden: "anthropic", "claude"
- No XML tags

**Consider allowed-tools:**
- Analyze the skill request and identify tools needed during execution
- Add `allowed-tools` field for read-only or restricted skills
- Examples: `Read, Grep, Glob` for analysis, `Read, Edit, Write, Glob` for modifications

**Bilingual notes:**
- English: `SKILL.md` in root, Korean: `ko-kr/_SKILL.md`
- Korean `description` must be in Korean
- `scripts/` folder is shared (not duplicated)

### Step 4: Consider Scripts

Consider Python scripts for:
- Repetitive file processing
- External tool invocation
- Complex data transformation
- Validation/verification

Store scripts in `scripts/` directory.

### Step 5: Summary & Feedback

Summarize the created skill:
- Skill name and purpose
- Generated file list
- Key features/instructions
- Usage examples

Request feedback and apply changes.

### Step 6: Complete

End skill creation if no feedback.

## Output Locations

- **Project**: `.claude/skills/{skill-name}/`
- **Personal**: `~/.claude/skills/{skill-name}/`

## Directory Structure Template

```
{skill-name}/
├── SKILL.md              # Required: English (primary)
├── [REFERENCE.md]        # Optional: English reference docs
├── [ADVANCED.md]         # Optional: advanced usage
├── ko-kr/                # Korean translations (use _ prefix)
│   ├── _SKILL.md         # Required: Korean version
│   └── [_REFERENCE.md]   # Optional: Korean reference docs
├── scripts/              # Shared utility scripts
│   └── [script].py
└── templates/            # SKILL.md templates (skill-creator only)
    └── SKILL.md.txt      # Template file
```

## Validation

Validate with `scripts/validate_skill.py` after creation:

```bash
python scripts/validate_skill.py ".claude/skills/{skill-name}"
```

## Examples

### Example 1: Simple Request

**User**: "Create a skill to help write Git commit messages"

**Response**: Confirming skill info:
- Name: `git-commit-helper`
- Function: Git commit message writing assistance
- When to use: During git commit, when summarizing changes

Any additional info needed? (I can fill in automatically if not)

### Example 2: Detailed Request

**User**: "A skill that parses API responses and converts to TypeScript types. Auto-generate types when JSON response is pasted"

**Response**: Sufficient info. Creating as follows:
- Name: `json-to-typescript`
- Function: Convert JSON to TypeScript types/interfaces
- Script: `convert.py` (JSON parsing and type generation)
