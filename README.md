# Fitness API Test Automation Framework

![API Tests (Newman CI)](https://github.com/Hitrooo/fitness-api-test-automation/actions/workflows/api-tests.yml/badge.svg)

An end-to-end automated REST API testing framework built around a **Python Flask** fitness workout backend, **Postman** test collections with JavaScript assertions, **Newman CLI** headless execution, and **GitHub Actions** continuous integration.

---

## Tech Stack
* **Backend Under Test:** Python 3.13, Flask, Flask-CORS, Requests (with API Ninjas integration & deterministic fallback data)
* **API Testing & Assertions:** Postman (JavaScript `pm.test` assertions)
* **CLI Test Runner:** Newman (Node.js)
* **CI/CD Pipeline:** GitHub Actions (`ubuntu-latest`)

---

## Project Structure

```text
fitness-api-test-automation/
├── .github/
│   └── workflows/
│       └── api-tests.yml                         # GitHub Actions CI pipeline
├── backend/
│   ├── app.py                                    # Flask REST API server
│   └── requirements.txt                          # Python dependencies
├── frontend/
│   ├── index.html                                # Workout planner UI
│   ├── Back.jpeg
│   └── Chest.jpeg
├── postman/
│   └── Fitness App API.postman_collection.json   # Exported Postman test suite
└── README.md