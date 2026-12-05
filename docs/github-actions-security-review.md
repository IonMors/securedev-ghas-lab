# GitHub Actions Security Review

## 1. Token Permissions
- Explicit GITHUB_TOKEN permissions
- Least privilege
- Job-level permissions

## 2. Secrets Management
- No hardcoded credentials
- Secrets passed through environment variables
- No secret logging
- Minimum secret exposure

## 3. Script Injection
- Untrusted GitHub context values identified
- No direct expression interpolation in shell scripts
- Inputs handled as data

## 4. Third-party Actions
- Official action source verified
- Full commit SHA pinning
- Unnecessary actions avoided

## 5. Workflow Triggers
- pull_request used for PR validation
- pull_request_target avoided unless necessary
- Untrusted code not executed in privileged workflows

## 6. Runner and Artifact Security
- Runner isolation considered
- Artifacts treated as untrusted where appropriate
- Sensitive data not unnecessarily persisted

## 7. Findings and Remediation
Document identified risks, changes and validation results.