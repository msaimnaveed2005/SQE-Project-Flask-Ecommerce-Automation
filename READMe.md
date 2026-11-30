# SQE Project — Flask-Ecommerce Test Automation

[![Tests on main](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/actions/workflows/tests.yml/badge.svg?branch=main&event=push)](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/actions/workflows/tests.yml)

This repository is based on the [Frost-Codes Flask-Ecommerce project](https://github.com/Frost-Codes/Flask-Ecommerce) (a Flask and SQLite storefront supporting user registration, login, product search, shopping cart management, order history, and an admin dashboard).

Our SQE project adds an automated **pytest** and **Selenium WebDriver** test suite to verify the application without modifying core business workflows. Specifically, it adds:
- Isolated test configuration and synthetic seed data fixtures (`tests/conftest.py`, `tests/fixtures/`).
- Unit tests for password hashing and signup form validation (`tests/unit/`).
- Integration checks for Flask app setup and database initialization (`tests/integration/`).
- End-to-end Selenium browser tests structured with the Page Object Model (`tests/pages/`, `tests/ui/`).
- Automated CI execution via GitHub Actions (`.github/workflows/tests.yml`).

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

## Continuous integration

GitHub Actions runs the unit, integration, and Selenium tests on pushes and pull requests. Merging a pull request triggers a fresh run on `main`. The badge tracks push runs on `main` and links to the workflow history. Open a run and select **Run pytest suite** to see which tests passed or failed.

To run the same checks locally, use Python 3.11 and Chrome:

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -v
```
