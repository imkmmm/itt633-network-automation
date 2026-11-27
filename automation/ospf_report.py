
from netmiko import ConnectHandler
from getpass import getpass
from datetime import datetime
from pathlib import Path
import csv
import re

routers = {
    "R1": {
        "ip": "10.0.0.1",
        "neighbors": {
            "2.2.2.2": "FULL/BDR",
            "3.3.3.3": "FULL/DROTHER"
        },
        "routes": ["192.168.20.0/24", "192.168.30.0/24"]
    },
    "R2": {
        "ip": "10.0.0.2",
        "neighbors": {
            "1.1.1.1": "FULL/DR",
            "3.3.3.3": "FULL/DROTHER"
        },
        "routes": ["192.168.10.0/24", "192.168.30.0/24"]
    },
    "R3": {
        "ip": "10.0.0.3",
        "neighbors": {
            "1.1.1.1": "FULL/DR",
            "2.2.2.2": "FULL/BDR"
        },
        "routes": ["192.168.10.0/24", "192.168.20.0/24"]
    }
}

username = input("SSH Username: ")
password = getpass("SSH Password: ")

results = []

for name, info in routers.items():
    print(f"\nChecking {name}...")

    device = {
        "device_type": "cisco_ios",
        "host": info["ip"],
        "username": username,
        "password": password
    }

    try:
        with ConnectHandler(**device) as conn:
            neighbors_output = conn.send_command(
                "show ip ospf neighbor"
            )
            routes_output = conn.send_command(
                "show ip route ospf"
            )
            protocols_output = conn.send_command(
                "show ip protocols"
            )

            found = dict(re.findall(
                r"(?m)^\s*(\d+(?:\.\d+){3})\s+\d+\s+(FULL/\S+)",
                neighbors_output
            ))

            neighbor_ok = all(
                found.get(rid) == state
                for rid, state in info["neighbors"].items()
            )

            routes_ok = all(
                re.search(
                    r"(?m)^O\s+" + re.escape(net) + r"\s",
                    routes_output
                )
                for net in info["routes"]
            )

            process_ok = (
                'Routing Protocol is "ospf 1"'
                in protocols_output
            )

            status = (
                "PASS"
                if neighbor_ok and routes_ok and process_ok
                else "FAIL"
            )

            print(f"OSPF Process: {'PASS' if process_ok else 'FAIL'}")
            print(f"Neighbors: {'PASS' if neighbor_ok else 'FAIL'}")
            print(f"Routing: {'PASS' if routes_ok else 'FAIL'}")
            print(f"Overall: {status}")

            results.append({
                "Router": name,
                "OSPF Process": "PASS" if process_ok else "FAIL",
                "Neighbors": "PASS" if neighbor_ok else "FAIL",
                "Routing": "PASS" if routes_ok else "FAIL",
                "Overall": status
            })

    except Exception as error:
        print(f"[ERROR] {name}: {error}")
        results.append({
            "Router": name,
            "OSPF Process": "ERROR",
            "Neighbors": "ERROR",
            "Routing": "ERROR",
            "Overall": "ERROR"
        })

with open("ospf_verification_report.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=[
        "Router", "OSPF Process", "Neighbors",
        "Routing", "Overall"
    ])
    writer.writeheader()
    writer.writerows(results)

print("\n=== OSPF REPORT ===")
print(f"Generated: {datetime.now()}")

for item in results:
    print(f"{item['Router']}: {item['Overall']}")

# Summarize existing connectivity test results
ping_file = Path("connectivity_results.csv")

if ping_file.exists():
    with ping_file.open(newline="") as file:
        pings = list(csv.DictReader(file))

    passed = sum(
        row["Status"] == "PASS"
        for row in pings
    )
    print(f"Connectivity tests: {passed}/{len(pings)} PASS")
else:
    print("Connectivity report not found")

print("Saved: ospf_verification_report.csv")
