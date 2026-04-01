# Review Tests

Review the test suite for quality and coverage. $ARGUMENTS

1. Read `requirement.md` for the full list of functional requirements
2. Read all test files in `tests/`
3. Read all page objects in `pages/`
4. Read `conftest.py` for fixtures
5. Analyze and report on:
   - **Coverage gaps**: What user flows are NOT tested? (e.g., edit todo, clear completed, toggle all, item count, persistence, empty state)
   - **Code quality**: Anti-patterns, missing type hints, hardcoded waits, duplicated setup
   - **Page object completeness**: Are all app interactions covered by methods?
   - **Assertion quality**: Are assertions specific enough? Any missing assertions?
   - **Marker usage**: Are all tests properly marked (smoke/regression/critical)?
   - **Flakiness risks**: Anything that might cause intermittent failures?
   - **Requirement alignment**: Do tests match what requirement.md specifies?
6. Provide a prioritized list of improvements with specific suggestions
7. Estimate effort for each: small / medium / large
