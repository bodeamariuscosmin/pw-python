# TodoMVC Playwright Tests

Automated end-to-end tests for [TodoMVC](https://demo.playwright.dev/todomvc/#/) using Python, Playwright, and AI-assisted development with Claude Code.

## Architecture

```
PythonPlaywright/
├── CLAUDE.md                  # AI project memory (conventions, commands)
├── requirement.md             # Functional requirements (source of truth)
├── conftest.py                # Shared fixtures + screenshot-on-failure
├── pytest.ini                 # Config: markers, base URL, test paths
├── pyproject.toml             # Ruff linter/formatter config
├── requirements.txt           # Python dependencies
├── pages/
│   └── todo_page.py           # TodoPage object (all locators + interactions)
├── tests/
│   ├── test_todo.py           # Core tests (add, complete, delete, filter)
│   └── test_todo_advanced.py  # Advanced tests (edit, count, clear, toggle all, parameterized)
├── .claude/
│   ├── settings.local.json    # Permissions + auto-lint hooks
│   └── commands/              # Custom slash commands (/add-test, /review-tests, etc.)
├── .github/
│   └── workflows/tests.yml   # CI: lint → test (3 browsers) → smoke
├── docs/
│   └── AI_WORKFLOW.md         # AI-assisted development process guide
└── reports/                   # Test reports, screenshots (gitignored)
```

## Prerequisites

- Python 3.10+
- Node.js (for Playwright browsers)

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

## Run Tests

```bash
# All tests
pytest

# By marker
pytest -m smoke
pytest -m regression
pytest -m critical

# With visible browser
pytest --headed --slowmo 500

# Specific test
pytest -k "test_edit_todo_text"

# Generate HTML report
pytest --html=reports/report.html --self-contained-html

# With failure tracing
pytest --tracing retain-on-failure --screenshot on --video retain-on-failure
```

## Claude Code Integration

This project is configured for AI-assisted development with [Claude Code](https://claude.ai/code):

### Custom Commands

| Command | Description |
|---------|-------------|
| `/add-test "description"` | Generate a new test from plain English |
| `/review-tests` | Audit suite for gaps, quality, flakiness |
| `/generate-page-object "page"` | Scaffold a Page Object class |
| `/run-tests [options]` | Run tests with AI failure analysis |
| `/add-coverage` | Find and fill coverage gaps |

### Auto-Quality Hooks

Every Python file edited by Claude is automatically linted and formatted with `ruff` via a `PostToolUse` hook.

### Key Files for AI Context

- `CLAUDE.md` — project conventions (read automatically each session)
- `requirement.md` — functional requirements (consulted before test changes)

See [docs/AI_WORKFLOW.md](docs/AI_WORKFLOW.md) for the full AI-assisted development process.

## CI/CD

GitHub Actions pipeline runs on push/PR to `main`:

1. **Lint** — `ruff check` + `ruff format --check`
2. **Test** — Full suite across Chromium, Firefox, WebKit (with screenshots, video, traces on failure)
3. **Smoke** — Fast Chromium-only smoke gate

Test artifacts (reports, screenshots, traces) are uploaded and retained for 30 days.

## Test Markers

| Marker | Purpose |
|--------|---------|
| `smoke` | Quick sanity checks for critical paths |
| `regression` | Full regression suite |
| `critical` | Business-critical functionality |
| `slow` | Tests that take longer to execute |

## Code Quality

```bash
# Lint
ruff check .

# Format
ruff format .
```
