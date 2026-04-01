# Project: TodoMVC Playwright Test Automation

## Tech Stack
- Python 3.9+, pytest 8.3, playwright 1.49, pytest-playwright 0.6
- Virtual env at .venv/, activate with: source .venv/bin/activate
- Install deps: .venv/bin/pip install -r requirements.txt
- Install browser: .venv/bin/playwright install chromium

## Run Commands
- All tests: .venv/bin/pytest -v
- Smoke only: .venv/bin/pytest -v -m smoke
- Regression: .venv/bin/pytest -v -m regression
- Headed mode: .venv/bin/pytest -v --headed --slowmo 500
- HTML report: .venv/bin/pytest -v --html=reports/report.html --self-contained-html
- Specific test: .venv/bin/pytest -v -k "test_name"
- With tracing: .venv/bin/pytest -v --tracing retain-on-failure

## Architecture
- Page Object Model: all page objects in pages/ directory
- Tests in tests/ directory, grouped by feature in classes
- Shared fixtures in conftest.py
- App under test: https://demo.playwright.dev/todomvc/#/
- Requirements documented in requirement.md (always consult before changing tests)

## Conventions
- Page objects: one class per page, filename matches class (e.g., todo_page.py -> TodoPage)
- Page objects store locators as instance attributes in __init__
- Locator strategies: prefer get_by_role, get_by_placeholder, get_by_text, filter(has_text=) over CSS/XPath
- Action methods return None, query methods return typed values (list[str], int, etc.)
- Tests: file named test_<feature>.py, classes named Test<Feature>
- Test methods: test_<action>_<expected_result>
- Each test receives page object via fixture, not raw page
- Fixtures in conftest.py navigate to the page before returning
- Type hints on all function signatures
- No sleep() calls — use Playwright auto-waiting

## Markers
- @pytest.mark.smoke — quick sanity tests for critical paths
- @pytest.mark.regression — full regression suite
- @pytest.mark.critical — business-critical functionality
- @pytest.mark.slow — tests that take longer to execute

## Code Quality
- Linting: .venv/bin/ruff check .
- Formatting: .venv/bin/ruff format .
- All code must pass ruff before commit
- Config in pyproject.toml

## File Structure
```
pages/           - Page Object classes
tests/           - Test files
conftest.py      - Shared pytest fixtures
pytest.ini       - pytest configuration
requirements.txt - Python dependencies
requirement.md   - Functional requirements (source of truth for tests)
reports/         - Test reports (gitignored)
.github/         - CI/CD workflows
.claude/         - Claude Code configuration
docs/            - Process documentation
```
