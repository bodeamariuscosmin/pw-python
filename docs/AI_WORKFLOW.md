# AI-Assisted Test Automation Workflow

This document describes the process of using Claude Code to accelerate Playwright test automation development.

---

## The Workflow

### 1. Requirements First

Before writing any test, we define requirements in `requirement.md`. Claude Code reads this file before every test change, ensuring tests always align with documented behavior.

```
You: "Add a requirement for editing todos"
Claude: Updates requirement.md with FR-5, then writes matching tests
```

### 2. Convention-Driven Development with CLAUDE.md

`CLAUDE.md` contains project conventions: naming patterns, architecture rules, marker strategy, and run commands. Every Claude Code session reads this automatically, so AI-generated code is always consistent with the team's standards.

**Key conventions enforced:**
- Page Object Model pattern
- Class-based test organization
- pytest markers (smoke/regression/critical)
- Type hints on all signatures
- Playwright best-practice locators (no CSS/XPath when avoidable)

### 3. Custom Slash Commands

Five purpose-built commands turn Claude into a specialized QA tool:

| Command | Use Case |
|---------|----------|
| `/add-test "description"` | Write a new test from a plain-English description |
| `/review-tests` | Audit the entire suite for gaps, quality issues, flakiness |
| `/generate-page-object "page"` | Scaffold a new Page Object from a page description |
| `/run-tests smoke` | Execute tests and get an AI-analyzed summary |
| `/add-coverage` | Find untested requirements and generate tests for them |

### 4. Automated Quality with Hooks

A `PostToolUse` hook runs `ruff` (lint + format) on every Python file Claude edits. Code quality is enforced automatically — no manual linting step, no CI surprises.

### 5. Test-Driven Iteration

The typical cycle:

```
1. /review-tests              → Claude finds gaps
2. /add-test "edit a todo"    → Claude writes the test + page object method
3. Tests auto-run via hook    → Immediate feedback
4. /run-tests report          → HTML report generated
5. git commit + push          → CI runs across 3 browsers
```

### 6. CI/CD Pipeline

GitHub Actions runs on every push and PR:

```
lint (ruff) → test (chromium + firefox + webkit) → smoke (fast gate)
```

Each browser run captures:
- HTML test report
- Screenshots on failure
- Video recording on failure
- Playwright trace on failure

All artifacts are uploaded and retained for 30 days.

---

## What This Means for Your Team

| Traditional Approach | AI-Assisted Approach |
|---------------------|---------------------|
| Manually write page objects by inspecting DOM | `/generate-page-object` creates them from description |
| Write tests from scratch, reference docs | `/add-test "description"` generates convention-compliant tests |
| Periodic manual test reviews | `/review-tests` gives instant quality audit |
| Coverage gaps found late in cycle | `/add-coverage` proactively fills gaps |
| Linting as separate CI step | Auto-lint on every edit via hooks |
| Test debugging requires reading logs | AI analyzes failures and suggests fixes |

---

## Getting Started

```bash
# Setup
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium

# Run with Claude Code
claude                        # Start Claude Code in the project
/run-tests                    # Run all tests
/review-tests                 # Audit the suite
/add-test "your description"  # Add a new test
/add-coverage                 # Fill coverage gaps
```

---

## Key Files

| File | Purpose |
|------|---------|
| `CLAUDE.md` | AI project memory — conventions and commands |
| `requirement.md` | Source of truth for what tests should cover |
| `.claude/commands/*.md` | Custom slash commands |
| `.claude/settings.local.json` | Permissions and auto-lint hooks |
| `.github/workflows/tests.yml` | CI/CD pipeline |
