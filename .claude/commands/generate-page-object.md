# Generate Page Object

Generate a Page Object for the page or component described: $ARGUMENTS

1. Read `CLAUDE.md` for conventions
2. Read existing page objects in `pages/` for patterns (especially `todo_page.py`)
3. If a URL is provided, fetch and inspect the page structure
4. Generate the page object class:
   - File: `pages/<name>_page.py`
   - Class: `<Name>Page`
   - Store locators as instance attributes in `__init__`
   - Prefer `get_by_role`, `get_by_text`, `get_by_placeholder`, `get_by_label` over CSS/XPath
   - Action methods return `None`, query methods return typed values
   - Add type hints on all methods
   - Include a `navigate()` method with the URL
   - Include a class-level `URL` constant
5. Create a corresponding fixture in `conftest.py`
6. Update `requirement.md` if this represents new functionality
7. Show the generated code and suggest tests that should be written
