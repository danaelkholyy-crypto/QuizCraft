# Lab 6: Smells in legacy_invoice.py (Task C1)

| # | Line(s) | Smell | Why it is a problem | How `invoice.py` fixes it |
|---|---|---|---|---|
| 1 | 5-10 | Long `if/elif` chain on `kind` | A new type of student means editing this function every time | One policy class per type, picked from the `POLICIES` dict |
| 2 | 6, 8, 10, 12 | Magic numbers 1200, 0.5, 2000, 5000 | The reader cannot tell what they mean, and 1200 is repeated | Named constants: `FEE_PER_HOUR`, `RATE`, `SERVICE_FEE` |
| 3 | 9-12 | International rule split in two places (the rate inside the loop, the service fee after it) | One rule that lives in two places is easy to change by mistake | `InternationalPolicy.fee` holds both parts |
| 4 | 13-17 | One function calculates, builds the text, writes a file and prints | The total cannot be tested without creating a file | Only calculation and text stay in `make_invoice`, the writing is a separate class |
| 5 | 14 | File name and file access hard-coded inside the function | Tests write files into the working folder | `writer` parameter, so tests pass a `FakeWriter` |
| 6 | 14-16 | File opened and closed by hand, without `with` | The file stays open if `write` fails | `FileWriter` uses `with open(...)` |
| 7 | 17 | `print(text)` inside the logic | Hidden side effect, noisy tests | Removed |
| 8 | 3-4 | Loops over the dict keys and indexes it, single-letter name `h` | Harder to read | Uses `student.total_hours` |
| 9 | 5-10 | No `else`: an unknown `kind` silently gives a total of 0 | A wrong invoice with no error | `POLICIES[kind]` raises `KeyError` for an unknown kind |
| 10 | 13 | Text built with `+` and `str()` | Harder to read and easy to get wrong | f-string |

## Task C2: SiblingPolicy

`SiblingPolicy` was added to `invoice.py` and registered in `POLICIES` as `"sibling"`. `make_invoice` was not changed at all, which is the point of the policy classes. The discount is the constant `SIBLING_DISCOUNT = 0.10`.

The TDD cycle for it is in the git log: a failing test first (Red), the smallest code that passes (Green), then the magic numbers replaced by constants (Refactor).
