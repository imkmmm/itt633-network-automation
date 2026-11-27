
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException
from getpass import getpass
from datetime import datetime
import csv

# ITT633 - TC10: SSH Failure Reporting Test
# R1: intentionally invalid password
# R2 and R3: valid password
# Read-only test: no configuration changes

routers = {
    "R1": "10.0.0.1",
    "R2": "10.0.0.2",
    "R3": "10.0.0.3"
}

username = "netadmin"

valid_password = getpass("Enter VALID SSH password: ")
invalid_password = getpass("Enter WRONG password for R1: ")

results = []

print("\n=== TC10: SSH FAILURE REPORTING TEST ===")

for name, ip in routers.items():

    print(f"\nTesting {name} ({ip})...")

    password = (
        invalid_password if name == "R1"
        else valid_password
    )

    device = {
        "device_type": "cisco_ios",
        "host": ip,
        "username": username,
        "password": password,
        "fast_cli": False
    }

    expected = "AUTH_FAILED" if name == "R1" else "CONNECTED"

    actual = "ERROR"

    try:
        with ConnectHandler(**device) as conn:
            conn.send_command("show ip interface brief")
            actual = "CONNECTED"
            print(f"[CONNECTED] {name}: SSH successful")

    except NetmikoAuthenticationException:
        actual = "AUTH_FAILED"
        print(f"[AUTH FAILED] {name}: Invalid SSH credentials")

    except Exception as error:
        actual = "ERROR"
        print(f"[ERROR] {name}: {type(error).__name__}: {error}")

    status = "PASS" if actual == expected else "FAIL"

    print(f"[TEST {status}] {name}")
    print("Continuing to next router...")

    results.append({
        "Router": name,
        "IP_Address": ip,
        "Expected": expected,
        "Actual": actual,
        "Test_Result": status
    })

report_file = "tc10_ssh_failure_report.csv"

with open(report_file, "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "Router",
            "IP_Address",
            "Expected",
            "Actual",
            "Test_Result"
        ]
    )

    writer.writeheader()
    writer.writerows(results)

passed = sum(
    result["Test_Result"] == "PASS"
    for result in results
)

print("\n=== TC10 FINAL SUMMARY ===")

for result in results:
    print(
        f"{result['Router']}: "
        f"{result['Actual']} - {result['Test_Result']}"
    )

print(f"\nTest Cases Passed: {passed}/3")
print(f"Generated: {datetime.now()}")
print(f"CSV Report: {report_file}")

if passed == 3:
    print("[SUCCESS] SSH failure reporting test completed.")
else:
    print("[FAILED] Review unexpected SSH test results.")
