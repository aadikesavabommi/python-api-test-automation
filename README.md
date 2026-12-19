# REST API Test Automation Framework

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Pytest](https://img.shields.io/badge/Framework-Pytest-green)
![API](https://img.shields.io/badge/Testing-REST%20API-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)
![CI](https://github.com/aadikesavabommi/python-api-test-automation/actions/workflows/api-tests.yml/badge.svg)

## Project Overview

A modular and reusable REST API test automation framework developed using Python, Pytest, and Requests to validate API functionality, response data, HTTP status codes, and JSON schemas.

The framework integrates data-driven testing, reusable API utilities, logging, exception handling, automated HTML reporting, and GitHub Actions for continuous integration.

## Features

- REST API functional testing
- CRUD operations validation
- Positive and negative testing
- Data-driven testing using JSON
- JSON schema validation
- Reusable API client using OOP
- Pytest fixtures and parameterization
- Centralized configuration management
- Logging and exception handling
- API response time logging
- Automated HTML test reports
- GitHub Actions CI pipeline

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pytest | Test automation framework |
| Requests | HTTP API communication |
| JSON | Test data management |
| JSON Schema | Response structure validation |
| Pytest HTML | Automated test reporting |
| Logging | Execution monitoring and debugging |
| Git | Version control |
| GitHub Actions | Continuous integration |
| YAML | CI workflow configuration |

## Framework Architecture

```text
python-api-test-automation/
|
|-- .github/
|   `-- workflows/
|       `-- api-tests.yml
|-- schemas/
|   `-- post_schema.json
|-- test_data/
|   `-- posts.json
|-- tests/
|   |-- test_posts.py
|   |-- test_data_driven.py
|   `-- test_schema_validation.py
|-- utils/
|   |-- __init__.py
|   |-- api_client.py
|   `-- data_loader.py
|-- config.py
|-- conftest.py
|-- pytest.ini
|-- requirements.txt
|-- .gitignore
|-- LICENSE
`-- README.md
```

## API Under Test

JSONPlaceholder REST API

Base URL: https://jsonplaceholder.typicode.com

| HTTP Method | Endpoint | Expected Status |
|---|---|---|
| GET | /posts/1 | 200 |
| GET | /posts | 200 |
| POST | /posts | 201 |
| PUT | /posts/1 | 200 |
| PATCH | /posts/1 | 200 |
| DELETE | /posts/1 | 200 |
| GET | /posts/99999 | 404 |

Note: JSONPlaceholder is a public mock API. Create, update, and delete operations are simulated and do not permanently modify server data.

## Test Coverage

| Test Category | Test Cases |
|---|---:|
| Functional and negative testing | 6 |
| Data-driven testing | 6 |
| JSON schema validation | 3 |
| Total | 15 |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/aadikesavabommi/python-api-test-automation.git
cd python-api-test-automation
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Create output directories

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force logs, reports
```

Linux/macOS:

```bash
mkdir -p logs reports
```

## Test Execution

Run all test cases:

```bash
python -m pytest -v
```

Run functional tests:

```bash
python -m pytest tests/test_posts.py -v
```

Run data-driven tests:

```bash
python -m pytest tests/test_data_driven.py -v
```

Run schema validation tests:

```bash
python -m pytest tests/test_schema_validation.py -v
```

## HTML Test Reporting

Generate a self-contained HTML test report:

```bash
python -m pytest -v --html=reports/report.html --self-contained-html
```

Report location:

```text
reports/report.html
```

## Logging

The framework records:

- Request timestamps
- HTTP methods
- API endpoints
- Response status codes
- HTTP response times
- Request exceptions

Log file location:

```text
logs/automation.log
```

## Continuous Integration

The GitHub Actions workflow is configured to:

1. Trigger on pushes and pull requests to the main branch.
2. Set up a Linux environment with Python 3.11.
3. Install project dependencies.
4. Execute automated API tests.
5. Generate HTML test reports and execution logs.
6. Upload reports and logs as workflow artifacts.

The workflow also supports manual execution.

## Local Test Results

Latest verified local execution:

| Metric | Result |
|---|---:|
| Total Tests | 15 |
| Passed | 15 |
| Failed | 0 |
| Pass Rate | 100% |
| Execution Time | 6.76 seconds |

Execution results may vary depending on network conditions and external API availability.

## Future Enhancements

- API authentication testing
- Environment-based configuration
- Parallel test execution
- API mocking
- Database validation
- Docker integration
- Performance testing

## Author

**Aadi Kesava Bommi**

Interests: Software Development Engineer in Test (SDET), API Automation, Software Testing, Python, and Network Automation.

GitHub: https://github.com/aadikesavabommi

## License

This project is licensed under the MIT License.# python-api-test-automation
Python-based REST API test automation framework using Pytest and Requests with automated test reporting and CI/CD integration.
