# Test Plan - SauceDemo Web Application

| | |
|---|---|
| **Project** | QA Portfolio - saucedemo-web |
| **Author** | Dimas Faozan Refanata |
| **Version** | 1.0 |
| **Date** | 13 Dec 2026 |
| **Status** | Draft |

## 1. Introduction

This document describes how I test [SauceDemo](https://www.saucedemo.com), a demo e-commerce website made for practice. The goal is to show the full QA process: planning, test case design, manual execution, bug reporting, and test automation.

SauceDemo is a practice site. I only use it for functional testing and I do not run load or attack tests against it.

## 2. Objectives

- Check that the main user flows work as expected: login, product browsing, cart, and checkout.
- Find defects and report them clearly in JIRA.
- Automate the most important scenarios with Python, Pytest, and Selenium.
- Run the automated tests on more than one browser.

## 3. Scope

### In scope

| Module | Features |
|---|---|
| Login and logout | Valid and invalid login, locked out user, empty fields, access without login |
| Inventory | Product list, sorting, product detail page |
| Shopping cart | Add, remove, cart page |
| Checkout | Customer information form, order summary, order completion |

### Out of scope

- Performance and load testing
- Security testing
- Mobile app testing (covered in a separate project)
- Real payment processing (the site does not have it)

## 4. Types of testing

| Type | Description |
|---|---|
| Functional testing | Check each feature against the expected result |
| Negative testing | Check how the system handles wrong or empty input |
| Smoke testing | A short set of tests to check that the main flow works after each change |
| Regression testing | Run the automated tests again to make sure old features still work |
| Cross-browser testing | Run the same tests on Chrome and Firefox |
| Exploratory testing | Free testing without scripts, mostly with `problem_user` and `visual_user` |

## 5. Test design techniques

- **Equivalence Partitioning**: group inputs into valid and invalid groups, then test one from each group.
- **Boundary Value Analysis**: test the edges of input, such as empty fields.
- **Use Case testing**: follow real user flows from start to finish.
- **Error Guessing**: try cases that are likely to break, such as wrong letter case or opening a page without login.

## 6. Test environment

| Item | Detail |
|---|---|
| URL | https://www.saucedemo.com |
| Operating system | Windows 11 |
| Browsers | Google Chrome (latest), Mozilla Firefox (latest) |
| Automation | Python 3.x, Pytest, Selenium, pytest-html |
| Bug tracking | JIRA Cloud (free plan) |
| Test case management | Excel (`test-cases.xlsx`) |
| CI | GitHub Actions (Ubuntu runner, headless mode) |

> Update the versions above with the real versions you use.

## 7. Test data

Test users are shown on the login page of the site. The password for all users is `secret_sauce`.

| Username | Purpose |
|---|---|
| `standard_user` | Normal user for main flows |
| `locked_out_user` | Negative test: user is blocked |
| `problem_user` | Exploratory testing: user with known display and behavior problems |
| `performance_glitch_user` | Check behavior when the site is slow |
| `error_user` | Exploratory testing: user with random errors |
| `visual_user` | Exploratory testing: user with visual differences |

Customer information for checkout is fake data (for example: Dimas, Refanata, 12345). I do not use real personal data.

## 8. Entry and exit criteria

**Entry criteria**
- The site is reachable and the login page opens.
- Test cases are written and reviewed.
- Test environment (browser, Python, JIRA) is ready.

**Exit criteria**
- All high priority test cases are executed.
- At least 90% of all test cases are executed.
- All defects found are reported in JIRA with a severity and priority.
- Automated tests for the main flows run successfully on Chrome and Firefox.

## 9. Defect management

Each defect is reported in JIRA with: title, steps to reproduce, expected result, actual result, environment (browser and version), severity, priority, and a screenshot or video.

**Severity** (impact on the system)

| Level | Meaning |
|---|---|
| Critical | The main flow is blocked, such as nobody can log in or check out |
| Major | An important feature works wrongly but there is a workaround |
| Minor | A small functional problem with little impact |
| Trivial | A cosmetic problem, such as a typo or alignment |

**Priority** (how soon it should be fixed): High, Medium, Low.

**Status flow:** To Do -> In Progress -> Fixed -> Retest -> Done (or Reopened if the defect still happens).

## 10. Deliverables

| Deliverable | Location |
|---|---|
| Test plan | `saucedemo-web/docs/test-plan.md` |
| Test cases and execution result | `saucedemo-web/docs/test-cases.xlsx` |
| Bug reports (screenshots or export) | `saucedemo-web/docs/bug-reports/` |
| Automation scripts | `saucedemo-web/tests/` and `saucedemo-web/pages/` |
| HTML test report | Artifact of GitHub Actions |

## 11. Risks and assumptions

| Risk or assumption | Mitigation |
|---|---|
| The site is a public demo and can change or go down | Re-check expected results before each run and note the date of testing |
| Locators can change and break automated tests | Use the Page Object Model so locators are kept in one place |
| The site can be slow at some times | Use explicit waits instead of fixed sleeps |
| Browser versions are updated often | Record the browser versions used in each test report |

## 12. Schedule

| Activity | Estimated time |
|---|---|
| Write test plan | 1 day |
| Write test cases | 2 days |
| Manual execution and bug reporting | 2 days |
| Automation of main scenarios | 5-7 days |
| CI setup and final report | 2 days |

## 13. Approval

| Role | Name | Date |
|---|---|---|
| Author | Dimas Faozan Refanata | |
