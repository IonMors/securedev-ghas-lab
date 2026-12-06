# Security Alert Triage Runbook

## 1. Purpose
Define a consistent process for investigating and remediating
security alerts.

## 2. Alert Sources
- GitHub CodeQL
- Dependabot
- Secret scanning
- Dependency Review
- GitHub Actions security findings

## 3. Triage Workflow
1. Intake
2. Validate
3. Prioritize
4. Assign
5. Remediate
6. Verify
7. Close and report

## 4. Triage Record
For every alert, capture:
- Alert ID
- Repository
- Alert type
- Title and affected component
- Severity
- Exploitability
- Exposure
- Business impact
- Assigned owner
- Detection date
- Target remediation date
- Current status
- Resolution evidence

## 5. Exception Management
- Business justification
- Compensating controls
- Approver
- Expiry date
- Planned remediation date

## 6. Verification
- Re-run the relevant security scan
- Run application tests
- Confirm the vulnerability is resolved
- Record evidence before closing
