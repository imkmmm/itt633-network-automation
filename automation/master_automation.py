
from netmiko import ConnectHandler
from getpass import getpass
from datetime import datetime
from pathlib import Path
import csv
import os
import re

routers = {
    "R1": {
        "ip": "10.0.0.1",
        "neighbors": ["2.2.2.2", "3.3.3.3"],
        "routes": ["192.168.20.0/24", "192.168.30.0/24"]
    },
    "R2": {
        "ip": "10.0.0.2",
        "neighbors": ["1.1.1.1", "3.3.3.3"],
        "routes": ["192.168.10.0/24", "192.168.30.0/24"]
    },
    "R3": {
        "ip": "10.0.0.3",
        "neighbors": ["1.1.1.1", "2.2.2.2"],
        "routes": ["192.168.10.0/24", "192.168.20.0/24"]
    }
}

pcs = {
    "PC1": "192.168.10.10",
    "PC2": "192.168.20.10",
    "PC3": "192.168.30.10"
}

username = input("SSH Username: ")
password = getpass("SSH Password: ")

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
folder = Path("reports") / timestamp
folder.mkdir(parents=True, exist_ok=True)
os.chmod(folder, 0o700)

ospf_results = []
ping_results = []

print("\n===== ITT633 MASTER AUTOMATION =====")

for name, info in routers.items():
    print(f"\nConnecting to {name}...")

    device = {
        "device_type": "cisco_ios",
        "host": info["ip"],
        "username": username,
        "password": password
    }

    try:
        with ConnectHandler(**device) as conn:
            print(f"[CONNECTED] {name}")

            # 1. Verify OSPF
            neighbors = conn.send_command("show ip ospf neighbor")
            routes = conn.send_command("show ip route ospf")
            protocols = conn.send_command("show ip protocols")

            full_neighbors = set(re.findall(
                r"(?m)^\s*(\d+(?:\.\d+){3})\s+\d+\s+FULL/\S+",
                neighbors
            ))

            ospf_ok = 'Routing Protocol is "ospf 1"' in protocols

            neighbor_ok = all(
                rid in full_neighbors
                for rid in info["neighbors"]
            )

            route_ok = all(
                re.search(
                    r"(?m)^O\s+" + re.escape(net) + r"\s",
                    routes
                )
                for net in info["routes"]
            )

            ospf_status = (
                "PASS" if ospf_ok and neighbor_ok and route_ok
                else "FAIL"
            )

            print(f"OSPF Verification: {ospf_status}")

            ospf_results.append({
                "Router": name,
                "Process": "PASS" if ospf_ok else "FAIL",
                "Neighbors": "PASS" if neighbor_ok else "FAIL",
                "Routes": "PASS" if route_ok else "FAIL",
                "Overall": ospf_status
            })

            # 2. Test connectivity
            for pc_name, pc_ip in pcs.items():
                try:
                    output = conn.send_command(
                        f"ping {pc_ip} repeat 3 timeout 2",
                        read_timeout=30
                    )

                    match = re.search(
                        r"Success rate is (\d+) percent",
                        output
                    )

                    if match:
                        rate = int(match.group(1))
                        status = (
                            "PASS" if rate == 100
                            else "PARTIAL" if rate > 0
                            else "FAIL"
                        )
                    else:
                        rate = ""
                        status = "ERROR"

                except Exception as error:
                    print(f"Ping error: {error}")
                    rate = ""
                    status = "ERROR"

                print(f"{name} -> {pc_name}: {status}")

                ping_results.append({
                    "Router": name,
                    "Destination": pc_name,
                    "IP": pc_ip,
                    "Success Rate": rate,
                    "Status": status
                })

            # 3. Backup configuration
            config = conn.send_command(
                "show running-config",
                read_timeout=60
            )

            if "hostname " not in config:
                print(f"[WARNING] {name} backup needs checking")
            else:
                backup_file = folder / f"{name}_backup.txt"
                backup_file.write_text(config)
                os.chmod(backup_file, 0o600)
                print(f"[BACKUP SAVED] {name}")

    except Exception as error:
        print(f"[ERROR] {name}: {error}")

        ospf_results.append({
            "Router": name,
            "Process": "ERROR",
            "Neighbors": "ERROR",
            "Routes": "ERROR",
            "Overall": "ERROR"
        })

        for pc_name, pc_ip in pcs.items():
            ping_results.append({
                "Router": name,
                "Destination": pc_name,
                "IP": pc_ip,
                "Success Rate": "",
                "Status": "ERROR"
            })

# 4. Save CSV reports
def save_csv(filename, fields, rows):
    with open(folder / filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

save_csv(
    "ospf_report.csv",
    ["Router", "Process", "Neighbors", "Routes", "Overall"],
    ospf_results
)

save_csv(
    "connectivity_report.csv",
    ["Router", "Destination", "IP", "Success Rate", "Status"],
    ping_results
)

ospf_pass = sum(
    row["Overall"] == "PASS" for row in ospf_results
)

ping_pass = sum(
    row["Status"] == "PASS" for row in ping_results
)

print("\n===== FINAL SUMMARY =====")
print(f"OSPF: {ospf_pass}/{len(ospf_results)} PASS")
print(f"Connectivity: {ping_pass}/{len(ping_results)} PASS")
print(f"Reports saved in: {folder}")
print("Automation completed!")

