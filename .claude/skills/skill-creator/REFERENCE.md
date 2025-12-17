# Skill Writing Reference

## Required Field Rules

### name Field
- **Max length**: 64 characters
- **Allowed characters**: lowercase, numbers, hyphens (`-`) only
- **Forbidden**:
  - No XML tags
  - No reserved words: `anthropic`, `claude`
  - No uppercase, underscores, spaces

**Valid examples:**
- `git-commit-helper`
- `json-parser`
- `api-docs-generator`

**Invalid examples:**
- `Git_Commit_Helper` (uppercase, underscores)
- `claude-helper` (reserved word)
- `my skill` (space)

### description Field
- **Max length**: 1024 characters
- **Must include**:
  1. What the skill does (What)
  2. When to use it (When)
- **Forbidden**: No XML tags

**Good example:**
```
Extract text and tables from PDF files, fill forms, merge documents.
Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
```

**Bad example:**
```
PDF processing tool
```
(Missing when to use)

### allowed-tools Field (Optional)
- **Purpose**: Restrict which tools the skill can use
- **Format**: Comma-separated list of tool names
- **Available tools**: Read, Grep, Glob, Edit, Write, Bash, etc.

**When specified:**
- Only listed tools can be used without additional permission requests
- Provides sandboxed execution environment

**When not specified:**
- Standard permission model applies
- Tools request permissions as needed

**Example:**
```yaml
---
name: safe-file-reader
description: Read files without making changes. Use when you need read-only file access.
allowed-tools: Read, Grep, Glob
---
```

**Common use cases:**
- Read-only skills: `allowed-tools: Read, Grep, Glob`
- Code review skills: `allowed-tools: Read, Grep, Glob`
- File modification skills: `allowed-tools: Read, Edit, Write, Glob`

## Progressive Disclosure Structure

### Level 1: Metadata (~100 tokens)
- `name` and `description` from YAML frontmatter
- Always loaded → keep concise

### Level 2: Instructions (<5k tokens)
- SKILL.md body
- Loaded when skill triggers
- Core instructions only

### Level 3+: Resources (unlimited)
- Additional markdown files
- Scripts, templates
- Loaded only when needed

## SKILL.md Template

```yaml
---
name: {skill-name}
description: {function description}. Use when {usage context/conditions}.
---

# {Skill Name}

{Brief introduction}

## Instructions

{Step-by-step instructions}

## Examples

{Usage examples}
```

## Recommended File Structure

```
{skill-name}/
├── SKILL.md              # Required: English (under 5k tokens)
├── REFERENCE.md          # Optional: English API docs, detailed rules
├── ADVANCED.md           # Optional: advanced features
├── TROUBLESHOOTING.md    # Optional: troubleshooting
├── ko-kr/                # Korean translations folder (use _ prefix)
│   ├── _SKILL.md         # Required: Korean version (underscore prefix)
│   ├── _REFERENCE.md     # Optional: Korean reference docs
│   ├── _ADVANCED.md      # Optional: Korean advanced docs
│   └── _TROUBLESHOOTING.md # Optional: Korean troubleshooting
├── examples/             # Optional: example files
│   ├── basic.md
│   └── advanced.md
└── scripts/              # Shared utilities (not duplicated)
    └── {script}.py
```

## Bilingual File Rules

- **Primary**: English version in root folder
- **Korean**: Files in `ko-kr/` subfolder with underscore (`_`) prefix
  - Example: `SKILL.md` → `ko-kr/_SKILL.md`
  - The underscore prefix prevents duplicate search results when agents search for skills
- `scripts/` folder is shared, not duplicated
- Both versions must have identical structure
- YAML frontmatter:
  - `name`: stays in English (same value)
  - `description`: Korean version must be written in Korean
- Body content translated to respective language

## Script Usage Guide

### When Scripts Are Efficient
- Repetitive file processing (batch conversion, search)
- External CLI tool invocation
- Complex data transformation/parsing
- Validation/verification
- System info collection

### Script Writing Rules
- Use Python scripts (`.py`)
- Store in `scripts/` directory
- Define clear parameters with argparse
- Include error handling (try/except)
- Output in structured format (JSON recommended)

## Validation Checklist

- [ ] `name`: 64 chars or less
- [ ] `name`: lowercase/numbers/hyphens only
- [ ] `name`: no reserved words
- [ ] `description`: not empty
- [ ] `description`: 1024 chars or less
- [ ] `description`: includes function + when to use
- [ ] `allowed-tools`: (optional) valid tool names if specified
- [ ] SKILL.md body: under 5k tokens
- [ ] No XML tags
- [ ] File paths: use forward slashes (Unix style)
- [ ] Scripts: have execute permission (`chmod +x scripts/*.py`)
- [ ] Bilingual files: both `SKILL.md` and `ko-kr/_SKILL.md` exist
- [ ] Bilingual files: ko-kr files have underscore (`_`) prefix
- [ ] Bilingual files: Korean version's `description` is in Korean
- [ ] Bilingual files: identical structure in both versions
