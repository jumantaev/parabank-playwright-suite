# Playwright Portfolio — ParaBank Test Suite

Automated test suite for [ParaBank](https://parabank.parasoft.com) 
banking demo application built with Playwright + Python.

## Tech stack
- Python 3.10
- Playwright
- pytest
- GitHub Actions CI
- Docker (local instance)

## Test coverage

| Test | Type | Description |
|------|------|-------------|
| test_successful_login | Happy path | Authenticates and verifies dashboard loads |
| test_accounts_overview_shows_balance | Data assertion | Verifies account table contains financial data |
| test_fund_transfer_completes_successfully | E2E flow | Completes a fund transfer and verifies confirmation |
| test_transfer_fails_with_empty_amount | Negative | Verifies validation triggers on empty amount |
| test_open_new_account_and_transfer | E2E flow | Opens new account and transfers funds to it |
| test_bill_payment_completes_and_appears_in_history | E2E flow | Pays a bill and verifies it appears in transaction history |

## Test strategy
Tests follow Page Object Model pattern separating page interactions 
from test logic. Each financial flow is verified end-to-end including 
data persistence checks — not just UI confirmation messages.
Credentials managed via GitHub Secrets. CI runs headless on every 
push via GitHub Actions. Local runs use Docker instance for stability.

## Run locally
pip install pytest-playwright
playwright install
docker run -d -p 8080:8080 parasoft/parabank
pytest -v

## Project structure
pages/          — Page Object Model classes
tests/          — Test files
conftest.py     — Shared fixtures
.github/        — CI pipeline