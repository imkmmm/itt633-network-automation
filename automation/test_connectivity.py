
from netmiko import ConnectHandler
from getpass import getpass
from datetime import datetime
import csv
import re

routers = {
    "R1": "10.0.0.1",
    "R2": "10.0.0.2",
    "R3": "10.0.0.3"
}

pcs = {
    "PC1": "192.168.10.10",
    "PC2": "192.168.20.10",
    "PC3": "192.168.30.10"
}

username = input("SSH Username: ")
password = getpass("SSH Password: ")

results = []

for router_name, router_ip in routers.items():

    print(f"\nConnecting to {router_name}...")

    device = {
        "device_type": "cisco_ios",
        "host": router_ip,
        "username": username,
        "password": password
    }

    try:
        with ConnectHandler(**device) as conn:

            print(f"[CONNECTED] {router_name}")

            for pc_name, pc_ip in pcs.items():

                print(f"Testing {router_name} -> {pc_name}...")

                output = conn.send_command(
                    f"ping {pc_ip} repeat 3 timeout 2",
                    read_timeout=30
                )

                match = re.search(
                    r"Success rate is (\d+) percent",
                    output
                )

                if match:
                    success_rate = int(match.group(1))
                    status = (
                        "PASS" if success_rate == 100
                        else "PARTIAL" if success_rate > 0
                        else "FAIL"
                    )
                else:
                    success_rate = 0
                    status = "ERROR"

                print(f"[{status}] {success_rate}%")

                results.append({
                    "Router": router_name,
                    "Destination": pc_name,
                    "Destination IP": pc_ip,
                    "Success Rate": success_rate,
                    "Status": status
                })

    except Exception as error:
        print(f"[ERROR] {router_name}: {error}")

filename = "connectivity_results.csv"

with open(filename, "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "Router",
            "Destination",
            "Destination IP",
            "Success Rate",
            "Status"
        ]
    )

    writer.writeheader()
    writer.writerows(results)

print("\n=== TESTING COMPLETED ===")
print(f"Timestamp: {datetime.now()}")
print(f"Results saved to {filename}")
