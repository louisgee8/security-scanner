# security-scanner - Improvement Plan

## Current State
Python CLI tool that uses Google Gemini AI to scan Python files for security vulnerabilities. Works end-to-end but is a single file (scanner.py), Python-only, no tests, no Docker, no CI/CD.

## Target State
Modular Python package, multi-language scanning, SARIF output for CI/CD integration, REST API wrapper, Dockerized, deployed as serverless Lambda, full CI/CD pipeline.

---

## Phase 1: Foundation
- [ ] Refactor into modular package (cli, analyzer, formatter, config modules)
- [ ] Add Click or Typer CLI framework for proper argument handling
- [ ] Add pytest suite with vulnerability fixtures and mocked Gemini responses

## Phase 2: DevOps Layer
- [ ] Create Dockerfile (Python slim, non-root, runtime secret injection)
- [ ] Build GitHub Actions workflow (lint with Ruff, test, self-scan)
- [ ] Add matrix testing for Python 3.11/3.12/3.13

## Phase 3: Feature Upgrades
- [ ] Add multi-language support (JavaScript, Go, YAML/Kubernetes configs)
- [ ] Add SARIF output format for GitHub Code Scanning integration
- [ ] Build FastAPI REST API wrapper (POST /scan endpoint)
- [ ] Add Pydantic request validation and OpenAPI docs

## Phase 4: Deployment
- [ ] Write Terraform for AWS Lambda + API Gateway
- [ ] Configure IAM roles, environment variable injection
- [ ] Set up CloudWatch logging for Lambda

## Phase 5: Polish
- [ ] Write README with before/after scan examples
- [ ] Add architecture diagram showing CLI + API + CI/CD integration
- [ ] Prepare interview talking points doc

---

## Key Technologies to Learn
- Python packaging (pyproject.toml, entry points, Click/Typer)
- pytest (fixtures, parameterize, mocking with unittest.mock)
- SARIF format and GitHub Code Scanning API
- FastAPI (async endpoints, Pydantic models, auto-docs)
- AWS Lambda (handler pattern, cold starts, layers)
- API Gateway (REST API, stages, throttling)
- Terraform for serverless (Lambda + API Gateway + IAM)
- OWASP Top 10 across languages
