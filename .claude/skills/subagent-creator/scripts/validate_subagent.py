#!/usr/bin/env python3
"""
Validates a Claude Code subagent.

Checks subagent .md file for required YAML frontmatter fields and rule compliance.

Usage:
    python validate_subagent.py <subagent_path>

Example:
    python validate_subagent.py ".claude/agents/code-reviewer.md"
"""

import argparse
import json
import re
import sys
from pathlib import Path


def validate_subagent(subagent_path: str) -> dict:
    """Validate a subagent file and return results."""
    result = {
        "valid": True,
        "errors": [],
        "warnings": [],
        "info": {}
    }

    subagent_file = Path(subagent_path)

    # Check file exists
    if not subagent_file.exists():
        result["valid"] = False
        result["errors"].append(f"Subagent file not found: {subagent_file}")
        return result

    # Check file extension
    if subagent_file.suffix != ".md":
        result["valid"] = False
        result["errors"].append("Subagent file must have .md extension.")
        return result

    # Read file content
    try:
        content = subagent_file.read_text(encoding="utf-8")
    except Exception as e:
        result["valid"] = False
        result["errors"].append(f"Failed to read subagent file: {e}")
        return result

    # Parse YAML frontmatter
    frontmatter_match = re.match(r"^---\s*\n([\s\S]*?)\n---", content)
    if not frontmatter_match:
        result["valid"] = False
        result["errors"].append("YAML frontmatter missing or invalid format.")
        return result

    frontmatter = frontmatter_match.group(1)
    body = re.sub(r"^---\s*\n[\s\S]*?\n---\s*\n?", "", content)

    # Extract and validate name field
    name_match = re.search(r"name:\s*(.+)", frontmatter)
    if name_match:
        name = name_match.group(1).strip()
        result["info"]["name"] = name

        # Lowercase and hyphens only check
        if not re.match(r"^[a-z0-9-]+$", name):
            result["valid"] = False
            result["errors"].append("name contains invalid characters. Only lowercase, numbers, and hyphens allowed.")

        # Reserved words check
        if re.search(r"anthropic|claude", name, re.IGNORECASE):
            result["valid"] = False
            result["errors"].append("name contains reserved word (anthropic or claude).")

        # Check filename matches name
        expected_filename = f"{name}.md"
        if subagent_file.name != expected_filename:
            result["warnings"].append(
                f"Filename '{subagent_file.name}' does not match name field. "
                f"Expected: '{expected_filename}'"
            )
    else:
        result["valid"] = False
        result["errors"].append("name field is missing.")

    # Extract and validate description field
    desc_match = re.search(r"description:\s*(.+)", frontmatter)
    if desc_match:
        description = desc_match.group(1).strip()
        result["info"]["description"] = description

        # Empty check
        if not description:
            result["valid"] = False
            result["errors"].append("description is empty.")

        # Proactive usage check
        if "proactiv" in description.lower():
            result["info"]["proactive"] = True
        else:
            result["info"]["proactive"] = False
            result["warnings"].append(
                "description does not contain 'proactively'. "
                "Add 'Use proactively' for auto-invocation."
            )
    else:
        result["valid"] = False
        result["errors"].append("description field is missing.")

    # Extract optional tools field
    tools_match = re.search(r"tools:\s*(.+)", frontmatter)
    if tools_match:
        tools = tools_match.group(1).strip()
        result["info"]["tools"] = tools

        # Validate tool names
        valid_tools = {
            "Read", "Edit", "Write", "Glob", "Grep", "Bash",
            "Task", "WebFetch", "WebSearch", "TodoWrite",
            "AskUserQuestion", "NotebookEdit"
        }
        tool_list = [t.strip() for t in tools.split(",")]
        for tool in tool_list:
            if tool and tool not in valid_tools:
                result["warnings"].append(f"Unknown tool: '{tool}'")

    # Extract optional model field
    model_match = re.search(r"model:\s*(.+)", frontmatter)
    if model_match:
        model = model_match.group(1).strip()
        result["info"]["model"] = model

        valid_models = {"sonnet", "opus", "haiku", "inherit"}
        if model not in valid_models:
            result["valid"] = False
            result["errors"].append(
                f"Invalid model: '{model}'. "
                f"Must be one of: {', '.join(valid_models)}"
            )

    # Extract optional permissionMode field
    perm_match = re.search(r"permissionMode:\s*(.+)", frontmatter)
    if perm_match:
        perm_mode = perm_match.group(1).strip()
        result["info"]["permissionMode"] = perm_mode

        valid_modes = {"default", "acceptEdits", "bypassPermissions", "plan", "ignore"}
        if perm_mode not in valid_modes:
            result["valid"] = False
            result["errors"].append(
                f"Invalid permissionMode: '{perm_mode}'. "
                f"Must be one of: {', '.join(valid_modes)}"
            )

    # Extract optional skills field
    skills_match = re.search(r"skills:\s*(.+)", frontmatter)
    if skills_match:
        skills = skills_match.group(1).strip()
        result["info"]["skills"] = skills

    # Check body content
    if not body.strip():
        result["valid"] = False
        result["errors"].append("System prompt (body) is empty.")
    else:
        # Estimate body tokens (approx 4 chars = 1 token)
        estimated_tokens = len(body) // 4
        result["info"]["estimatedBodyTokens"] = estimated_tokens

        if estimated_tokens > 5000:
            result["warnings"].append(
                f"Body may exceed 5000 tokens (estimated: {estimated_tokens}). "
                "Consider simplifying the system prompt."
            )

        # Check for recommended sections
        has_role = bool(re.search(r"you are|your role|as a", body, re.IGNORECASE))
        has_workflow = bool(re.search(r"when invoked|workflow|process|steps", body, re.IGNORECASE))

        if not has_role:
            result["warnings"].append(
                "System prompt may be missing role definition. "
                "Consider starting with 'You are...'."
            )

        if not has_workflow:
            result["warnings"].append(
                "System prompt may be missing workflow/process section. "
                "Consider adding 'When invoked:' with clear steps."
            )

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Validate a Claude Code subagent"
    )
    parser.add_argument(
        "subagent_path",
        help="Path to subagent file (.md)"
    )

    args = parser.parse_args()

    result = validate_subagent(args.subagent_path)
    print(json.dumps(result, indent=2, ensure_ascii=False))

    sys.exit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
