# Issues Found (Before Fixing)

| Issue Type | Line(s) | Description | Detected By | Severity |
|-------------|----------|--------------|--------------|-----------|
| Mutable default argument | 9 | Function `addItem()` uses `logs=[]` which is shared across calls | Pylint | Medium |
| Broad exception | 19 | Used bare `except:` that hides all errors | Bandit, Flake8, Pylint | High |
| Insecure eval() usage | 59 | Uses `eval()` to execute code dynamically (security risk) | Bandit, Pylint | High |
| Unclosed file handles | 26, 32 | Uses `open()` without `with` context manager | Pylint | Medium |
| Unspecified encoding | 26, 32 | Missing `encoding="utf-8"` in file open | Pylint | Low |
| Global variable usage | 27 | Uses `global stock_data`; bad design practice | Pylint | Low |
| Unused import | 2 | `logging` imported but never used | Pylint, Flake8 | Low |
| Missing docstrings | Multiple | Functions lack docstrings | Pylint | Low |
| Wrong naming style | Multiple | Function names not in `snake_case` | Pylint, Flake8 | Low |
| Poor string formatting | 12 | Uses `%` instead of f-string | Pylint | Low |
| PEP8 formatting | Multiple | Missing blank lines and final newline | Flake8 | Low |
