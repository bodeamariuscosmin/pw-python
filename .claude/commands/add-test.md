# Add Test

Given the test description: $ARGUMENTS

1. Read `CLAUDE.md` for project conventions
2. Read `requirement.md` for functional requirements
3. Read existing tests in `tests/` to understand patterns
4. Read relevant page object(s) in `pages/` for available methods
5. If the page object needs new methods to support this test, add them following existing patterns
6. Create or append the test to the appropriate test file:
   - Class-based organization: `Test<Feature>`
   - Use the `todo_page` fixture (or create a new fixture if needed)
   - Add appropriate pytest markers (`@pytest.mark.smoke`, `@pytest.mark.regression`, `@pytest.mark.critical`)
   - Include type hints on all signatures
   - Use descriptive names: `test_<action>_<expected_result>`
7. Run the test: `.venv/bin/pytest -v -k "<new_test_name>" 2>&1`
8. If it fails, diagnose and fix
9. Show the final result and what was added
