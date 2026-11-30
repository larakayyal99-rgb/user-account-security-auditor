# User Account Security Auditor

## Project Description

This is a Python project I built during my cybersecurity studies. It checks simulated user accounts against security rules and prints a report for each account, followed by a summary.

I used this project to practise lists, dictionaries, loops, conditions and counters in a security-related scenario.

## Business Purpose

Account reviews can help identify missing security controls and accounts that need attention. This program demonstrates how some of these checks can be automated instead of reviewing each account manually.

The scenario uses fictional accounts for Nordic Enterprise Solutions AB.

## Features

- Checks whether enabled accounts have MFA.
- Applies different rules to administrators and regular users.
- Identifies inactive accounts and elevated failed login counts.
- Reports multiple findings for the same account.
- Excludes disabled accounts from security checks.
- Summarizes accounts and findings by severity.

## Requirements

- Python 3.
- No external Python packages are required.

I developed and ran the project on Windows using VS Code and PowerShell.

## Installation and Execution

Download the project and open a terminal in the project folder.

Run:

```powershell
python account_auditor.py
```

The account data is stored in the `users` list inside `account_auditor.py`. No connection to an external system is needed.

## Security Rules

The following rules and severity levels are defined for this exercise.

| Condition | Severity |
|---|---|
| Enabled admin account without MFA | CRITICAL |
| Enabled regular user account without MFA | HIGH |
| Enabled admin account inactive for at least 30 days | HIGH |
| Any enabled account inactive for at least 90 days | MEDIUM |
| Any enabled account with at least five failed logins | MEDIUM |

Disabled accounts receive an INFORMATIONAL message. They are excluded from the other checks and from the total security findings.

An enabled account with no findings is marked COMPLIANT.

The checks are independent where several rules can apply. For example, an admin account inactive for 90 days receives both the admin inactivity finding and the general inactivity finding.

## Programming Logic

The program stores the accounts in a list of dictionaries. Each dictionary contains:

- `username`
- `role`
- `mfa_enabled`
- `days_since_login`
- `failed_logins`
- `enabled`

A `for` loop goes through each account. An `if` statement first checks whether the account is disabled. Otherwise, the program creates an empty `findings` list and evaluates the security rules.

Separate `if` statements allow the program to report more than one finding for an account. An `if/else` structure assigns the appropriate severity for missing MFA based on the account role.

Counters track accounts and findings separately. This matters because one account can have several findings.

## Testing

I tested the program by changing the simulated account values, running it and comparing the output with the expected behaviour. I restored the original account data after testing.

| Test | Expected result | Result |
|---|---|---|
| Enable MFA for `erik.johansson` | Missing MFA finding disappears and the account becomes compliant | Passed |
| Enable MFA for `admin.svensson` | Critical MFA finding disappears, but the failed login finding remains | Passed |
| Compare four and five failed logins on an otherwise compliant account | No finding at four; MEDIUM finding at five | Passed |
| Compare 29 and 30 days of inactivity for `admin.lindberg` | No inactivity finding at 29; HIGH finding at 30 | Passed |
| Disable `admin.svensson` | Only an informational message; other checks are skipped | Passed |
| Add an enabled admin with MFA, two days since login and three failed logins | New account is included automatically and marked compliant | Passed |

With the original data restored, the summary is:

| Summary | Result |
|---|---:|
| Total accounts | 8 |
| Enabled accounts | 7 |
| Disabled accounts | 1 |
| Compliant enabled accounts | 2 |
| Enabled accounts with findings | 5 |
| Critical findings | 1 |
| High findings | 2 |
| Medium findings | 3 |
| Total security findings | 6 |

There are five affected accounts and six findings because `admin.svensson` has two findings.

## Security Considerations

All account information is fictional. The program reads local data and does not connect to Active Directory, Microsoft Entra ID or any real accounts.

It does not change account settings, permissions or MFA status.

Findings indicate that an account matches a defined rule. They do not prove that an account has been compromised. For example, several failed logins may require investigation but do not confirm an attack.

COMPLIANT means that an account passed the checks implemented in this program. It does not mean that the account is completely secure.

## AI-Assisted Development

I used AI as a learning aid to explain Python concepts and help troubleshoot errors while building this project step by step.

During development, I corrected indentation errors, added counters and combined the checks into one report per account. I practised using separate conditions so that multiple findings could be reported for the same account.

I checked the program by changing simulated values and comparing the results with the expected output. This included checking boundary values and making sure disabled accounts were excluded from the security checks.


## Limitations

- The data is entered manually and is not updated automatically.
- The program cannot verify actual MFA settings or login activity.
- It assumes that all required fields exist and contain the expected data types.
- The rules and severity levels belong to a fictional exercise.
- The report supports manual review and is not a complete security assessment.

## Future Improvements

- Load account data from CSV or JSON.
- Validate missing fields and incorrect data types.
- Export the audit report to a file.
- Add automated tests for the rules and counters.
<<<<<<< HEAD
=======
## Version 1.1.0

- Added the organization name and tool version to the report.
- Added a manual review recommendation when security findings exist.
- Added a message when no security deviations are found in enabled accounts.
>>>>>>> dc3c682 (Add organization information and audit recommendations)
