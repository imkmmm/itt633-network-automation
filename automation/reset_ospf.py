
#!/usr/bin/env python3

"""ITT633 - OSPF Reset Script for GNS3 Demonstration"""

import argparse
import csv
import re
import sys
from contextlib import ExitStack
from datetime import datetime
from getpass import getpass
from pathlib import Path

from netmiko import ConnectHandler

# ITT633 GNS3 Router Information
ROUTERS = {
    "R1": {
        "ip": "10.0.0.1",
        "interface": "FastEthernet0/0"
    },
    "R2": {
        "ip": "10.0.0.2",
        "interface": "FastEthernet0/1"
    },
    "R3": {
        "ip": "10.0.0.3",
        "interface": "FastEthernet0/1"
    }
}

OSPF_PATTERN = re.compile(
    r"(?m)^router ospf 1(?:\s|$)"
)

COST_PATTERN = re.compile(
    r"(?m)^\s+ip ospf cost\s+\d+\s*$"
)

PRIORITY_PATTERN = re.compile(
    r"(?m)^\s+ip ospf priority\s+\d+\s*$"
)

ERROR_PATTERN = (
    r"%(?:\s*Invalid input|\s*Error|"
    r"\s*Incomplete command|\s*Ambiguous command)"
)


def mgmt_ok(output, interface, ip):
    for line in output.splitlines():
        columns = line.split()

        if (
            len(columns) >= 6
            and columns[0] == interface
            and columns[1] == ip
        ):
            return (
                columns[-2].lower() == "up"
                and columns[-1].lower() == "up"
            )

    return False


