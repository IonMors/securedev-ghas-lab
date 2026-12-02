# CodeQL Finding — SQL Injection

**Finding:** SQL query built from user-controlled sources  
**Query ID:** `py/sql-injection`  
**CWE:** CWE-89  
**Severity:** High  
**Affected file:** `app/routes/users.py`

## Root Cause

The API accepted user-controlled input through a query parameter and interpolated it directly into a SQL statement using an f-string. The resulting query was passed to SQLite for execution.

## Security Impact

An attacker could manipulate the SQL query logic and potentially access records beyond the intended search results.

## Remediation

Replaced dynamic SQL construction with a parameterized query using a placeholder and a separately supplied parameter tuple.

## Validation

- Confirmed the vulnerable pattern was detected by CodeQL.
- Updated the query to use parameter binding.
- Verified application tests.
- Re-ran CodeQL analysis to confirm the alert was resolved.

## Learning

CodeQL's source-to-sink data-flow analysis helped identify how user input reached a database execution operation without safe parameterization.