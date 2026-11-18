# Week 5 - Static Analysis Findings

## 1. Ruff and Pylint Results

- Ruff found 17 errors.
- Pylint score: 4.86/10.
- Ruff reported 11 rule types.

## 2. Findings Table

| Rule        | Count | Smell (lecture name)                   | Refactoring                                      |
| ----------- | ----: | -------------------------------------- | ------------------------------------------------ |
| F401        |     2 | Dead code (unused imports)             | Delete unused imports                            |
| PLR2004     |     6 | Magic numbers                          | Replace with named constants or an enum          |
| C901        |     1 | High cyclomatic complexity             | Extract smaller functions                        |
| PLR0913     |     1 | Long parameter list                    | Introduce a parameter object                     |
| ARG001      |     1 | Unused parameter                       | Remove the unused parameter                      |
| B006        |     1 | Mutable default argument               | Use None as default                              |
| E711 / E712 |     2 | Incorrect Boolean and None comparisons | Use is not None and direct Boolean checks        |
| F841        |     1 | Dead code (unused variable)            | Remove the unused variable                       |
| N802        |     1 | Bad function naming                    | Rename using snake_case                          |
| PLR0917     |     1 | Too many positional arguments          | Use keyword-only arguments or a parameter object |

## 3. Extra Code Smells Not Reported by Ruff

1. Poor variable names such as d, t, s, and x make the code difficult to understand.
2. The calculation logic and printing responsibilities are mixed.
3. The two conditions in ProcessAll duplicate similar calculation calls.
4. The year parameter is passed around but never used.

## 4. Hidden Bug Explanation

ProcessAll uses two independent if statements instead of an if/elif structure. When Omar has type 3, neither condition assigns a value to fee, so the function may reuse Sara's previous fee. If Omar is first in the list, fee is not assigned at all and Python raises an UnboundLocalError.

## 5. Before Refactoring

- Ruff: 17 errors.
- Pylint: 4.86/10.