def main():

    parser = argparse.ArgumentParser(
        description="Reset ITT633 GNS3 OSPF for demo"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Back up and preview only"
    )

    args = parser.parse_args()

    print("\n=== ITT633 OSPF DEMO RESET ===")
    print("GNS3 Lab Only")
    print("Removing OSPF process 1, cost and priority")
    print("IP addresses and SSH will remain unchanged")

    username = input("SSH Username: ").strip()
    password = getpass("SSH Password: ")

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    folder = Path("reports") / f"demo_reset_{timestamp}"

    folder.mkdir(parents=True, exist_ok=False)
    folder.chmod(0o700)

    records = []
    connections = {}
    planned = {}

    try:
        with ExitStack() as stack:

            print("\n[1/3] Connecting and backing up routers...")

            for name, info in ROUTERS.items():

                device = {
                    "device_type": "cisco_ios",
                    "host": info["ip"],
                    "username": username,
                    "password": password,
                    "conn_timeout": 10,
                    "auth_timeout": 10
                }

                conn = stack.enter_context(
                    ConnectHandler(**device)
                )

                prompt = conn.find_prompt().strip()

                if prompt != f"{name}#":
                    raise RuntimeError(
                        f"Expected {name}# but got {prompt}"
                    )

                interface_output = conn.send_command(
                    "show ip interface brief"
                )

                if not mgmt_ok(
                    interface_output,
                    info["interface"],
                    info["ip"]
                ):
                    raise RuntimeError(
                        f"{name}: Management interface not ready"
                    )

                running = conn.send_command(
                    "show running-config",
                    read_timeout=60
                )

                if not re.search(
                    rf"(?m)^hostname {re.escape(name)}\s*$",
                    running
                ):
                    raise RuntimeError(
                        f"{name}: Hostname verification failed"
                    )

                iface_config = conn.send_command(
                    "show running-config interface "
                    + info["interface"]
                )

                if not re.search(
                    rf"(?m)^interface "
                    rf"{re.escape(info['interface'])}\s*$",
                    iface_config
                ):
                    raise RuntimeError(
                        f"{name}: Interface config not found"
                    )

                backup = folder / f"{name}_before_reset.txt"

                backup.write_text(
                    running + "\n",
                    encoding="utf-8"
                )

                backup.chmod(0o600)

                print(f"[BACKUP SAVED] {name}")

                planned[name] = {
                    "ospf": bool(OSPF_PATTERN.search(running)),
                    "cost": bool(COST_PATTERN.search(iface_config)),
                    "priority": bool(
                        PRIORITY_PATTERN.search(iface_config)
                    )
                }

                connections[name] = conn

            print("\n[2/3] Proposed configuration removal:")

            for name, settings in planned.items():

                print(f"\n{name}:")
                print(f"  OSPF Process: {settings['ospf']}")
                print(f"  OSPF Cost: {settings['cost']}")
                print(f"  OSPF Priority: {settings['priority']}")

            if args.dry_run:

                print("\nDRY RUN SUCCESS")
                print("Backups saved.")
                print("No router configuration changed.")

                return 0

            confirmation = input(
                "\nType RESET OSPF to proceed: "
            ).strip()

            if confirmation != "RESET OSPF":

                print("Reset cancelled.")
                print("No router configuration changed.")

                return 1

            print("\n[3/3] Resetting OSPF configuration...")

            for name, info in ROUTERS.items():

                conn = connections[name]
                settings = planned[name]

                try:
                    commands = []

                    if settings["ospf"]:
                        commands.append("no router ospf 1")

                    if settings["cost"] or settings["priority"]:

                        commands.append(
                            f"interface {info['interface']}"
                        )

                        if settings["cost"]:
                            commands.append("no ip ospf cost")

                        if settings["priority"]:
                            commands.append("no ip ospf priority")

                        commands.append("exit")

                    if commands:

                        output = conn.send_config_set(
                            commands,
                            error_pattern=ERROR_PATTERN
                        )

                        if re.search(ERROR_PATTERN, output):
                            raise RuntimeError(
                                "IOS rejected reset command"
                            )

                    running_after = conn.send_command(
                        "show running-config",
                        read_timeout=60
                    )

                    iface_after = conn.send_command(
                        "show running-config interface "
                        + info["interface"]
                    )

                    protocols_after = conn.send_command(
                        "show ip protocols"
                    )

                    interface_status = conn.send_command(
                        "show ip interface brief"
                    )

                    still_ospf = (
                        bool(OSPF_PATTERN.search(running_after))
                        or 'Routing Protocol is "ospf 1"'
                        in protocols_after
                    )

                    still_cost = bool(
                        COST_PATTERN.search(iface_after)
                    )

                    still_priority = bool(
                        PRIORITY_PATTERN.search(iface_after)
                    )

                    if still_ospf or still_cost or still_priority:
                        raise RuntimeError(
                            "OSPF settings still present"
                        )

                    if not mgmt_ok(
                        interface_status,
                        info["interface"],
                        info["ip"]
                    ):
                        raise RuntimeError(
                            "Management interface not healthy"
                        )

                    print(f"[PASS] {name}: OSPF reset successful")

                    records.append({
                        "Router": name,
                        "Result": "PASS",
                        "Details": "OSPF cleared"
                    })

                except Exception as error:

                    print(f"[FAIL] {name}: {error}")

                    records.append({
                        "Router": name,
                        "Result": "FAIL",
                        "Details": str(error)
                    })

    except Exception as error:

        print(f"\n[STOPPED] {error}")
        print("Check router configuration before continuing.")

        return 1

    finally:

        report = folder / "reset_results.csv"

        with report.open(
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "Router",
                    "Result",
                    "Details"
                ]
            )

            writer.writeheader()
            writer.writerows(records)

        report.chmod(0o600)

        print(f"\nReport saved: {report}")
        print("Keep configuration backups private.")

    success = (
        len(records) == 3
        and all(
            record["Result"] == "PASS"
            for record in records
        )
    )

    if success:

        print("\n=== OSPF RESET COMPLETE ===")
        print("R1, R2, R3 reset successfully.")
        print("Next: python3 pre_automation_check.py")

        return 0

    print("\n=== OSPF RESET INCOMPLETE ===")

    return 1


if __name__ == "__main__":
    sys.exit(main())
