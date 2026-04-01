# Add Coverage

Analyze the application and add tests for uncovered functionality. $ARGUMENTS

1. Read `requirement.md` for the full list of functional requirements
2. Read all existing tests in `tests/` to map current coverage
3. Identify untested requirements and edge cases, such as:
   - Edit/rename a todo item (double-click to edit)
   - "Clear completed" button functionality
   - "Toggle all" checkbox
   - Item count display ("X items left")
   - Empty state (no todos)
   - Persistence after page reload (localStorage)
   - Multiple todo operations in sequence
   - Boundary cases (empty string, very long text, special characters)
4. For each gap, generate a test following project conventions from `CLAUDE.md`
5. Add any needed page object methods to the relevant page object in `pages/`
6. Run all new tests to verify they pass: `.venv/bin/pytest -v -k "<new_tests>" 2>&1`
7. Update `requirement.md` with any new functional requirements discovered
8. Report what was added and remaining gaps
