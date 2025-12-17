#!/usr/bin/env python3
"""
Copies subagent template to target location.

Creates a new subagent file with proper structure.

Usage:
    python copy_template.py <target_path>

Example:
    python copy_template.py ".claude/agents/my-agent.md"
"""

import argparse
import json
import shutil
import sys
from pathlib import Path


def copy_template(target_path: str) -> dict:
    """Copy subagent template to target location."""
    result = {
        "success": True,
        "created": [],
        "errors": []
    }

    # Get script directory to find templates
    script_dir = Path(__file__).parent.parent
    templates_dir = script_dir / "templates"

    target_file = Path(target_path)

    # Ensure target has .md extension
    if target_file.suffix != ".md":
        target_file = target_file.with_suffix(".md")

    # Check template exists
    template = templates_dir / "subagent.md.txt"

    if not template.exists():
        result["success"] = False
        result["errors"].append(f"Template not found: {template}")
        return result

    # Create parent directory if needed
    try:
        target_file.parent.mkdir(parents=True, exist_ok=True)
        if str(target_file.parent) not in result["created"]:
            result["created"].append(str(target_file.parent))
    except Exception as e:
        result["success"] = False
        result["errors"].append(f"Failed to create directory: {e}")
        return result

    # Check if target already exists
    if target_file.exists():
        result["success"] = False
        result["errors"].append(f"Target file already exists: {target_file}")
        return result

    # Copy template
    try:
        shutil.copy2(template, target_file)
        result["created"].append(str(target_file))
    except Exception as e:
        result["success"] = False
        result["errors"].append(f"Failed to copy template: {e}")

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Copy subagent template to target location"
    )
    parser.add_argument(
        "target_path",
        help="Path to target subagent file (e.g., .claude/agents/my-agent.md)"
    )

    args = parser.parse_args()

    result = copy_template(args.target_path)
    print(json.dumps(result, indent=2, ensure_ascii=False))

    sys.exit(0 if result["success"] else 1)


if __name__ == "__main__":
    main()
