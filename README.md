# Automated Software Testing

Weekly class practicals for **192-211 Automated Software Testing** at the International College, Siam University. The exercises are written in Python and tested with [pytest](https://docs.pytest.org/).

## Contents

| Folder | Lecture | Topics |
|---|---|---|
| [`week1`](weekly-class-practical/week1) | Lab 1: Testing Fundamentals | First tests, assertions, `pytest.raises`, Roman numeral converter |
| [`week2`](weekly-class-practical/week2) | Lab 2: Writing Effective Test Cases | AAA pattern, independent tests, boundary values, positive and negative tests |
| [`week3`](weekly-class-practical/week3) | Lab 3: Assertions and Test Organization | Collections, `pytest.approx`, test classes |
| [`week4`](weekly-class-practical/week4) | Lab 3 (continued) and Lab 4: Fixtures and Test Data | Markers, skip and xfail, `pytest.ini`, fixtures, scope, `conftest.py`, factories |
| [`week6/param-lab`](weekly-class-practical/week6/param-lab) | Lab 5: Parameterized and Data-Driven Testing | `parametrize`, custom IDs, tests from JSON and CSV files |
| [`week7/mock_test`](weekly-class-practical/week7/mock_test) | Lab 6: Mocking and Test Doubles | `Mock`, `patch`, checking calls, `side_effect` |
| [`week8/coverage_lab`](weekly-class-practical/week8/coverage_lab) | Lab 7: Code Coverage and Quality Metrics | `pytest-cov`, line and branch coverage, `.coveragerc` |

## Setup

You need Python 3. These commands are for Windows PowerShell:

```powershell
git clone https://github.com/ArsturoAKP/Automated-Software-Testing.git
cd Automated-Software-Testing
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install pytest pytest-cov
```

On macOS or Linux, activate with `source venv/bin/activate` instead.

## Running the tests

Run pytest from inside each lab folder, because some tests open data files in the current folder:

```powershell
cd weekly-class-practical\week6\param-lab
python -m pytest -v
```

For week 4, leave out `test_strict.py`:

```powershell
cd weekly-class-practical\week4
python -m pytest --ignore=test_strict.py
```

For a coverage report in week 8:

```powershell
cd weekly-class-practical\week8\coverage_lab
python -m pytest --cov=shipping test_shipping_complete.py
```

Each `cd` command above starts from the main `Automated-Software-Testing` folder.

## Results that look like failures

Some exercises show a skip, an expected failure or an error on purpose:

- **`week4/test_strict.py`** uses a marker that is not registered, to show that `--strict-markers` catches it.
- **`week4/test_skips.py`** and **`week4/test_xfail.py`** show skipped, xfailed and xpassed tests.
- **`week6/param-lab/test_param_marks.py`** has one known bug marked as xfail.
- **`week8/coverage_lab/test_misleading.py`** passes without checking any result, to show that coverage does not prove a test is good.