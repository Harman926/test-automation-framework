# Test Automation Framework

SauceDemo ke UI tests aur Restful Booker ke API tests.

**Stack:** Python, Pytest, Selenium (Page Object Model), Requests, Allure, GitHub Actions

## Kya test hota hai
- UI: login, locked user, add to cart, checkout
- API: booking create, read, update (PUT/PATCH), delete

## Run
```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
python -m pytest
```

## Structure
- `api/` API client
- `pages/` page objects
- `tests/` tests aur fixtures
- `.github/workflows/` CI