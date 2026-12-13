# QA Portfolio

![Web Tests](https://github.com/USERNAME/qa-portfolio/actions/workflows/web.yml/badge.svg)
![API Tests](https://github.com/USERNAME/qa-portfolio/actions/workflows/api.yml/badge.svg)

Hi, I'm **Dimas Faozan Refanata**, a fresh graduate in Informatics Engineering who is building a career in Quality Assurance.

This repository shows how I test software from start to finish: planning, writing test cases, running tests, reporting bugs, and automating the checks in CI.

> All test targets are practice applications that are made for testing. I do not test any real production system.

## Contents

| Project | Type of testing | Tools | Status |
|---|---|---|---|
| [saucedemo-web](./saucedemo-web) | Manual and automation (web) | Pytest, Selenium, JIRA | In progress |
| [restful-booker-api](./restful-booker-api) | API testing | Postman, Newman | In progress |
| [mobile-demo-app](./mobile-demo-app) | Mobile automation (React Native) | Appium, Android Emulator | Planned |
| [juice-shop-security](./juice-shop-security) | Basic security testing | OWASP ZAP, Docker | Planned |

## Summary of results

Update these numbers after each project is finished.

| Project | Test cases | Passed | Failed | Bugs reported | Automated |
|---|---|---|---|---|---|
| saucedemo-web | 0 | 0 | 0 | 0 | 0 |
| restful-booker-api | 0 | 0 | 0 | 0 | 0 |

## Skills shown in this repository

- Test planning and test case design (equivalence partitioning, boundary value analysis)
- Manual testing and regression testing
- Bug reporting and tracking with JIRA
- API testing with Postman and Newman
- Web automation with Python, Pytest, Selenium, and the Page Object Model
- Mobile automation with Appium (planned)
- CI/CD with GitHub Actions
- Basic security testing based on OWASP (planned)

## Repository structure

```
qa-portfolio/
├── README.md
├── saucedemo-web/
│   ├── docs/              test plan, test cases, bug reports
│   ├── pages/             Page Object classes
│   ├── tests/             Pytest + Selenium tests
│   └── requirements.txt
├── restful-booker-api/
│   ├── collection.json
│   └── environment.json
├── mobile-demo-app/
├── juice-shop-security/
└── .github/workflows/     one workflow per project
```

Each folder has its own README with the goal, how to run the tests, and the results.

## How to run

### Web automation

```bash
cd saucedemo-web
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
pytest --html=report.html
```

### API tests

```bash
npm install -g newman
cd restful-booker-api
newman run collection.json -e environment.json
```

## Test targets

- [SauceDemo](https://www.saucedemo.com) - web e-commerce practice site
- [Restful-Booker](https://restful-booker.herokuapp.com) - practice REST API
- [Sauce Labs My Demo App](https://github.com/saucelabs/my-demo-app-rn) - React Native demo app
- [OWASP Juice Shop](https://github.com/juice-shop/juice-shop) - intentionally vulnerable web app (run locally with Docker)

## About me

- Location: Jakarta, Indonesia
- Education: S1 Informatics Engineering, Universitas Indraprasta PGRI (2022-2026)
- Background: backend development with Python and Java, and a Java developer internship
- LinkedIn: https://www.linkedin.com/in/dimasfaozan
- Email: dfrefanata@gmail.com
