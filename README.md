# Playwright Portfolio — ParaBank Test Suite

Automated test suite for [ParaBank](https://parabank.parasoft.com) 
banking demo application built with Playwright + Python.

## Tech stack
- Python 3.10
- Playwright
- pytest
- GitHub Actions CI

## Test coverage

| Test | Type | Description |
|------|------|-------------|
| test_successful_login | Happy path | Authenticates and verifies dashboard loads |
| test_accounts_overview_shows_balance | Data assertion | Verifies account table contains financial data |
| test_fund_transfer_completes_successfully | E2E flow | Completes a fund transfer and verifies confirmation |
| test_transfer_fails_with_empty_amount | Negative | Verifies validation triggers on empty amount |

## Test strategy
Tests follow Page Object Model pattern separating page interactions 
from test logic. CI runs headless on every push via GitHub Actions.
Credentials managed via GitHub Secrets.

## Run locally
pip install pytest-playwright
playwright install
pytest -v
