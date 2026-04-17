# Playwright Portfolio — ParaBank Test Suite

Automated end-to-end test suite for [ParaBank](https://parabank.parasoft.com), a banking demo application.
Built with **Playwright + Python + pytest**, with a CI pipeline on GitHub Actions.

---

## What is being tested and why

The goal was to cover the core user journeys in an online banking application — the flows a real user
would rely on daily, where a silent failure would have direct financial impact. I deliberately avoided
testing low-value UI details (color, layout) and instead focused on **business-critical paths with
data persistence checks**.

### 1. Authentication (`test_login.py`)

| Scenario | Why it was chosen |
|---|---|
| Successful login | Gate to every other feature. If this breaks, nothing else is reachable. |
| Invalid credentials show an error | Security boundary: the app must never silently admit a bad password or expose an ambiguous failure mode. |
| Accounts overview loads after login | Verifies the post-login redirect and that real account data is returned — not just that the URL changed. |

**Why authentication gets its own file:** Login state is a shared precondition across the suite.
Isolating it makes regressions immediately obvious and avoids false failures in unrelated tests.

---

### 2. Fund Transfer (`test_transfer.py`)

| Scenario | Why it was chosen |
|---|---|
| Successful transfer shows confirmation | The most frequent banking action. Validates the happy path end-to-end, including the backend completing the transaction. |
| Empty amount field triggers validation | Input validation failure here could let a malformed request reach the payment backend. Testing the boundary prevents silent data corruption. |

**Why both happy and negative paths:** In financial flows, a bug in validation is as serious as a bug
in the transfer itself. A missing error message can mislead a user into thinking a payment went through.

---

### 3. Open New Account + Immediate Transfer (`test_open_account.py`)

| Scenario | Why it was chosen |
|---|---|
| Create savings account, then transfer funds into it | Tests two features in sequence to verify that a freshly created account is immediately usable. This catches integration bugs that unit tests would miss — e.g., the new account ID appearing in the transfer dropdown only after the UI re-fetches the account list. |

**Why a multi-step test:** This scenario mirrors a realistic onboarding flow. A user who opens a new
account and immediately tries to fund it is a high-value journey. Splitting it into two isolated tests
would not catch the handoff between the two features.

---

### 4. Bill Payment with Transaction History (`test_bill_pay.py`)

| Scenario | Why it was chosen |
|---|---|
| Pay a bill and verify it appears in transaction history | Goes beyond the confirmation screen. Verifies the transaction was actually persisted — that the amount and payee name appear in the account ledger. |

**Why verify the ledger, not just the confirmation message:** A confirmation message is easy to fake
(frontend rendering). Checking the transaction history proves the backend recorded the payment. This is
the difference between testing that an action *appeared to succeed* versus that it *actually succeeded*.

---

## Test design decisions

- **Page Object Model (POM):** All selectors and page interactions live in `pages/`, keeping test files
  readable as plain English scenarios. A locator change requires editing one class, not every test.

- **Shared login fixture:** `conftest.py` provides a `logged_in_page` fixture that authenticates once
  and reuses the session. Tests that need an authenticated state declare the fixture and skip the login
  steps — reducing test runtime and duplication.

- **Externalized test data:** Credentials, transfer amounts, and payee details live in `tests/data.py`.
  Sensitive values (username/password) are injected from environment variables so the suite runs safely
  in CI without hardcoded secrets.

- **Data persistence assertions over UI text:** Wherever possible, tests assert on the actual state
  (account rows exist, ledger contains the amount and payee name) rather than on a success message string
  that could change with any copy edit.

---

## Tech stack

- Python 3.10
- uv (dependency management)
- Playwright (via `pytest-playwright`)
- pytest
- GitHub Actions (CI on every push)
- Docker — local ParaBank instance for stable, offline test runs

---

## How to run locally

```bash
uv sync
uv run playwright install chromium
docker run -d -p 8080:8080 parasoft/parabank
uv run pytest -v
```

Set credentials via environment variables (or a `.env` file):

```bash
export PARABANK_USER=john
export PARABANK_PASS=demo
```

---

## Project structure

```
pages/        — Page Object Model classes (one per application page)
tests/        — Test files grouped by feature
conftest.py   — Shared fixtures (browser, logged_in_page)
tests/data.py — Test data and constants
.github/      — GitHub Actions CI workflow
```
