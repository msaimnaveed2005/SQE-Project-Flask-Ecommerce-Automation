# SQE Project — Flask-Ecommerce Test Automation

[![Tests on main](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/actions/workflows/tests.yml/badge.svg?branch=main&event=push)](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/actions/workflows/tests.yml)

This repository is based on the [Frost-Codes Flask-Ecommerce project](https://github.com/Frost-Codes/Flask-Ecommerce) (a Flask and SQLite storefront supporting user registration, login, product search, shopping cart management, order history, and an admin dashboard).

Our SQE project adds an automated **pytest** and **Selenium WebDriver** test suite to verify the application without modifying core business workflows. Specifically, it adds:
- Isolated test configuration and synthetic seed data fixtures (`tests/conftest.py`, `tests/fixtures/`).
- Unit tests for password hashing and signup form validation (`tests/unit/`).
- Integration checks for Flask app setup and database initialization (`tests/integration/`).
- End-to-end Selenium browser tests structured with the Page Object Model (`tests/pages/`, `tests/ui/`).
- Automated CI execution via GitHub Actions ([`.github/workflows/tests.yml`](.github/workflows/tests.yml)).

## Prerequisites

- **Python 3.11**
- **Google Chrome** (used by Selenium WebDriver for UI tests)

## Setup from a Fresh Clone

Run the following PowerShell commands from a terminal to clone the repository, create a Python 3.11 virtual environment, and install dependencies:

```powershell
git clone https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation.git
cd SQE-Project-Flask-Ecommerce-Automation
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

## Running the Application Manually

To start the Flask application for manual exploration, run:

```powershell
.\.venv\Scripts\python.exe main.py
```

Open **http://127.0.0.1:5000** in your browser to interact with the storefront. Press `Ctrl+C` in the terminal to stop the server.

> **Note:** `main.py` is only for manual exploration. Do **not** leave it running for automated tests—the Selenium test fixture starts and stops its own isolated Flask server on a free loopback port against a temporary SQLite database.

## Running the Test Suites

Use the same virtual environment interpreter to run individual suites or the complete test suite from the repository root:

```powershell
# Unit tests (no browser required)
.\.venv\Scripts\python.exe -m pytest tests/unit

# Integration tests
.\.venv\Scripts\python.exe -m pytest tests/integration

# Selenium UI tests (starts its own live server and headless Chrome)
.\.venv\Scripts\python.exe -m pytest tests/ui

# Full test suite
.\.venv\Scripts\python.exe -m pytest
```

## Test Framework Architecture

```text
tests/
├── conftest.py                  # Shared app, seeded_products, and seeded_customer fixtures
├── fixtures/
│   └── ui.py                    # live_server and headless Chrome browser fixture implementations
├── pages/                       # Page Object Model (POM) classes and reusable UI components
│   ├── account_menu.py          # AccountMenu (navbar profile dropdown & Log Out link)
│   ├── cart_page.py             # CartPage (cart rows, AJAX +/- quantity, totals, empty state)
│   ├── login_page.py            # LoginPage (/login form, submit, validation & alerts)
│   ├── product_page.py          # ProductPage (storefront product cards, price, stock, Add link)
│   ├── register_page.py         # RegisterPage (/sign-up form, submit, alerts)
│   └── search_page.py           # SearchPage (navbar search input, results, empty state)
├── unit/                        # Fast, isolated logic tests (no live server or browser)
│   ├── test_customer_password.py
│   └── test_signup_form.py
├── integration/                 # Flask app & database integration checks
│   └── test_app_setup.py
└── ui/                          # End-to-end Selenium browser tests + UI fixture registration
    ├── conftest.py              # Exposes live_server and browser fixtures for tests/ui/
    ├── test_cart.py
    ├── test_login.py
    ├── test_products.py
    ├── test_registration.py
    └── test_search.py
```

### How Fixtures and Page Objects Work Together (Login Example)

In [`tests/ui/test_login.py`](tests/ui/test_login.py), `test_valid_login_shows_logout_in_account_menu` demonstrates how the framework separates setup, page interactions, and assertions:

1. **Temporary SQLite & Seed Data (`app`, `seeded_customer`):** The `app` fixture in [`tests/conftest.py`](tests/conftest.py) passes `SQLALCHEMY_DATABASE_URI` pointing to `tmp_path / "test.sqlite3"` into `create_app()` and creates the schema with `db.create_all()`. Then `seeded_customer` inserts a synthetic customer (`shopper@example.test` / `sqe-test-password`, `id=2`) into that isolated database.
2. **Isolated Live Server (`live_server`):** Registered in [`tests/ui/conftest.py`](tests/ui/conftest.py) from [`tests/fixtures/ui.py`](tests/fixtures/ui.py), `live_server` starts Flask in a background Werkzeug thread on `127.0.0.1` using an OS-assigned free port (`0`) and yields the base URL.
3. **Headless Browser (`browser`):** `browser` launches a fresh headless Chrome session (`--headless=new`, `--window-size=1280,800`) for the single test.
4. **Page Object Interactions (`LoginPage`, `AccountMenu`):** The test creates `LoginPage(browser, live_server)`, calls `open()` and `login(email, password)` to fill `#email` and `#password` and click `#submit`. After signing in, it uses `AccountMenu(browser)` to open `#profileDropdown` and read the visible `a[href="/logout"]` text.
5. **Visible Assertions:** The test itself only asserts observable outcomes: `browser.current_url == f"{live_server}/"` and `account_menu.get_logout_text() == "Log Out"`.

### Reliability and Cleanup Design

- **Temporary SQLite isolation:** Every test runs against its own temporary `test.sqlite3` file under pytest's `tmp_path` rather than `instance/database.sqlite3`, preventing data leakage between tests.
- **Explicit waits:** Page Objects use `WebDriverWait(browser, timeout=5)` with Selenium `expected_conditions` (visibility, clickability, URL changes, and `staleness_of` on row removal) or explicit text-change waits after AJAX cart updates, avoiding arbitrary sleeps.
- **Guaranteed fixture cleanup:** `try ... finally` blocks ensure teardown runs even after a failure: `browser` calls `driver.quit()`, `live_server` calls `server.shutdown()` and `thread.join()`, and `app` calls `db.session.remove()` and `db.engine.dispose()`.

### Extending the Suite with a New Workflow

To add a new browser workflow (for example, opening the customer profile page):

1. Create a Page Object in `tests/pages/` (or extend an existing component such as `AccountMenu`) that encapsulates locators and `WebDriverWait` interactions:
   ```python
   # tests/pages/profile_page.py
   from selenium.webdriver.common.by import By
   from selenium.webdriver.support import expected_conditions as EC
   from selenium.webdriver.support.ui import WebDriverWait

   class ProfilePage:
       HEADING = (By.TAG_NAME, "h1")

       def __init__(self, browser, live_server):
           self.browser = browser
           self.live_server = live_server
           self.wait = WebDriverWait(browser, timeout=5)

       def get_heading_text(self):
           return self.wait.until(EC.visibility_of_element_located(self.HEADING)).text.strip()
   ```
2. Add a test file in `tests/ui/` that reuses `browser`, `live_server`, and `seeded_customer` (or `seeded_products`), then assert visible page outcomes.

## Implemented Test Coverage and Scope

- **Unit tests (`tests/unit/` — 11 cases):**
  - `Customer` password hashing, `verify_password()` positive/negative checks, and write-only `password` property guard (`tests/unit/test_customer_password.py`).
  - `SignUpForm` validation for valid data, missing required fields, username minimum-length boundary (`1` vs `2` characters), and password minimum-length boundaries (`5` vs `6` characters) (`tests/unit/test_signup_form.py`).
- **Integration tests (`tests/integration/` — 2 cases):**
  - Flash-sale product filtering on `/` and verification of seeded customer credentials (`tests/integration/test_app_setup.py`).
- **Selenium UI tests (`tests/ui/` — 13 cases):**
  - **Login:** Valid sign-in revealing `Log Out` in `AccountMenu`, invalid password alert, and required-password validation (`test_login.py`).
  - **Registration:** Valid signup redirecting to `/login` with confirmation alert, and duplicate-email error handling (`test_registration.py`).
  - **Products:** Flash-sale card visibility on `/` plus price (`Ksh ...`) and stock (`... Items Left`) rendering (`test_products.py`).
  - **Search:** Case-insensitive partial matching and unmatched-query empty state (`test_search.py`).
  - **Cart:** Adding a product (`quantity == "1"`), AJAX quantity `+` / `-` updates recalculating subtotal and total (including the Ksh 200 delivery fee), removing the last item to reveal `"Your Cart is Empty"`, and updating the navigation cart badge (`test_cart.py`).
- **Scope note:** End-to-end payment and checkout (`/place-order`) remain outside the automated suite because the original application uses placeholder IntaSend API credentials and a placeholder phone number.

## Continuous Integration

The workflow in [`.github/workflows/tests.yml`](.github/workflows/tests.yml) runs automatically on every `push` and `pull_request` (`on: [push, pull_request]`), including post-merge pushes to `main`.

- **Job details:** The **`Run pytest suite`** job runs on `ubuntu-24.04` with Python `3.11`, installs `requirements-dev.txt`, and executes `python -m pytest -v` across unit, integration, and headless Chrome UI tests.
- **Viewing results:** Open the **Actions** tab on GitHub, select a workflow run, and open the **`Run pytest suite`** job to inspect step logs and test results.
- **Status badge:** The **`Tests on main`** badge at the top of this README reflects push workflow runs on `main` (`branch=main&event=push`) and links to the full workflow run history.

## Final Testing Report

See [`docs/FINAL_TEST_REPORT.md`](docs/FINAL_TEST_REPORT.md) for the complete clean-clone test results, class test-data coverage examples, local and CI evidence screenshots, representative PRs, and the submission checklist.
