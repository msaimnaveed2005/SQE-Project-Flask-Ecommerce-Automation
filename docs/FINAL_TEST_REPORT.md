# Final Testing Report — Flask-Ecommerce SQE Project

## 1. Executive Summary

This report summarizes the automated test suite, clean-clone verification, GitHub Actions CI evidence, team collaboration history, and submission readiness for the **Flask-Ecommerce** SQE automation project ([SQE-Project-Flask-Ecommerce-Automation](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation)), based on [Frost-Codes/Flask-Ecommerce](https://github.com/Frost-Codes/Flask-Ecommerce).

- **Verified branch & commit (clean clone):** `docs/final-report` at `4c1a06aa97a860b841ec964de0e497e41a09636d` (`4c1a06a`)
- **Local clean-clone environment:** Windows, **Python 3.11.9**, Google Chrome, `requirements-dev.txt` (`pytest==9.2.0`, `selenium==4.16.0`)
- **CI environment:** GitHub Actions (`ubuntu-24.04`, **Python 3.11**, headless Chrome via [`.github/workflows/tests.yml`](../.github/workflows/tests.yml))
- **Result summary:** **26 / 26** automated tests passed (`11` unit, `2` integration, `13` Selenium UI)

---

## 2. Test Scope and Clean-Clone Results

All four documented `pytest` commands were executed from a fresh local clone of `docs/final-report` (`4c1a06a`) using a new Python `3.11.9` virtual environment and pinned `requirements-dev.txt` dependencies:

| Suite | Command | Passed | Failed | Warnings | Duration |
| --- | --- | ---: | ---: | ---: | ---: |
| Unit (`tests/unit/`) | `.\.venv\Scripts\python.exe -m pytest tests/unit` | 11 | 0 | 2 | 1.40s |
| Integration (`tests/integration/`) | `.\.venv\Scripts\python.exe -m pytest tests/integration` | 2 | 0 | 2 | 0.84s |
| Selenium UI (`tests/ui/`) | `.\.venv\Scripts\python.exe -m pytest tests/ui` | 13 | 0 | 88 | 134.93s |
| **Full suite (`tests/`)** | **`.\.venv\Scripts\python.exe -m pytest`** | **26** | **0** | **88** | **126.94s** |

### Warnings Observed on the Full Run (`88 warnings`)

All `88` warnings in the full run are non-fatal deprecation notices originating from pinned third-party libraries and inherited Flask-SQLAlchemy query calls (zero test failures):

1. **`DeprecationWarning` (`2` warnings):** `flask_wtf/recaptcha/widgets.py:2` imports deprecated `flask.Markup` instead of `markupsafe.Markup` (`Flask==2.3.2` / `Flask-WTF==1.1.1`).
2. **SQLAlchemy 2.0 `LegacyAPIWarning` (`86` warnings):** Inherited `Query.get()` calls (deprecated in favor of `Session.get()`):
   - `website/__init__.py:35` (`Customer.query.get(int(id))` in `load_user`): `79` warnings (`74` during `tests/ui/test_cart.py`, `5` during `tests/ui/test_login.py`).
   - `website/views.py:27`, `:72`, `:97`, `:122` (`Product.query.get(...)` and `Cart.query.get(...)` across add-to-cart, plus, minus, and remove routes): `7` warnings (`4 + 1 + 1 + 1`).

### Coverage Breakdown & Test Data Categories

| Category | Test File & Case | Input / Scenario | Expected & Observed Outcome |
| --- | --- | --- | --- |
| **Normal data** | `tests/unit/test_signup_form.py` (`test_signup_form_valid_data_passes_validation`) | `email="synthetic_user@example.com"`, `username="validuser"`, `password1="secret123"`, `password2="secret123"` | `form.validate()` returns `True` with `form.errors == {}`. Also verified end-to-end via valid login (`test_valid_login_shows_logout_in_account_menu`) and case-insensitive search `"PhOnE"` (`test_search_returns_only_matching_products`). |
| **Missing data** | `tests/unit/test_signup_form.py` (`test_signup_form_empty_data_fails_validation`) | Empty `MultiDict()` submitted to `SignUpForm` | `form.validate()` returns `False` and reports errors on all 4 required fields (`{"email", "username", "password1", "password2"}`). In UI, `test_login_requires_password` leaves password empty, stays on `/login`, focuses `password`, and shows browser validation. |
| **Erroneous data** | `tests/ui/test_login.py` (`test_invalid_login_shows_error_and_stays_on_login`) | Seeded email `shopper@example.test` with wrong password `"incorrect-test-password"` | Displays `"Incorrect Email or Password"` alert and keeps user on `/login`. Similarly, `test_registration_with_existing_email_shows_error` rejects duplicate email with `"Account Not Created!!, Email already exists"`. |
| **Boundary values** | `tests/unit/test_signup_form.py` (`test_signup_form_username_minimum_length_boundary`, `test_signup_form_password_minimum_length_boundary`) | Username lengths `1` (`"a"`) vs `2` (`"ab"`); password lengths `5` (`"abc12"`) vs `6` (`"abc123"`) for `password1` and `password2` | Length below minimum (`1` char username, `5` char password) fails validation on that specific field; exact minimum length (`2` char username, `6` char password) passes. |

### Out-of-Scope Limitation (Checkout / Payment)

- **End-to-end checkout and payment (`/place-order`) were excluded from automated testing** because the inherited application in `website/views.py` invokes IntaSend M-Pesa STK Push with placeholder API credentials and a placeholder phone number (`FEATURE_ANALYSIS.md`, `IMPLEMENTATION_PLAN.md`).
- Static category sidebar links and dedicated single-product detail pages are also absent in the original application and remain outside the automation scope.

---

## 3. Test Execution Evidence

### Local Clean-Clone Execution (Windows, Python `3.11.9`, commit `4c1a06a`)

The screenshot below captures the clean-clone run of `.\.venv\Scripts\python.exe -m pytest`, showing `Python 3.11.9`, `collected 26 items`, all unit/integration/Selenium UI test files passing, and `26 passed, 88 warnings` (`128.89s` in the captured terminal session):

![Local clean-clone pytest results on Windows Python 3.11.9](evidence/local-pytest-results.png)

### GitHub Actions CI Evidence (`main` post-merge run)

The screenshot below shows the **`Run pytest suite`** job passing in `56s` on `ubuntu-24.04` with `Python 3.11` for `main` merge commit `08cb82de29d8842f6d9611fcb80e0d8523117a9c`:

![GitHub Actions Run pytest suite passing on main](evidence/ci-main-actions.png)

### Verified GitHub Actions Runs by Trigger

| Trigger (`tests.yml`) | Branch / Target | Commit Tested | Outcome | Run Link |
| --- | --- | --- | --- | --- |
| **`push`** (branch push) | `ci/github-actions` | `c201157` | `success` | [Run `46401415127`](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/actions/runs/46401415127) |
| **`pull_request`** (PR check) | `ci/github-actions` → `main` (PR #19) | `c201157` | `success` | [Run `46402050859`](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/actions/runs/46402050859) |
| **`push` to `main`** (post-merge) | `main` (merge of PR #17) | `08cb82d` | `success` | [Run `46405189186`](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/actions/runs/46405189186) ([Job `141801606263`](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/actions/runs/46405189186/job/141801606263)) |

---

## 4. Team Collaboration and Representative PRs

Both teammates collaborated through assigned GitHub Issues (#1–#10), feature branches, and pull requests into `main`:

| Contributor | Issue | Pull Request | Summary of Contribution | Merge Commit |
| --- | --- | --- | --- | --- |
| **Saim** (`msaimnaveed2005`) | [#7 — Develop Cart and Checkout UI Tests](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/issues/7) | [PR #17 — `saims(iss#7): Add cart UI tests`](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/pull/17) | Added `tests/ui/test_cart.py` and updated `CartPage` covering add-to-cart, +/- AJAX quantity & total recalculation (with Ksh 200 delivery fee), item removal empty state, and cart navbar badge. | `08cb82d` |
| **Ahmed** (`Muhammad-Ahmed-Naeem`) | [#8 — Create Unit Tests for Business Logic](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/issues/8) | [PR #18 — `ahmed(iss#8): Add business logic unit tests`](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/pull/18) | Added `tests/unit/test_customer_password.py` and `tests/unit/test_signup_form.py` covering password hashing/verification, write-only password guard, required fields, and username/password length boundaries. | `db7fc5b` |
| **Saim** (`msaimnaveed2005`) | [#9 — Configure GitHub Actions CI Pipeline](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/issues/9) | [PR #19 — `Ci/GitHub actions`](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/pull/19) | Added [`.github/workflows/tests.yml`](../.github/workflows/tests.yml) (`push` and `pull_request` triggers, Python 3.11, `pytest -v`), CI documentation, and the `Tests on main` badge. | `79ed149` |
| **Ahmed** (`Muhammad-Ahmed-Naeem`) | [#10 — Prepare Documentation and Final Testing Report](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/issues/10) | `docs/final-report` → `main` *(Pending review by Saim)* | Updated `READMe.md` with setup, test execution, POM/fixture architecture, and CI guide; added `docs/evidence/` screenshots and this final report. | *Pending merge* |

Earlier foundational issues (#1 Setup, #2 Feature Analysis, #3 Pytest Framework, #4 Page Objects, #5 Login & Registration UI Tests, #6 Product & Search UI Tests) were likewise completed and merged onto `main`.

---

## 5. Submission Checklist

- [x] Clean-clone setup (`py -3.11 -m venv .venv`, `requirements-dev.txt`) and full test suite (`26 passed`) verified on Windows (`Python 3.11.9`, commit `4c1a06a`).
- [x] Project documentation ([`READMe.md`](../READMe.md)) and final testing report (`docs/FINAL_TEST_REPORT.md`) completed with repository organization and scope notes.
- [x] Local and CI test evidence screenshots captured and committed under `docs/evidence/` (`local-pytest-results.png` and `ci-main-actions.png`).
- [ ] Issue #10 documentation PR (`docs/final-report` → `main`) reviewed and approved by Saim.
- [ ] Final post-merge GitHub Actions CI run on `main` verified as passing after merging the documentation PR.
- [ ] Final `main` commit hash and post-merge Actions run URL recorded for final submission.
- [ ] **Instructor repository access & visibility confirmed (Action for Saim):** `SQE Project.pdf` contains conflicting wording—*Project Scope* on page 1 refers to a **public** repository, whereas *Before Starting*, *Git Repository Management*, *Deliverables*, and *Tools Used* specify a **private** repository. The GitHub repository is currently **`public`**. Saim should confirm the required visibility with the instructor and, if switched to private, ensure the instructor has collaborator access.
