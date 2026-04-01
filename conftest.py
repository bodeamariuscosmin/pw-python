from pathlib import Path

import pytest
from playwright.sync_api import Page

from pages.todo_page import TodoPage


@pytest.fixture
def todo_page(page: Page) -> TodoPage:
    """Provide a TodoPage instance already navigated to the app."""
    todo = TodoPage(page)
    todo.navigate()
    return todo


@pytest.fixture(autouse=True)
def screenshot_on_failure(request: pytest.FixtureRequest, page: Page):
    """Capture screenshot on test failure."""
    yield
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        test_name = request.node.name
        screenshot_dir = Path("reports/screenshots")
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(screenshot_dir / f"{test_name}.png"), full_page=True)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Store test result on the request node for fixture access."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
