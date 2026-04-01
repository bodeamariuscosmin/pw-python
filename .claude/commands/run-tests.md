# Run Tests

Run the test suite with the specified options: $ARGUMENTS

Determine what to run based on the arguments:
- No arguments: `.venv/bin/pytest 2>&1`
- "smoke": `.venv/bin/pytest -m smoke 2>&1`
- "regression": `.venv/bin/pytest -m regression 2>&1`
- A test name: `.venv/bin/pytest -k "$ARGUMENTS" 2>&1`
- "headed": `.venv/bin/pytest --headed --slowmo 500 2>&1`
- "report": `.venv/bin/pytest --html=reports/report.html --self-contained-html 2>&1`

After the run:
1. Summarize pass/fail counts
2. For any failures, read the failing test code and diagnose the issue
3. Suggest fixes for failures
4. Report total execution time
