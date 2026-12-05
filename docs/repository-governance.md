# Repository Governance Policy

## 1. Protected Branches
- Default branch: main
- Direct changes to main are prohibited
- Pull requests are mandatory
- Force pushes are blocked
- Branch deletion is restricted

## 2. Pull Request Requirements
- All changes must be submitted through PRs
- Required CI checks must pass
- CodeQL security requirements must pass
- Dependency Review must pass
- Review conversations must be resolved

## 3. Code Review
- Independent approval required when a second reviewer is available
- Code Owner review for designated sensitive files
- Stale approvals must be reconsidered after new commits

## 4. Security Gates
- CodeQL
- Dependabot / Dependency Review
- Secret scanning and push protection
- Automated application tests

## 5. Bypass Policy
- Bypass access restricted to authorized actors
- Every exception must have a documented reason
- Emergency changes require retrospective review

## 6. Audit and Compliance
- Review ruleset changes
- Review bypass activity
- Retain PR and security-check evidence
- Periodically review governance effectiveness
