
# SecureDev GHAS Lab

A hands-on implementation of GitHub Advanced Security
and DevSecOps practices using a Python FastAPI application.

## Objectives

- Implement GitHub Code Security using CodeQL.
- Configure Dependabot for dependency security.
- Enable secret scanning and push protection.
- Secure GitHub Actions workflows.
- Establish repository governance and security ownership.
- Demonstrate vulnerability detection and remediation.

## Technology Stack

- Python
- FastAPI
- GitHub Actions
- GitHub CodeQL
- Dependabot
- GitHub Secret Scanning
- Docker

## Project Status

Day 1: Repository setup and security architecture completed.

## Security Documentation

- [Threat Model](docs/threat-model.md)
- [Security Architecture](docs/security-architecture.md)
- [Security Policy](SECURITY.md)

## CodeQL Workflow Permissions

The CodeQL workflow uses least-privilege `GITHUB_TOKEN` permissions. The
workflow defaults to no permissions, while the `codeql` job grants only the
access it needs:

```yaml
permissions: {}

jobs:
  codeql:
    permissions:
      contents: read
      actions: read
      security-events: write
```

- `contents: read` allows the workflow to check out repository code.
- `actions: read` allows CodeQL to read required GitHub Actions data.
- `security-events: write` allows CodeQL to upload analysis results.

Keeping the default permissions empty limits the workflow's token access and
reduces the impact of an accidental or malicious change to a workflow step.

## Secure Handling of Secrets

GitHub Actions supports several types of secrets:

- Repository secrets
- Environment secrets
- Organization secrets

For example, a workflow might need a token to authenticate to an external
service.

### Unsafe pattern

```yaml
- name: Authenticate
  run: |
    echo "Token is ${{ secrets.API_TOKEN }}"
```

This unnecessarily places the secret in the shell command and risks exposing
it through logs or command processing.

### Safer pattern

```yaml
- name: Authenticate
  env:
    API_TOKEN: ${{ secrets.API_TOKEN }}
  run: |
    some-cli login --token "$API_TOKEN"
```

The secret is passed through an environment variable rather than interpolated
directly into the shell script.

Important rules:

1. Never print secrets using `echo`, `printenv`, or debugging statements.
2. Never put credentials directly in workflow YAML.
3. Avoid passing secrets to third-party actions unless necessary and trusted.
4. Scope secrets to the job or step that needs them.
5. Prefer short-lived credentials and OIDC federation over long-lived cloud
   access keys where supported.

## Resolving Push Protection Blocks

GitHub push protection can reject a push when a commit being pushed contains a detected secret. Deleting the file in a later commit does not remove its contents from the earlier commit; rewrite the commit that introduced the content.

### Find the commit hash

List commits with their abbreviated hashes and messages:

```sh
git log --oneline --all
```

The hash is the first value on each line. To narrow the list to commits that changed a particular file, use:

```sh
git log --oneline --all -- path/to/file
```

### Rewrite the commit

Start with a clean working tree and make sure you are on the branch whose push was blocked:

```sh
git status
git branch --show-current
```

Start an interactive rebase from the parent of the commit containing the flagged content. Replace `COMMIT_HASH` with the hash found above:

```sh
git rebase -i COMMIT_HASH^
```

In the editor, change `pick` to `edit` on the line for that commit, then save and close the editor. When the rebase pauses, either edit the file to replace the detected value with a harmless placeholder and stage it, or remove the file from that commit:

```sh
git add -- path/to/file
```

Or, to remove the file:

```sh
git rm -- path/to/file
```

Amend the paused commit and continue replaying the later commits:

```sh
git commit --amend --no-edit
git rebase --continue
```

Resolve any conflicts before continuing. Check the resulting branch and retry the push:

```sh
git status
git log --oneline --all -- path/to/file
git push -u origin BRANCH_NAME
```

Replace `BRANCH_NAME` with the branch name. If the branch already exists on the remote and the rewritten commits were previously published, coordinate with collaborators before updating it; a history rewrite may require `git push --force-with-lease`. Do not use a force push on a shared branch without coordination. If the detected value is a real credential, revoke or rotate it as well; rewriting Git history does not invalidate a credential.

## Disclaimer

This repository is a security learning lab.
Intentionally vulnerable examples will be used only
for controlled security testing and remediation.
