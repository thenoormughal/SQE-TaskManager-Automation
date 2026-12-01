
# Software Quality Engineering - Task Manager Automation

![CI Pipeline](https://github.com/thenoormughal/SQE-TaskManager-Automation/actions/workflows/ci.yml/badge.svg)
![Tests](https://img.shields.io/badge/Tests-40%20Cases-brightgreen)
![Pass Rate](https://img.shields.io/badge/Pass%20Rate-100%25-brightgreen)
![Coverage](https://img.shields.io/badge/Code%20Coverage-98%25-brightgreen)
![Python](https://img.shields.io/badge/Python-3.14-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 1. Project Overview

This project demonstrates the practical implementation of Software Quality
Engineering (SQE) techniques on an existing Flask-based Task Manager application.

The application allows users to create, view, update, complete, and delete
tasks with optional deadlines.

The primary focus of this academic project is to improve software quality
assurance through automated testing, defect identification, test reporting,
code coverage analysis, and continuous integration.

## 2. Problem Statement

Manual software testing can be time-consuming, repetitive, and prone to
human error. Without an automated testing framework, software defects may
remain undetected during development and maintenance.

The selected application required a structured quality assurance approach
to verify its functionality, improve testing reliability, and automate
regression testing.

## 3. Project Objectives

- Implement automated unit testing.
- Verify business logic and database interactions through integration testing.
- Automate browser-based functional testing using Selenium.
- Implement the Page Object Model design pattern.
- Identify, document, and resolve testing defects.
- Generate automated test execution reports.
- Measure Python statement coverage.
- Establish a minimum code coverage threshold of 80%.
- Implement Continuous Integration using GitHub Actions.
- Apply Git-based version control and issue management practices.

## 4. Project Scope

The project covers:

- Functional testing
- Unit testing
- Integration testing
- User interface testing
- Regression testing
- Test automation
- Defect identification and resolution
- Code coverage analysis
- Continuous Integration
- Software quality management

Performance testing, security penetration testing, and large-scale load
testing are outside the current project scope.

## 5. Original Application Attribution

The original Flask Task Manager application was developed by BinaryNectar
and is distributed under the MIT License.

This academic project builds upon the existing application.

The SQE contributions include:

- Structured automated testing framework
- Unit and integration test cases
- Selenium browser automation
- Page Object Model implementation
- Test database isolation
- Test automation defect resolution
- Automated test reporting
- Code coverage analysis
- GitHub Actions CI pipeline
- GitHub issue tracking and project documentation

The original application and its authorship are acknowledged.

## 6. Application Features

- Create new tasks.
- View existing tasks.
- Edit task information.
- Mark tasks as completed.
- Delete tasks.
- Set optional deadlines.
- Store task information using SQLite.
- Access functionality through a web interface and REST API.

## 7. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Programming language |
| Flask | Web application framework |
| SQLAlchemy | Object Relational Mapping |
| SQLite | Database |
| HTML, CSS, JavaScript | Frontend |
| Bootstrap | User interface styling |
| Pytest | Automated testing framework |
| Selenium WebDriver | Browser automation |
| Google Chrome | UI test execution |
| Pytest-HTML | HTML test reporting |
| Pytest-Cov | Code coverage measurement |
| Git | Version control |
| GitHub | Repository and issue management |
| GitHub Actions | Continuous Integration |
| Visual Studio Code | Development environment |

## 8. System Architecture

The application follows a layered architecture.

```text
User / Browser
      |
      v
Frontend Interface
      |
      v
Flask Application
      |
      v
REST API Routes
      |
      v
Task Service Layer
      |
      v
SQLAlchemy ORM
      |
      v
SQLite Database
```

The testing framework verifies different components of the application
at multiple levels.

```text
Automated Testing Framework
           |
           +-- Unit Tests
           |
           +-- Integration Tests
           |
           +-- Selenium UI Tests
           |
           +-- Test Execution Reports
           |
           +-- Code Coverage Reports
           |
           +-- GitHub Actions CI
```

## 9. Project Structure

The main project components are organized as follows:

```text
SQE-TaskManager-Automation/
|
|-- .github/
|   |-- workflows/
|       |-- ci.yml
|
|-- pages/
|   |-- Page Object Model components
|
|-- tests/
|   |-- conftest.py
|   |-- unit/
|   |-- ui/
|   |-- api/
|
|-- reports/
|   |-- unit_test_report.html
|   |-- selenium_test_report.html
|   |-- api_test_report.html
|   |-- complete_test_report.html
|   |-- coverage.xml
|   |-- coverage/
|       |-- index.html
|
|-- static/
|   |-- index.html
|
|-- docs/
|
|-- app.py
|-- database.py
|-- models.py
|-- routes.py
|-- services.py
|-- test_routes.py
|-- pytest.ini
|-- requirements.txt
|-- README.md
```

The original test_routes.py file is retained separately from the
configured 40-test SQE suite.

## 10. Testing Methodology

### 10.1 Unit Testing

Unit testing verifies individual software components independently.

The project includes 10 unit tests covering model behavior and
application helper functionality.

Results:

- Total tests: 10
- Passed: 10
- Failed: 0
- Pass rate: 100%

### 10.2 Integration Testing

Integration testing verifies the interaction between application
components, particularly the service layer and database.

The project includes 10 integration tests covering task management
operations and service behavior.

Results:

- Total tests: 10
- Passed: 10
- Failed: 0
- Pass rate: 100%

### 10.3 Selenium UI Testing

Selenium WebDriver is used to simulate real user interactions
with the web application.

The following eight scenarios are automated:

| Test ID | Test Scenario | Result |
|---|---|---|
| UI-01 | Verify homepage loading | Passed |
| UI-02 | Create a new task | Passed |
| UI-03 | Validate empty task input | Passed |
| UI-04 | Edit an existing task | Passed |
| UI-05 | Mark a task as completed | Passed |
| UI-06 | Delete an existing task | Passed |
| UI-07 | Create multiple tasks | Passed |
| UI-08 | Verify task persistence after refresh | Passed |

Results:

- Total tests: 8
- Passed: 8
- Failed: 0
- Pass rate: 100%

### REST API Integration Testing

12 tests cover GET, POST, PUT and DELETE, including missing tasks, missing title and invalid deadlines. All 12 passed in the supplied API report.

### 10.4 Regression Testing

The complete automated test suite can be executed after software
changes to detect regressions.

GitHub Actions automatically executes the configured test suite
when changes are pushed to supported branches or pull requests
target the main branch.

### 10.5 Test Database Isolation

Temporary SQLite databases are used during automated testing.

Pytest fixtures provide isolated testing environments to prevent
test data from interfering with the application's normal database.

This improves test repeatability and reduces dependencies between
test cases.

## 11. Page Object Model

The Page Object Model (POM) is a design pattern used to improve
the maintainability of Selenium automation.

Page locators and browser interaction methods are separated from
individual test cases.

```text
Selenium Test Cases
        |
        v
Page Object Methods
        |
        v
Selenium WebDriver
        |
        v
Browser / Web Application
```

Benefits:

- Reduces duplicate automation code.
- Improves test readability.
- Centralizes element locators.
- Simplifies maintenance.
- Supports reusable browser interactions.

## 12. Defect Identification and Resolution

During the initial Selenium test execution, four out of eight
UI tests failed.

### Identified Issue

Stale Element Reference Exception

### Root Cause

The application's JavaScript dynamically refreshes the task list
after task operations.

Previously located Selenium elements could become invalid when
the Document Object Model (DOM) was updated.

### Resolution

- Implemented explicit waits.
- Updated element-location methods.
- Re-located elements after dynamic DOM changes.
- Improved synchronization between Selenium and the application.
- Centralized browser interactions through the Page Object Model.

### Before and After Comparison

| Metric | Initial Execution | Final Execution |
|---|---:|---:|
| Total UI tests | 8 | 8 |
| Passed | 4 | 8 |
| Failed | 4 | 0 |
| Pass rate | 50% | 100% |
| Execution time | 55.94 seconds | 52.62 seconds |

The Selenium test pass rate improved by 50 percentage points.

The four initial UI test failures were resolved.

This improvement represents test automation reliability rather
than an improvement in application accuracy.

## 13. Final Test Execution Results

| Testing Category | Total | Passed | Failed | Pass Rate |
|---|---:|---:|---:|---:|
| Unit Testing | 10 | 10 | 0 | 100% |
| Integration Testing | 10 | 10 | 0 | 100% |
| Selenium UI Testing | 8 | 8 | 0 | 100% |
| REST API | 12 | 12 | 0 | 100% |
| Aggregate | 40 | 40 | 0 | 100% |

Evidence: historical combined run of 28 passing tests and separate API run of 12 passing tests (approximately one second). Latest required CI checks passed. Latest combined HTML summary and duration were not supplied.

## 14. Code Coverage Analysis

Pytest-Cov was used to measure Python statement coverage.

| Application Module | Statement Coverage |
|---|---:|
| app.py | 83% |
| database.py | 100% |
| models.py | 100% |
| routes.py | 100% |
| services.py | 100% |
| Overall Coverage | 98% |

### Coverage Summary

| Metric | Result |
|---|---:|
| Total statements | 133 |
| Covered statements | 131 |
| Uncovered statements | 2 |
| Overall coverage | 98% |
| Minimum quality threshold | 80% |
| Coverage above threshold | 18 percentage points |

The baseline was 89% (119/133 statements); the updated suite reaches 98% (131/133).

The achieved coverage exceeds the defined minimum quality gate.

Statement coverage does not guarantee that every possible input,
execution path, or software defect has been tested.

## 15. Continuous Integration

GitHub Actions is used to automate software quality verification.

Workflow file:

```text
.github/workflows/ci.yml
```

The workflow supports:

- Push events on main and feature branches.
- Pull requests targeting main.
- Manual workflow execution.

### CI Workflow

```text
Code Push / Pull Request
          |
          v
Checkout Repository
          |
          v
Configure Python
          |
          v
Install Dependencies
          |
          v
Check Dependencies
          |
          v
Configure Google Chrome
          |
          v
Execute Automated Tests
          |
          v
Measure Code Coverage
          |
          v
Apply 80% Coverage Quality Gate
          |
          v
Upload Testing Reports
          |
          v
Pipeline Result
```

The pipeline executes Selenium tests using headless Chrome.

If automated tests fail or coverage falls below the configured
80% threshold, the testing step fails.

Testing reports are uploaded as GitHub Actions artifacts and
retained for 30 days.

The CI workflow has been successfully executed and merged into main. Branch protection requires passing status checks before merging; mandatory reviewer approval was removed for the solo workflow.

## 16. Software Quality Metrics

| Quality Metric | Recorded Result |
|---|---|
| Test pass rate | 100% |
| Python statement coverage | 98% |
| Initial Selenium failure rate | 50% |
| Final Selenium failure rate | 0% |
| Selenium pass rate improvement | 50 percentage points |
| Coverage quality gate | 80% |
| Continuous Integration | Successful |
| Automated reporting | Implemented |
| Test database isolation | Implemented |

## 17. Installation and Setup

### Prerequisites

- Python 3.14
- Git
- Google Chrome
- Internet connection for initial dependency installation

### Clone the Repository

```bash
git clone https://github.com/thenoormughal/SQE-TaskManager-Automation.git
cd SQE-TaskManager-Automation
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

### Activate on Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### Activate on Linux or macOS

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Verify Dependencies

```bash
python -m pip check
```

## 18. Running the Application

```bash
python app.py
```

Open the following URL in a web browser:

http://127.0.0.1:5000/

The application automatically initializes its SQLite database
when required.

## 19. REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /tasks | Retrieve all tasks |
| GET | /tasks/{id} | Retrieve a specific task |
| POST | /tasks | Create a new task |
| PUT | /tasks/{id} | Update an existing task |
| DELETE | /tasks/{id} | Delete an existing task |

Task information includes:

- Task ID
- Task title
- Optional deadline
- Completion status

## 20. Running Automated Tests

The application does not need to be started manually before
running the configured automated test suite.

The testing fixtures manage the required test environment.

### Run All Automated Tests

```bash
python -m pytest -v
```

### Run Unit Tests

```bash
python -m pytest -v -m unit
```

### Run Integration Tests

```bash
python -m pytest -v -m service
```

### Run Selenium UI Tests

```bash
python -m pytest -v -m ui
```

### Run REST API Tests

```bash
python -m pytest -v -m api
```

### Generate Complete HTML Test Report

```bash
python -m pytest -v --html=reports/complete_test_report.html --self-contained-html
```

### Generate Code Coverage Reports

```bash
python -m pytest -v --cov=app --cov=models --cov=services --cov=routes --cov=database --cov-report=term-missing --cov-report=html:reports/coverage --cov-report=xml:reports/coverage.xml --cov-fail-under=80
```

## 21. Test Reports

The project generates the following reports:

| Report | Purpose |
|---|---|
| unit_test_report.html | Unit and service testing evidence |
| selenium_test_report.html | Selenium UI test results |
| api_test_report.html | REST API testing evidence |
| complete_test_report.html | Complete automated test results |
| coverage/index.html | Detailed HTML coverage report |
| coverage.xml | Machine-readable coverage results |
| ci_test_report.html | GitHub Actions test execution report |

Local reports can be opened from the reports directory.

CI-generated reports can be downloaded from the artifacts
section of a completed GitHub Actions workflow run.

## 22. Version Control and Issue Management

Git and GitHub are used to manage development activities
and maintain project traceability.

The project follows a feature-branch workflow involving:

1. Creating GitHub issues.
2. Creating dedicated feature branches.
3. Implementing assigned quality engineering tasks.
4. Executing automated tests.
5. Committing and pushing changes.
6. Creating pull requests.
7. Reviewing automated testing results.
8. Merging completed changes into main.
9. Documenting issue resolutions.

GitHub issues are used to track implementation tasks,
testing activities, reporting, CI configuration, and
final documentation.

## 23. Limitations

- Testing is primarily focused on functional correctness.
- Browser automation is performed using Google Chrome.
- Python statement coverage is 98%, not 100%.
- Two app.py statements remain uncovered; exhaustive API input validation is not established.
- Complete branch coverage has not been established.
- Performance and security testing are outside the current scope.
- Passing all automated tests does not prove the absence of defects.
- The CI pipeline automates testing but does not perform deployment.

## 24. Future Improvements

- Increase code coverage.
- Add more negative and boundary-value test cases.
- Expand REST API endpoint testing.
- Implement cross-browser testing.
- Introduce performance and load testing.
- Add automated security testing.
- Implement branch coverage analysis.
- Introduce automated deployment in a future CI/CD extension.

## 25. Conclusion

This project demonstrates the practical application of Software
Quality Engineering principles through a structured automated
testing framework.

The configured test suite achieved a 100% pass rate across
40 automated cases (28 historical passes and 12 API passes) and 98% Python statement coverage.

The Selenium automation failures identified during the initial
execution were resolved using explicit waits, dynamic element
location, and the Page Object Model.

The GitHub Actions pipeline enables continuous quality verification
through automated test execution, coverage enforcement, and
report generation.

The project provides a reproducible foundation for maintaining
software quality and detecting regressions during future development.

## 26. Academic Project Information

- Course: Software Quality Engineering (SQE)
- Project Type: Individual Semester Project
- Project Title: Software Quality Engineering - Task Manager Automation
- Repository: https://github.com/thenoormughal/SQE-TaskManager-Automation

## 27. License

The original application is distributed under the MIT License.

Original application authorship and applicable copyright notices
are retained.
