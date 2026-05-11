# Automation Exercise UI Framework

Pytest + Playwright UI automation framework for [Automation Exercise](https://automationexercise.com), refreshed to cover Test Cases 1-26 with page objects, reusable workflows, Allure reporting, Python logging, and GitHub Actions CI.

## What was improved

- Added clean page-object coverage for checkout, payment, category, brand, review, invoice, and scroll scenarios.
- Reworked the pytest fixture layer to support environment config, screenshots on failure, downloads, and reusable browser setup.
- Added Allure result generation and structured test logging.
- Added GitHub Actions CI to run tests and publish an Allure HTML report to GitHub Pages.

## Why not Log4j?

This repository is Python-based, so Log4j would not be the right runtime logging framework. Instead, the project now uses Python's built-in `logging` module, which is the equivalent choice for a `pytest` + `Playwright` stack and a better learning example for this codebase.

## Project structure

```text
pages/               Page objects
tests/ui/            UI test cases
utils/               Config, logging, data helpers
data/                Test data and sample upload assets
config/              Environment-specific settings
artifacts/           Runtime logs, screenshots, and downloads
.github/workflows/   CI pipeline
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
playwright install chromium
```

## Run tests

Run the full suite:

```bash
pytest
```

Run only smoke tests:

```bash
pytest -m smoke
```

Run in headed mode for debugging:

```bash
pytest --headed
```

Run against a different environment config:

```bash
pytest --env staging
```

## Allure reporting

Generate results during execution:

```bash
pytest --alluredir=allure-results
```

Serve the report locally after installing the Allure CLI:

```bash
allure serve allure-results
```

## Artifacts

- Failure screenshots are saved under `artifacts/screenshots/`
- Run logs are saved under `artifacts/logs/test-run.log`
- Downloaded invoices are handled by the Playwright browser context and can be asserted in tests

## CI/CD

GitHub Actions will:

- install Python dependencies
- install Playwright browser binaries
- run the UI suite
- upload Allure results and runtime artifacts
- publish the generated Allure HTML report to GitHub Pages on `main`/`master`
