ORGANIZATION_NAME = "Nordic Enterprise Solutions AB"
TOOL_VERSION = "1.1.0"

# Simulated accounts for the security audit
users = [
# 
    {
        "username": "anna.andersson",
        "role": "user",
        "mfa_enabled": True,
        "days_since_login": 12,
        "failed_logins": 0,
        "enabled": True
    },
    {
        "username": "erik.johansson",
        "role": "user",
        "mfa_enabled": False,
        "days_since_login": 4,
        "failed_logins": 2,
        "enabled": True
    },
    {
        "username": "admin.svensson",
        "role": "admin",
        "mfa_enabled": False,
        "days_since_login": 3,
        "failed_logins": 8,
        "enabled": True
    },
    {
        "username": "maria.nilsson",
        "role": "user",
        "mfa_enabled": True,
        "days_since_login": 120,
        "failed_logins": 1,
        "enabled": True
    },
    {
        "username": "admin.lindberg",
        "role": "admin",
        "mfa_enabled": True,
        "days_since_login": 45,
        "failed_logins": 0,
        "enabled": True
    },
    {
        "username": "peter.karlsson",
        "role": "user",
        "mfa_enabled": True,
        "days_since_login": 2,
        "failed_logins": 6,
        "enabled": True
    },
    {
        "username": "former.employee",
        "role": "user",
        "mfa_enabled": False,
        "days_since_login": 180,
        "failed_logins": 0,
        "enabled": False
    },
    {
        "username": "service.operator",
        "role": "user",
        "mfa_enabled": True,
        "days_since_login": 1,
        "failed_logins": 0,
        "enabled": True
    }
]

# Account counters
enabled_accounts = 0
disabled_accounts = 0
compliant_accounts = 0
accounts_with_findings = 0

# Finding counters
critical_findings = 0
high_findings = 0
medium_findings = 0

print("\nACCOUNT SECURITY AUDIT")
print(f"Organization: {ORGANIZATION_NAME}")
print(f"Version: {TOOL_VERSION}")

for user in users:
    print(f"\nUsername: {user['username']}")
    print(f"Role: {user['role']}")
    print(f"Account enabled: {user['enabled']}")

    if not user["enabled"]:
        print("INFORMATIONAL: Account disabled")
        disabled_accounts += 1
    else:
        enabled_accounts += 1
        findings = []

        # Check MFA and assign severity based on role
        if not user["mfa_enabled"]:
            if user["role"] == "admin":
                findings.append("CRITICAL: Admin without MFA")
                critical_findings += 1
            else:
                findings.append("HIGH: User without MFA")
                high_findings += 1

        # Check administrator inactivity
        if user["role"] == "admin" and user["days_since_login"] >= 30:
            findings.append("HIGH: Inactive admin account")
            high_findings += 1

        # Check general account inactivity
        if user["days_since_login"] >= 90:
            findings.append("MEDIUM: Inactive for 90 days or more")
            medium_findings += 1

        # Check failed login attempts
        if user["failed_logins"] >= 5:
            findings.append("MEDIUM: Too many failed logins")
            medium_findings += 1

        # Display the result for this enabled account
        if len(findings) == 0:
            compliant_accounts += 1
            print("COMPLIANT: No policy violations found")
        else:
            accounts_with_findings += 1

            for finding in findings:
                print(f"- {finding}")

    print("-------------------------")

# Display the audit summary
total_findings = critical_findings + high_findings + medium_findings

print("\nAUDIT SUMMARY")
print(f"Total accounts: {len(users)}")
print(f"Enabled accounts: {enabled_accounts}")
print(f"Disabled accounts: {disabled_accounts}")
print(f"Compliant enabled accounts: {compliant_accounts}")
print(f"Enabled accounts with findings: {accounts_with_findings}")
print(f"Critical findings: {critical_findings}")
print(f"High findings: {high_findings}")
print(f"Medium findings: {medium_findings}")
print(f"Total security findings: {total_findings}")
if total_findings > 0:
    print("\nRecommendation: Manual review required.")
else:
    print("\nNo security deviations found in enabled accounts.")
    
