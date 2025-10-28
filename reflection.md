# Reflection – Static Code Analysis Lab

## 1️⃣ Which issues were easiest and hardest to fix?
The easiest issue to fix was the mutable default argument (`logs=[]`), which only required changing it to `None`.  
The hardest was removing and refactoring the unsafe `eval()` usage because it affected how the main function executed.  
Fixing the logging format and replacing f-strings with lazy `%` formatting also required careful attention to maintain readability.

---

## 2️⃣ Did the static analysis tools report any false positives?
Yes, some minor warnings such as "too few public methods" (which are irrelevant for simple scripts) could be considered false positives.  
However, most other issues like file handling, naming, and exception handling were valid and useful.

---

## 3️⃣ How would you integrate static analysis tools into your workflow?
I would integrate **Pylint**, **Bandit**, and **Flake8** into a **GitHub Actions CI pipeline**.  
Each time code is pushed or a pull request is created, these tools would automatically run to enforce code quality and security standards.  
I’d also use pre-commit hooks locally so errors are caught before pushing.

---

## 4️⃣ What improvements did you observe?
After applying the fixes:
- The code became more readable and professional.
- Security was improved (no unsafe `eval`, proper file handling).
- Style matched PEP8, and all logs are handled cleanly.
- The Pylint score improved from **4.6/10 → 10.0/10**.
- Static analysis made the project more maintainable and error-free.
