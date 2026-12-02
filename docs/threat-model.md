
# SecureDev API Threat Model

## 1. Application Overview

SecureDev API is a Python FastAPI application that
manages users and engineering issues.

The application exposes REST endpoints and interacts
with a database.

## 2. Security Objectives

- Protect user information.
- Prevent unauthorized access.
- Maintain data integrity.
- Prevent credential exposure.
- Protect the CI/CD pipeline.
- Maintain secure dependencies.

## 3. Assets

| Asset | Security concern |
|---|---|
| User records | Confidentiality |
| Authentication tokens | Credential theft |
| Database | Data integrity and confidentiality |
| Source code | Intellectual property |
| GitHub Actions secrets | Pipeline compromise |
| Dependencies | Supply-chain risk |

## 4. Threat Actors

- Malicious external users
- Compromised developer accounts
- Malicious contributors
- Vulnerable third-party dependencies
- Attackers targeting CI/CD workflows

## 5. Threat Scenarios

| Threat | Potential impact |
|---|---|
| SQL injection | Unauthorized database access |
| Hardcoded secret | Credential compromise |
| Vulnerable dependency | Application compromise |
| Insecure workflow permissions | CI/CD compromise |
| Unauthorized code merge | Malicious code deployment |

## 6. Security Controls

- CodeQL code scanning
- Dependabot alerts and updates
- Secret scanning and push protection
- Pull request reviews
- Branch protection
- Least-privilege GitHub Actions permissions
- Security testing and remediation
