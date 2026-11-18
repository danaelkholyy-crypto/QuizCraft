
# Week 5 - After Refactoring

## 1. Before and After Comparison

| Metric | Before Refactoring | After Refactoring |
|---|---|---|
| Ruff | 17 errors | 0 errors |
| Pylint | 4.86/10 | 9.71/10 |
| Tests | 10 Grades tests | 19 tests passed |
| Mutable default argument | Present | Removed |
| Function complexity | High | Reduced |
| Code duplication | Present | Reduced |
| Hidden bug | Present | Fixed |

## 2. Refactoring Improvements

- Replaced magic numbers with named constants.
- Removed the mutable default argument.
- Improved function and variable naming.
- Separated fee calculation from reporting.
- Fixed the hidden bug in ProcessAll.
- Added tests for different student types and fee calculations.

## 3. Test Results

- Total tests: 19
- Passed: 19
- Failed: 0

## 4. Static Analysis Results

- Ruff: All checks passed.
- Pylint: 9.71/10.

## 5. Pair Programming Reflection

### Student 1
I learned how to write tests before implementation and use them to guide refactoring.

### Student 2
I learned how to identify code smells using static analysis tools and improve code quality through pair programming.
