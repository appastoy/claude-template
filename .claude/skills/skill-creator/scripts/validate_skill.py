#!/usr/bin/env python3
"""
Validates a Claude Code skill.

Checks SKILL.md file for required fields and rule compliance.

Usage:
    python validate_skill.py <skill_path>

Example:
    python validate_skill.py ".claude/skills/my-skill"
"""

import argparse
import json
import re
import sys
from pathlib import Path


def validate_skill(skill_path: str) -> dict:
    """Validate a skill directory and return results."""
    result = {
        "valid": True,
        "errors": [],
        "warnings": [],
        "info": {}
    }

    skill_dir = Path(skill_path)
    skill_file = skill_dir / "SKILL.md"

    # Check SKILL.md exists
    if not skill_file.exists():
        result["valid"] = False
        result["errors"].append(f"SKILL.md file not found: {skill_file}")
        return result

    # Read file content
    try:
        content = skill_file.read_text(encoding="utf-8")
    except Exception as e:
        result["valid"] = False
        result["errors"].append(f"Failed to read SKILL.md: {e}")
        return result

    # Parse YAML frontmatter
    frontmatter_match = re.match(r"^---\s*\n([\s\S]*?)\n---", content)
    if not frontmatter_match:
        result["valid"] = False
        result["errors"].append("YAML frontmatter missing or invalid format.")
        return result

    frontmatter = frontmatter_match.group(1)
    body = re.sub(r"^---\s*\n[\s\S]*?\n---\s*\n", "", content)

    # Extract and validate name field
    name_match = re.search(r"name:\s*(.+)", frontmatter)
    if name_match:
        name = name_match.group(1).strip()
        result["info"]["name"] = name

        # Length check
        if len(name) > 64:
            result["valid"] = False
            result["errors"].append(f"name exceeds 64 characters: {len(name)} chars")

        # Allowed characters check
        if not re.match(r"^[a-z0-9-]+$", name):
            result["valid"] = False
            result["errors"].append("name contains invalid characters. Only lowercase, numbers, and hyphens allowed.")

        # Reserved words check
        if re.search(r"anthropic|claude", name, re.IGNORECASE):
            result["valid"] = False
            result["errors"].append("name contains reserved word (anthropic or claude).")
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

        # Length check
        if len(description) > 1024:
            result["valid"] = False
            result["errors"].append(f"description exceeds 1024 characters: {len(description)} chars")

        # Usage context check
        if not re.search(r"use when|when", description, re.IGNORECASE):
            result["warnings"].append("description does not specify when to use (missing 'Use when...').")
    else:
        result["valid"] = False
        result["errors"].append("description field is missing.")

    # Extract allowed-tools field (optional)
    tools_match = re.search(r"allowed-tools:\s*(.+)", frontmatter)
    if tools_match:
        allowed_tools = tools_match.group(1).strip()
        result["info"]["allowedTools"] = allowed_tools

    # XML tag check in frontmatter
    if re.search(r"<[^>]+>", frontmatter):
        result["valid"] = False
        result["errors"].append("frontmatter contains XML tags.")

    # Estimate body tokens (approx 4 chars = 1 token)
    estimated_tokens = len(body) // 4
    result["info"]["estimatedBodyTokens"] = estimated_tokens

    if estimated_tokens > 5000:
        result["warnings"].append(
            f"Body may exceed 5000 tokens (estimated: {estimated_tokens}). "
            "Consider splitting into separate files."
        )

    # Check additional files
    additional_files = [
        f.name for f in skill_dir.glob("*.md")
        if f.name != "SKILL.md"
    ]
    result["info"]["additionalFiles"] = additional_files

    # Check scripts
    scripts_dir = skill_dir / "scripts"
    if scripts_dir.exists():
        scripts = [f.name for f in scripts_dir.glob("*.py")]
        result["info"]["scripts"] = scripts

    # Check Korean version (ko-kr/_SKILL.md)
    ko_skill_file = skill_dir / "ko-kr" / "_SKILL.md"
    if ko_skill_file.exists():
        result["info"]["koreanVersion"] = True

        # Validate Korean version
        try:
            ko_content = ko_skill_file.read_text(encoding="utf-8")
            ko_frontmatter_match = re.match(r"^---\s*\n([\s\S]*?)\n---", ko_content)

            if ko_frontmatter_match:
                ko_frontmatter = ko_frontmatter_match.group(1)
                ko_desc_match = re.search(r"description:\s*(.+)", ko_frontmatter)

                if ko_desc_match:
                    ko_description = ko_desc_match.group(1).strip()
                    result["info"]["koreanDescription"] = ko_description

                    # Check if Korean description contains Korean characters
                    if not re.search(r"[\uac00-\ud7af]", ko_description):
                        result["warnings"].append(
                            "Korean version's description may not be in Korean."
                        )
        except Exception as e:
            result["warnings"].append(f"Failed to validate Korean version: {e}")
    else:
        result["warnings"].append(
            "Korean version not found (ko-kr/_SKILL.md). "
            "Consider adding for bilingual support."
        )

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Validate a Claude Code skill"
    )
    parser.add_argument(
        "skill_path",
        help="Path to skill directory (folder containing SKILL.md)"
    )

    args = parser.parse_args()

    result = validate_skill(args.skill_path)
    print(json.dumps(result, indent=2, ensure_ascii=False))

    sys.exit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
