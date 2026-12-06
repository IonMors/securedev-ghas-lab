# SecureDev GHAS Lab

Hands-on implementation and study of GitHub Advanced Security (GHAS) and
DevSecOps practices using a Python FastAPI application.

**Repository:** [IonMors/securedev-ghas-lab](https://github.com/IonMors/securedev-ghas-lab)<br>
**Project type:** Application Security | DevSecOps | CI/CD Security | Software Supply Chain Security<br>
**Learning path:** 15-day GitHub Advanced Security and DevSecOps implementation

## Overview and goals

This lab integrates security throughout the software development life cycle:
source-code development, dependency management, CI/CD security, repository
governance, vulnerability remediation, and security reporting.

It covers CodeQL SAST, Dependabot SCA, Dependency Review, Secret Scanning,
Push Protection, GitHub Actions hardening, software supply-chain security,
rulesets, CODEOWNERS, vulnerability triage, remediation SLAs, metrics, and
enterprise GHAS architecture as a reference design.

Goals:

1. Understand GHAS capabilities and integrate security into CI/CD.
2. Detect and remediate code, dependency, and credential vulnerabilities.
3. Secure Actions workflows and establish repository governance.
4. Understand enterprise security configuration and reporting.
5. Build a repeatable vulnerability-management process and interview-ready
   DevSecOps experience.

## Technology stack

| Technology | Purpose |
|---|---|
| Python / FastAPI | REST API application |
| SQLite | Application database |
| pytest | Application testing |
| Git and GitHub | Source control and collaboration |
| CodeQL | Static application security analysis |
| Dependabot | Dependency vulnerability monitoring |
| Secret Scanning / Push Protection | Credential detection and prevention |
| GitHub Actions | CI/CD automation |
| Dependency Review | Pull-request dependency security |
| Rulesets / CODEOWNERS | Repository governance and ownership |
| Markdown | Security documentation |

## Current repository structure

This tree reflects the files in the current checkout:

```text
securedev-ghas-lab/
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   ├── routes/
│   │   ├── __init__.py
│   │   └── users.py
│   └── services/
│       └── __init__.py
├── docs/
│   ├── codeql-findings.md
│   ├── enterprise-ghas-architecture.md
│   ├── enterprise-security-policy-matrix.md
│   ├── github-actions-security-review.md
│   ├── monthly-security-report-template.md
│   ├── remediation-sla-and-metrics.md
│   ├── repository-governance.md
│   ├── repository-security-baseline.md
│   ├── security-alert-triage-runbook.md
│   ├── security-architecture.md
│   ├── supply-chain-security.md
│   └── threat-model.md
├── tests/
│   ├── __init__.py
│   └── test_users.py
├── requirements.txt
├── SECURITY.md
├── secret-scanning-demo.txt
├── push-protection-demo.txt
└── README.md
```

The checkout currently has no `.github/workflows/`, `.github/dependabot.yml`,
or `CODEOWNERS` file. Those controls are described below as implementation and
learning targets, not as locally deployed files. Demonstration fixtures must
never contain real credentials.

## Security architecture

```text
Developer → Feature branch → Pull request
                         ├── CodeQL
                         ├── Dependency Review
                         └── Secret Scanning / Push Protection
                                      ↓
                              GitHub Actions checks
                                      ↓
                            Rulesets and PR governance
                              ├── Merge eligible
                              └── Remediation
                                      ↓
                         Vulnerability management and reporting
```

| Layer | Objective | Control |
|---|---|---|
| Source code | Find insecure code | CodeQL |
| Dependencies | Find vulnerable packages | Dependabot |
| Dependency changes | Evaluate new packages | Dependency Review |
| Credentials | Detect exposed secrets | Secret Scanning |
| Credential prevention | Block supported secrets | Push Protection |
| CI/CD | Protect pipeline execution | Actions hardening |
| Governance | Enforce secure development | Rulesets and CODEOWNERS |
| Remediation | Fix and verify findings | Triage runbook |
| Reporting | Measure posture | Remediation metrics |

## CodeQL and Actions security

An advanced CodeQL workflow should support push, pull-request, scheduled, and
manual runs, Python analysis, and security-extended queries. Use least
privilege permissions:

```yaml
permissions: {}

jobs:
  codeql:
    permissions:
      contents: read
      actions: read
      security-events: write
```

The workflow token can then check out code, read required Actions metadata, and
upload analysis results. Do not run conflicting default and advanced CodeQL
configurations for the same repository.

When evaluating a pull request, distinguish workflow status, code-scanning
result, ruleset evaluation, and merge eligibility. A scanner detects findings;
a required check or ruleset enforces policy.

### SQL injection finding

The training finding is `py/sql-injection` (CWE-89) in `app/routes/users.py`.
The root cause is user input incorporated into dynamic SQL.

```python
# Unsafe
query = f"SELECT id, name, email FROM users WHERE name LIKE '%{name}%'"
connection.execute(query)

# Safe: separate SQL syntax from user data
query = "SELECT id, name, email FROM users WHERE name LIKE ?"
connection.execute(query, (f"%{name}%",))
```

The source is where untrusted input enters, the sink is the SQL operation, and
data flow is the path between them. Remediation is:

```text
Detect → Understand → Prioritize → Remediate → Test → Rescan → Verify closure
```

Do not suppress an alert without understanding and fixing the source-to-sink
data flow.

## Dependency security and supply chain

Dependabot monitors direct and transitive dependencies, identifies known
vulnerabilities, and can propose security or version updates. Dependency Review
evaluates dependency changes introduced by a pull request.

| Control | Purpose |
|---|---|
| Dependency Graph | Dependency inventory |
| Dependabot alerts | Vulnerability detection |
| Dependabot security updates | Automated remediation assistance |
| Dependency Review | Pull-request change evaluation |
| SBOM | Component inventory |
| Artifact attestation | Verifiable build provenance |

Illustrative root `pip` configuration:

```yaml
version: 2
updates:
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"
    open-pull-requests-limit: 5
    labels: ["dependencies", "security"]
```

Always inspect updater logs and manifest discovery. A previous run reported
`dependency_file_not_found` / `No files found in /` even though the repository
had a root `requirements.txt`.

For each alert, check the package, installed and vulnerable versions, patched
version, direct/transitive status, runtime relevance, breaking-change risk, and
test results. Validate locally with:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
pytest -v
```

SBOMs may use SPDX or CycloneDX. Artifact attestations provide build
provenance. Action pinning, dependency policy, and artifact verification
protect the supply chain beyond dependency alerting.

## Secret Scanning and Push Protection

Secret Scanning is detective; Push Protection is preventive. Use only safe test
patterns in demonstrations:

```text
Secret committed → Scan → Alert → Investigate → Revoke/rotate
→ Remove exposure → Verify and close
```

For a real credential: revoke or rotate it immediately, investigate use and
downstream services, remove it from the file and appropriate Git history,
confirm it is invalid, and preserve verification evidence. Deleting a value in
a later commit does not invalidate it.

For a blocked push, identify the introducing commit, edit or remove the value,
amend the commit, and continue the rebase:

```sh
git log --oneline --all
git log --oneline --all -- path/to/file
git rebase -i COMMIT_HASH^
git add -- path/to/file
git commit --amend --no-edit
git rebase --continue
```

Use `--force-with-lease` only when necessary and after considering
collaborators; never blindly force-push a shared branch.

## GitHub Actions hardening

- Set workflow and job permissions to least privilege.
- Pass secrets through environment variables and never print them.
- Prefer short-lived OIDC credentials to long-lived cloud keys.
- Treat pull-request data as untrusted and avoid shell interpolation.
- Review third-party action source, maintenance, permissions, and provenance;
  full-length commit-SHA pinning is an immutable reference.
- Review runner, cache, and artifact isolation.
- Avoid executing untrusted pull-request code in privileged
  `pull_request_target` workflows.

```yaml
# Unsafe
- run: echo "${{ github.event.pull_request.title }}"

# Safer
- name: Process pull request title
  env:
    PR_TITLE: ${{ github.event.pull_request.title }}
  run: printf '%s\n' "$PR_TITLE"
```

## Governance and enterprise reference architecture

Branch protection and rulesets enforce policy; CODEOWNERS identifies ownership.
Rulesets may require pull requests, status checks, code-scanning thresholds, no
branch deletion, and no non-fast-forward updates. Modes are Active, Evaluate,
and Disabled.

A pull-request rule with zero required approvals is not independent review. A
single-owner repository may make Code Owner review impractical. Controls must
be enforceable and operationally workable.

| Tier | Classification | Example |
|---|---|---|
| 1 | Critical production | Payment and identity systems |
| 2 | Business application | Internal business platforms |
| 3 | Engineering tool | Developer tooling |
| 4 | Experimental | Proofs of concept |

Illustrative profiles are Baseline Security, High Assurance Security, and
Approved Exception. Enterprise Security Teams define standards, Organization
Owners apply policies, Security Managers monitor risk, Repository
Administrators maintain settings, and Engineering Teams remediate findings.

Security configurations manage feature enablement at scale; organization
rulesets manage governance. Security Overview and Security Campaigns provide
centralized visibility where the required GitHub capabilities exist.

This is a personal public repository. Enterprise configurations, organization
policies, and centralized reporting are reference architecture, not deployed
enterprise controls here.

## Triage, remediation, and reporting

```text
Alert intake → Validate → Prioritize → Assign ownership → Remediate
→ Verify → Close → Report and measure
```

Prioritize using severity plus exploitability, known exploitation, internet
exposure, business criticality, data sensitivity, reachability, and
compensating controls. An illustrative internal model is:

```text
Risk score = Severity × Exposure × Business impact
```

| Priority | Training target |
|---|---|
| Critical | 24–72 hours |
| High | 7 calendar days |
| Medium | 30 calendar days |
| Low | 90 calendar days |

```text
MTTR = total remediation time / resolved alerts
SLA compliance = alerts resolved within SLA / resolved alerts × 100
Remediation rate = alerts resolved / (opening backlog + new alerts) × 100
Reopened rate = reopened alerts / closed alerts × 100
```

An exception records alert ID, business justification, risk assessment,
compensating controls, approver, expiry, and planned remediation date. Closure
alone does not prove risk elimination; retain evidence and rescan.

The [monthly security report template](docs/monthly-security-report-template.md)
contains reporting period, scope, executive summary, CodeQL/Dependabot/secret
counts by severity, MTTR, SLA compliance, backlog, reopened rate, overdue
alerts, key risks, exceptions, and recommended actions.

## Fifteen-day learning path

| Day | Focus |
|---:|---|
| 1 | Repository setup, threat modeling, security architecture, CODEOWNERS, and `SECURITY.md`. |
| 2 | Security settings, Dependency Graph, Dependabot, Secret Scanning, Push Protection, and governance. |
| 3 | FastAPI, SQLite, REST, pytest, and CodeQL advanced setup. |
| 4 | CodeQL findings, source/sink/data flow, and SQL injection remediation. |
| 5 | Pull-request gates, code-scanning results, rulesets, and merge eligibility. |
| 6 | SCA, direct/transitive dependencies, Dependabot configuration, and manifest troubleshooting. |
| 7 | Dependency alert triage, patched versions, compatibility, and testing. |
| 8 | Secret Scanning, safe demos, credential investigation, rotation, and response. |
| 9 | Push Protection, blocked pushes, history rewriting, and safe remediation. |
| 10 | Actions permissions, secrets, script injection, triggers, runners, artifacts, and OIDC. |
| 11 | Dependency Review, SBOM, SPDX, CycloneDX, provenance, attestations, and action pinning. |
| 12 | Branch protection, rulesets, checks, CODEOWNERS, bypasses, and review policy. |
| 13 | Enterprise profiles, tiers, security configurations, organization rulesets, and reporting. |
| 14 | Triage, risk prioritization, SLAs, exceptions, metrics, and monthly reporting. |
| 15 | Final validation, portfolio presentation, interview preparation, and trade-offs. |

## Quick revision and principles

| Concept | Key point |
|---|---|
| SAST / SCA | Find insecure source code / vulnerable third-party components |
| CodeQL | Semantic code analysis using queries |
| Dependabot | Dependency alerts and update PRs |
| Dependency Review | Evaluates dependency changes in PRs |
| Secret Scanning / Push Protection | Detects / blocks supported credentials |
| SBOM / SPDX / CycloneDX | Component inventory and supply-chain formats |
| Attestation | Verifiable artifact provenance |
| `GITHUB_TOKEN` / least privilege | Workflow authentication / minimum permissions |
| OIDC | Short-lived identity federation |
| CODEOWNERS / Rulesets | Ownership / enforceable governance |
| Security Overview / Campaigns | Central visibility / remediation coordination |
| MTTR / SLA compliance | Remediation speed / within-target percentage |

Security has five complementary functions: prevention, detection, response,
verification, and measurement. Scanning is not enforcement; configure required
checks or rulesets. Alert closure is not risk elimination. Security must span
development, review, dependencies, CI/CD, release, remediation, and reporting,
with ownership, SLAs, exceptions, escalation, and accountability.

## Troubleshooting lessons

| Issue | Lesson |
|---|---|
| CodeQL SARIF upload error | Check for conflicting default and advanced configurations. |
| Code-scanning pending | Workflow completion and security-result processing differ. |
| Dependabot manifest error | Inspect updater logs and repository contents. |
| Docker runner issue | Investigate runner environment and Docker socket permissions. |
| Workflow permissions | Minimize defaults and grant only required job permissions. |
| Secret push blocked | Remove it from the introducing commit and rotate real credentials. |
| Ruleset-blocked PR | Inspect required checks, scan results, and review rules. |
| Code Owner limitation | Ensure the reviewer arrangement is workable. |

General approach: read the exact error, identify the failed layer, inspect logs
or settings, verify configuration and runtime state separately, apply a targeted
correction, rerun, and record the root cause and remediation.

## Documentation

- [Security policy](SECURITY.md)
- [Threat model](docs/threat-model.md)
- [Security architecture](docs/security-architecture.md)
- [CodeQL findings](docs/codeql-findings.md)
- [Repository security baseline](docs/repository-security-baseline.md)
- [GitHub Actions security review](docs/github-actions-security-review.md)
- [Supply-chain security](docs/supply-chain-security.md)
- [Repository governance](docs/repository-governance.md)
- [Enterprise GHAS architecture](docs/enterprise-ghas-architecture.md)
- [Enterprise security policy matrix](docs/enterprise-security-policy-matrix.md)
- [Security alert triage runbook](docs/security-alert-triage-runbook.md)
- [Remediation SLAs and metrics](docs/remediation-sla-and-metrics.md)
- [Monthly security report template](docs/monthly-security-report-template.md)

## Final validation checklist

- [ ] Application starts, tests pass, requirements are documented, and the repository structure is accurate.
- [ ] SQL injection remediation is present, documented, tested, and rescanned.
- [ ] Advanced CodeQL uses least privilege and pull-request requirements are verified.
- [ ] Dependabot manifest discovery, alerts, update PRs, and Dependency Review are validated.
- [ ] Secret Scanning, Push Protection, safe demonstrations, and credential remediation are verified.
- [ ] Actions permissions, triggers, injection risks, third-party actions, runners, caches, artifacts, and OIDC are reviewed.
- [ ] Rulesets, PR requirements, CODEOWNERS, bypass policies, and required checks are workable.
- [ ] Triage runbook, remediation SLAs, metric definitions, and monthly report template are available.
- [ ] Enterprise architecture limitations are documented.

## Limitations and future enhancements

This is a practical learning lab, not a complete enterprise GHAS deployment.
Future work is to verify repository Secret Scanning and Push Protection, resolve
the Dependabot manifest issue, strengthen Actions supply-chain controls, enforce
Dependency Review where intended, add SBOM generation and artifact attestation,
validate remediation with actual findings, add authentication and authorization,
add container/IaC scanning if needed, and explore organization-level GHAS in an
appropriate organization.

## Disclaimer and status

Intentionally vulnerable examples are used only for controlled security testing
and remediation. The learning implementation is complete in scope; final
operational verification and portfolio polish remain subject to the checklist.
