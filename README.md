# PR Title Validator

A simple GitHub Action that validates Pull Request titles against Conventional Commits standards.

## Features

- ✅ Validates PR titles against [Conventional Commits](https://www.conventionalcommits.org/)
- 🔧 Simple JSON configuration
- 💬 Auto-comments on PRs when validation fails
- 🚀 Zero dependencies (pure Python)

## Quick Start

### 1. Add the workflow

Create `.github/workflows/pr-title-validator.yml`:

### 2. Add configuration (optional)

Create `.pr-title-validator.json` in your repository root:

```json
{
  "types": ["feat", "fix", "docs", "refactor", "test", "chore"],
  "requireScope": false
}
```

If no configuration file is provided, sensible defaults will be used.

## Configuration Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `types` | array | `["feat", "fix", "docs", ...]` | Allowed commit types |
| `requireScope` | boolean | `false` | Require scope in parentheses |

That's it! Simple and focused.

## Examples

### Valid PR Titles

```
✅ feat: add user authentication
✅ fix: resolve memory leak in data processing
✅ docs: update API documentation
✅ feat(api): add new endpoint for user profiles
✅ fix(ui)!: breaking change in button component
✅ chore: update dependencies
```

### Invalid PR Titles

```
❌ Update README                    → Missing type
❌ feat add feature                 → Missing colon
❌ fix:                             → Missing description
❌ feature: add something           → Invalid type
```

### Commit Types

Standard Conventional Commits types:

- `feat` - New feature
- `fix` - Bug fix
- `docs` - Documentation changes
- `style` - Code style changes (formatting, etc)
- `refactor` - Code refactoring
- `perf` - Performance improvements
- `test` - Adding or updating tests
- `build` - Build system changes
- `ci` - CI/CD changes
- `chore` - Other changes
- `revert` - Revert a previous commit

## How It Works

1. **Trigger**: Action runs when PR is opened, edited, synchronized, or reopened
2. **Validation**: Python script validates title against Conventional Commits format
3. **Feedback**: If validation fails:
   - Check fails (blocks merging if required)
   - Comment posted on PR with guidance
4. **Auto-retry**: Check runs automatically when PR title is updated

## Configuration File Locations

The action searches for configuration in this order:

1. Path specified in `CONFIG_PATH` environment variable
2. `.pr-title-validator.json` in repository root
3. `.github/.pr-title-validator.json`
4. Default configuration