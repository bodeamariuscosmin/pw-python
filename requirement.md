# TodoMVC Test Automation - Requirements

## Application Under Test

- **App**: TodoMVC (a demo todo list management application)
- **URL**: `https://demo.playwright.dev/todomvc/#/`
- **Tech Stack**: Web-based single-page application

---

## Functional Requirements

### FR-1: Add Todo

- Users can add a new todo by typing text in the input field ("What needs to be done?") and pressing Enter.
- The new todo appears in the todo list.
- Todos support English text, non-English/Unicode text (e.g., Cyrillic), and numeric content.
- Todos support special characters.

### FR-2: Complete Todo

- Users can mark a todo as completed by clicking its checkbox.
- Completed todos are visually distinguished (strikethrough styling).
- Completed todos appear under the "Completed" filter view.

### FR-3: Delete Todo

- Users can delete a todo by hovering over it and clicking the destroy (X) button.
- Deleted todos are removed from all views (All, Active, Completed).

### FR-4: Filter Todos

- Three filter views are available: **All**, **Active**, **Completed**.
- **All**: Shows every todo regardless of status.
- **Active**: Shows only todos that have not been completed.
- **Completed**: Shows only todos that have been marked as completed.

### FR-5: Edit Todo

- Users can double-click a todo to enter edit mode.
- Editing the text and pressing Enter saves the change.
- The updated text replaces the original in the list.

### FR-6: Todo Count

- A counter displays the number of remaining (active) items (e.g., "2 items left").
- The count updates when todos are added, completed, or deleted.

### FR-7: Clear Completed

- A "Clear completed" button removes all completed todos at once.
- Active todos remain unaffected.

### FR-8: Toggle All

- A "toggle all" checkbox marks all todos as completed.
- Clicking it again marks all todos as active.

---

## Test Coverage

### Core Tests (`tests/test_todo.py`)

#### Add Todo Tests (`TestAddTodo`) — `@smoke`

| Test | Validates | Markers |
|------|-----------|---------|
| `test_add_todo_english` | Adding a todo with English text | smoke |
| `test_add_todo_non_english` | Adding a todo with Unicode/Cyrillic text | smoke, regression |
| `test_add_todo_with_numbers` | Adding a todo with numeric content | smoke, regression |

#### Todo Action Tests (`TestTodoActions`) — `@smoke`

| Test | Validates | Markers |
|------|-----------|---------|
| `test_complete_todo_appears_in_completed_view` | Completed todo shows in Completed filter | smoke, critical |
| `test_delete_todo_removed_from_all_views` | Deleted todo gone from all views | smoke, critical |

#### Filter Tests (`TestFilters`) — `@regression`

| Test | Validates | Markers |
|------|-----------|---------|
| `test_active_filter_shows_only_active` | Active filter excludes completed todos | regression |
| `test_completed_filter_shows_only_completed` | Completed filter excludes active todos | regression |

### Advanced Tests (`tests/test_todo_advanced.py`)

#### Parameterized Add Tests (`TestAddTodoParameterized`) — `@regression`

| Test | Validates | Markers |
|------|-----------|---------|
| `test_add_various_todos` (parameterized) | Special chars, numbers, meta text | regression |

#### Todo Count Tests (`TestTodoCount`) — `@smoke`

| Test | Validates | Markers |
|------|-----------|---------|
| `test_item_count_updates_on_add` | Count increases on add | smoke |
| `test_item_count_updates_on_complete` | Count decreases on complete | smoke, critical |

#### Edit Todo Tests (`TestEditTodo`) — `@regression`

| Test | Validates | Markers |
|------|-----------|---------|
| `test_edit_todo_text` | Double-click edit updates todo text | regression |

#### Clear Completed Tests (`TestClearCompleted`) — `@regression`

| Test | Validates | Markers |
|------|-----------|---------|
| `test_clear_completed_removes_done_todos` | Clear completed removes only done items | regression |

#### Toggle All Tests (`TestToggleAll`) — `@regression`

| Test | Validates | Markers |
|------|-----------|---------|
| `test_toggle_all_completes_everything` | Toggle all marks all as completed | regression |
| `test_toggle_all_uncompletes_everything` | Toggle all again marks all as active | regression |

---

## Architecture

- **Pattern**: Page Object Model (POM)
- **Page Object**: `TodoPage` (`pages/todo_page.py`) — encapsulates all locators and interactions
- **Fixtures**: `todo_page` fixture in `conftest.py` provides a pre-navigated page instance
- **Config**: `pytest.ini` sets test path, base URL, markers, and default options
- **Reporting**: `pytest-html` for HTML reports, screenshot capture on failure
- **CI/CD**: GitHub Actions — lint, test across 3 browsers, smoke gate

## Dependencies

- `pytest` — test framework
- `pytest-playwright` — browser automation plugin (provides `page` fixture)
- `playwright` — browser automation library (Chromium, Firefox, WebKit)
- `pytest-html` — HTML test report generation
- `ruff` — linting and formatting
