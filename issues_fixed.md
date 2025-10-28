# Issues Fixed

| Issue Type | Line(s) | Description | Fix Implemented | Tool |
|-------------|----------|--------------|------------------|------|
| Mutable default argument | 9 | `logs=[]` reused across calls | Changed to `logs=None` | Pylint |
| Broad exception | 19 | Used bare `except:` | Replaced with specific exceptions | Bandit, Pylint |
| Insecure eval() | 59 | Dangerous code execution | Removed `eval()` | Bandit |
| File handling | 26, 32 | No context manager used | Added `with open()` | Pylint |
| Encoding missing | 26, 32 | File opened without encoding | Added `encoding="utf-8"` | Pylint |
| Logging unused | Global | Logging imported but unused | Added proper logging setup | Flake8 |
| Function naming | Multiple | Not in `snake_case` | Renamed all | Pylint |
| Missing docstrings | All | None of the functions documented | Added docstrings | Pylint |
| String formatting | 12 | Used `%` formatting | Replaced with f-strings | Pylint |