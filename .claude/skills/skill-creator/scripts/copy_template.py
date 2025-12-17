#!/usr/bin/env python3
"""
Copies SKILL.md templates to target skill directory.

Creates both English and Korean versions with proper directory structure.

Usage:
    python copy_template.py <target_skill_path>

Example:
    python copy_template.py ".claude/skills/my-new-skill"
"""

import argparse
import json
import shutil
import sys
from pathlib import Path


def copy_templates(target_path: str) -> dict:
    """Copy skill templates to target directory."""
    result = {
        "success": True,
        "created": [],
        "errors": []
    }

    # Get script directory to find templates
    script_dir = Path(__file__).parent.parent
    templates_dir = script_dir / "templates"

    target_dir = Path(target_path)
    ko_dir = target_dir / "ko-kr"

    # Check template exists
    template = templates_dir / "SKILL.md.txt"

    if not template.exists():
        result["success"] = False
        result["errors"].append(f"Template not found: {template}")
        return result

    # Create directories
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        result["created"].append(str(target_dir))
    except Exception as e:
        result["success"] = False
        result["errors"].append(f"Failed to create target directory: {e}")
        return result

    try:
        ko_dir.mkdir(parents=True, exist_ok=True)
        result["created"].append(str(ko_dir))
    except Exception as e:
        result["success"] = False
        result["errors"].append(f"Failed to create ko-kr directory: {e}")
        return result

    # Copy template to English location
    en_target = target_dir / "SKILL.md"
    try:
        shutil.copy2(template, en_target)
        result["created"].append(str(en_target))
    except Exception as e:
        result["success"] = False
        result["errors"].append(f"Failed to copy English template: {e}")

    # Copy template to Korean location
    ko_target = ko_dir / "_SKILL.md"
    try:
        shutil.copy2(template, ko_target)
        result["created"].append(str(ko_target))
    except Exception as e:
        result["success"] = False
        result["errors"].append(f"Failed to copy Korean template: {e}")

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Copy SKILL.md templates to target skill directory"
    )
    parser.add_argument(
        "target_path",
        help="Path to target skill directory"
    )

    args = parser.parse_args()

    result = copy_templates(args.target_path)
    print(json.dumps(result, indent=2, ensure_ascii=False))

    sys.exit(0 if result["success"] else 1)


if __name__ == "__main__":
    main()
