# Playwright E-Commerce Automation

[![Playwright QA Automation Suite](https://github.com/crysty7776/playwright-ecommerce-automation/actions/workflows/tests.yml/badge.svg)](https://github.com/crysty7776/playwright-ecommerce-automation/actions/workflows/tests.yml)

End-to-end UI, API, and visual test automation framework for [Automation Exercise](https://automationexercise.com/), built with **Python**, **Playwright**, and **Pytest**.

## Highlights
* **Architecture:** Page Object Model (`Pages/` & `Tests/`) + data-driven tests (`test_data.json`).
* **Coverage:** UI flows (auth, search, cart, checkout), REST API endpoints, and visual checks.
* **CI/CD:** GitHub Actions pipeline (push, PR quality gate, manual marker runs), `pytest-rerunfailures`, GitHub Secrets, and trace/screenshot artifacts.
* **Manual QA:** Test documentation included in `Manual_Tests/`.

## Quick Start
```bash
git clone [https://github.com/crysty7776/playwright-ecommerce-automation.git](https://github.com/crysty7776/playwright-ecommerce-automation.git)
cd playwright-ecommerce-automation
pip install -r requirements.txt
playwright install chromium

# Run all tests or filter by marker (smoke, regression, api)
pytest
pytest -m smoke