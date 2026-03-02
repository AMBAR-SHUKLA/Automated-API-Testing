# API Testing Automation

Automated testing suite for API validation using Python and pytest. Includes functional tests, regression tests, and user-acceptance tests with a GitHub Actions CI pipeline.

---

## Project Structure

```
├── .github/
│   └── workflows/
│       └── test-pipeline.yml     # GitHub Actions CI pipeline
├── src/
│   └── api_client.py             # Shared API request helper
├── tests/
│   ├── conftest.py               # Shared pytest fixtures
│   ├── functional/
│   │   └── test_api_functional.py    # Endpoint validation tests
│   ├── regression/
│   │   └── test_regression_suite.py  # Feature stability tests
│   └── user_acceptance/
│       └── test_user_journeys.py     # User-perspective behavior tests
├── .env.example                  # Environment variable template
├── pytest.ini                    # Pytest configuration
└── requirements.txt              # Python dependencies
```

---

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env with your API base URL and key
```

### 3. Run tests

```bash
# Run all tests
pytest

# Run only functional tests
pytest tests/functional/ -m functional

# Run only regression tests
pytest tests/regression/ -m regression

# Run only user acceptance tests
pytest tests/user_acceptance/ -m user_acceptance
```

---

## Customizing for Your API

1. **Change the base URL** — Update `API_BASE_URL` in your `.env` file (or set it as a GitHub Secret for CI).
2. **Update test data** — Adjust the endpoint paths and expected fields in each test file to match your API's schema.
3. **Add your own tests** — Follow the same pattern: one class per resource or feature, one method per behavior.

---

## GitHub Actions (CI/CD)

The pipeline runs automatically on:
- Every push to `main` or `dev`
- Every pull request targeting `main`
- Nightly at 2:00 AM UTC (regression suite)

**To configure secrets for CI:**
1. Go to your GitHub repo → Settings → Secrets and variables → Actions
2. Add `API_BASE_URL` and `API_KEY` as repository secrets

Test reports and coverage artifacts are uploaded after every run and retained for 30 days.

---

## Test Coverage

| Suite | What it validates |
|---|---|
| Functional | Status codes, response structure, field types |
| Regression | Baseline counts, stable behaviors, endpoint availability |
| User Acceptance | Real user journeys and expected outcomes |
