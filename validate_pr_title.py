#!/usr/bin/env python3

import os
import re
import sys
import json
from typing import Tuple, Optional, Dict, Any
from pathlib import Path


DEFAULT_CONFIG = {
    "enabled": True,
    "types": [
        "feat", "fix", "docs", "style", "refactor",
        "perf", "test", "build", "ci", "chore", "revert"
    ],
    "requireScope": False
}


def load_config(config_path: Optional[str] = None) -> Dict[str, Any]:
    config = DEFAULT_CONFIG.copy()
    possible_paths = [
        config_path,
        ".pr-title-validator.json",
        ".github/.pr-title-validator.json",
    ]

    for path in possible_paths:
        if path and Path(path).exists():
            try:
                with open(path, 'r') as f:
                    user_config = json.load(f)
                    config.update(user_config)
                    print(f"📄 Loaded configuration from: {path}")
                    return config
            except (json.JSONDecodeError, IOError) as e:
                print(f"⚠️  Warning: Failed to load config from {path}: {e}")
                continue

    print("📄 Using default configuration")
    return config


def validate_pr_title(title: str, config: Dict[str, Any]) -> Tuple[bool, Optional[str]]:
    """
    Validate PR title against Conventional Commits format.

    Expected format: <type>[optional scope]: <description>
    Example: feat(api): add user authentication

    Args:
        title: The PR title to validate
        config: Configuration dictionary

    Returns:
        Tuple of (is_valid, error_message)
    """
    if not title or not title.strip():
        return False, "PR title cannot be empty"

    title = title.strip()

    # Get config values
    allowed_types = config.get("types", DEFAULT_CONFIG["types"])
    require_scope = config.get("requireScope", False)

    # Build regex pattern for Conventional Commits
    type_pattern = '|'.join(allowed_types)
    scope_pattern = r'\([a-z0-9\-]+\)' if require_scope else r'(\([a-z0-9\-]+\))?'
    pattern = f'^({type_pattern}){scope_pattern}!?:\\s+.+$'

    if not re.match(pattern, title, re.IGNORECASE):
        error = ["PR title does not follow Conventional Commits format."]
        error.append("\n\nExpected format: <type>")
        error.append("(scope)" if require_scope else "[optional scope]")
        error.append(": <description>")
        error.append(f"\n\nAllowed types: {', '.join(allowed_types)}")
        error.append("\n\nExamples:")
        error.append(f"\n  - {allowed_types[0]}: add user authentication")
        error.append(f"\n  - {allowed_types[1]}(api): resolve null pointer exception")
        error.append(f"\n  - {allowed_types[0]}!: breaking change in API")

        return False, ''.join(error)

    # Validate type
    type_match = re.match(r'^([a-z]+)', title, re.IGNORECASE)
    if type_match:
        commit_type = type_match.group(1).lower()
        if commit_type not in [t.lower() for t in allowed_types]:
            return False, f"Invalid commit type '{commit_type}'. Allowed types: {', '.join(allowed_types)}"

    # Validate description exists
    colon_index = title.find(':')
    if colon_index != -1:
        description = title[colon_index + 1:].strip()
        if not description:
            return False, "Description is required after colon"

    return True, None


def main():
    pr_title = os.environ.get('PR_TITLE', '')
    config_path = os.environ.get('CONFIG_PATH', None)

    if not pr_title:
        print("❌ Error: PR_TITLE environment variable is not set")
        sys.exit(1)

    config = load_config(config_path)

    if not config.get("enabled", True):
        print("ℹ️  PR title validation is disabled")
        sys.exit(0)

    print(f"\nValidating PR title: '{pr_title}'")
    print("-" * 60)

    is_valid, error_message = validate_pr_title(pr_title, config)

    if is_valid:
        print("\n✅ PR title is valid!")
        print("The title follows Conventional Commits standards.")
        sys.exit(0)
    else:
        print("\n❌ PR title validation failed!")
        print(f"\n{error_message}")
        sys.exit(1)


if __name__ == "__main__":
    main()