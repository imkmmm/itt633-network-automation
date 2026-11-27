#!/usr/bin/env python3
"""ITT633 GNS3 demo: prove that OSPF is NOT configured before automation.

Read-only, and returns exit status 0 only when all expected pre-OSPF
conditions are present. Expected failed cross-LAN pings count as PASS checks.
"""

import csv
from datetime import datetime
from getpass import getpass
from pathlib import Path
import re
import sys

from netmiko import ConnectHandler

ROUTERS = {
    "R1": {"ip": "10.0.0.1", "interfaces": {"FastEthernet0/0": "10.0.0.1", "FastEthernet0/1": "192.168.10.1"}, "local_pc": "PC1"},
    "R2": {"ip": "10.0.0.2", "interfaces": {"FastEthernet0/0": "192.168.20.1", "FastEthernet0/1": "10.0.0.2"}, "local_pc": "PC2"},
    "R3": {"ip": "10.0.0.3", "interfaces": {"FastEthernet0/0": "192.168.30.1", "FastEthernet0/1": "10.0.0.3"}, "local_pc": "PC3"},
}
PCS = {"PC1": "192.168.10.10", "PC2": "192.168.20.10", "PC3": "192.168.30.10"}
FIELDS = ["Router", "Check", "Target", "Expected", "Actual", "Result", "Detail"]


def parse_interfaces(raw):
    found = {}
    for line in raw.splitlines():
        cols = line.split()
        if len(cols) >= 6 and cols[0].startswith("FastEthernet"):
            found[cols[0]] = {
                "ip": cols[1], "status": " ".join(cols[4:-1]).lower(),
                "protocol": cols[-1].lower(),
            }
    return found


def add(rows, router, check, target, expected, actual, ok, detail=""):
    result = "PASS" if ok else "FAIL"
    rows.append({"Router": router, "Check": check, "Target": target,
                 "Expected": expected, "Actual": actual, "Result": result, "Detail": detail})
    label = "[PASS]" if ok else "[FAIL]"
    print(f"  {label} {check} | {target} | expected: {expected} | actual: {actual}")


def check_router(name, info, username, password, rows):
    device = {
        "device_type": "cisco_ios", "host": info["ip"],
        "username": username, "password": password,
        "conn_timeout": 10, "auth_timeout": 10,
    }
    print(f"\nChecking {name} ({info['ip']})...")
    try:
        with ConnectHandler(**device) as conn:
            actual_name = conn.find_prompt().rstrip("#>")
            if actual_name != name:
                raise RuntimeError(f"Router identity mismatch: expected {name}, actual {actual_name}")
            interfaces = parse_interfaces(conn.send_command("show ip interface brief"))
            config = conn.send_command("show running-config", read_timeout=60)
            protocols = conn.send_command("show ip protocols")
            neighbors = conn.send_command("show ip ospf neighbor")
            routes = conn.send_command("show ip route ospf")

            for iface, expected_ip in info["interfaces"].items():
                state = interfaces.get(iface)
                actual = (f"{state['ip']} {state['status']}/{state['protocol']}"
                          if state else "MISSING")
                ok = bool(state and state["ip"] == expected_ip and
                          state["status"] == "up" and state["protocol"] == "up")
                add(rows, name, "Interface", iface, f"{expected_ip} up/up", actual, ok)

            configured_processes = re.findall(r"(?m)^\s*router\s+ospf\s+\d+\b", config)
            interface_ospf = re.findall(r"(?m)^\s*ip\s+ospf\s+\d+\s+area\s+\S+", config)
            running_ospf = re.findall(r'Routing Protocol is "ospf\s+\d+"', protocols)
            no_process = not (configured_processes or interface_ospf or running_ospf)
            add(rows, name, "OSPF process", "All OSPFv2 processes", "ABSENT",
                "ABSENT" if no_process else "PRESENT", no_process)

            neighbor_ids = re.findall(r"(?m)^\s*\d+(?:\.\d+){3}\s+\d+\s+\S+", neighbors)
            add(rows, name, "OSPF neighbors", "All", "NONE",
                str(len(neighbor_ids)), not bool(neighbor_ids), "Expected before OSPF configuration")

            learned_ospf = re.findall(r"(?m)^\s*O(?:\s|[1-2ENI])", routes)
            add(rows, name, "OSPF routes", "All", "NONE",
                str(len(learned_ospf)), not bool(learned_ospf), "Expected before OSPF configuration")

            for pc, ip in PCS.items():
                expectation = "REACHABLE" if pc == info["local_pc"] else "UNREACHABLE"
                try:
                    result = conn.send_command(f"ping {ip} repeat 5 timeout 2", read_timeout=30)
                    match = re.search(r"Success rate is\s+(\d+)\s+percent", result)
                    if match:
                        rate = int(match.group(1))
                        actual = "REACHABLE" if rate > 0 else "UNREACHABLE"
                        ok = actual == expectation
                        detail = f"{rate}% ping success"
                    else:
                        actual, ok, detail = "UNKNOWN", False, "Could not parse IOS ping output"
                except Exception as exc:
                    actual, ok, detail = "ERROR", False, str(exc)
                add(rows, name, "Ping", f"{pc} ({ip})", expectation, actual, ok, detail)
    except Exception as exc:
        print(f"  [ERROR] SSH/check failed on {name}: {exc}")
        add(rows, name, "SSH connection", info["ip"], "CONNECTED", "ERROR", False, str(exc))


def main():
    username = input("SSH Username: ").strip()
    password = getpass("SSH Password: ")
    folder = Path("reports") / f"pre_automation_{datetime.now():%Y%m%d_%H%M%S_%f}"
    folder.mkdir(parents=True, exist_ok=False)
    folder.chmod(0o700)
    rows = []
    print("\n=== ITT633 PRE-AUTOMATION CHECK (READ-ONLY) ===")
    print("A remote PC ping FAIL is EXPECTED and counted as PASS for this baseline.\n")
    for name, info in ROUTERS.items():
        check_router(name, info, username, password, rows)
    passed = sum(row["Result"] == "PASS" for row in rows)
    expected_total = len(ROUTERS) * 8  # 2 interfaces + process + neighbors + routes + 3 pings
    all_good = passed == expected_total and len(rows) == expected_total
    report = folder / "pre_automation_report.csv"
    with report.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    report.chmod(0o600)
    summary = ["ITT633 PRE-AUTOMATION BASELINE", f"Generated: {datetime.now().isoformat(timespec='seconds')}",
               f"Baseline checks: {passed}/{expected_total} PASS", f"OSPF absent on all routers: {'YES' if all_good else 'NOT CONFIRMED'}",
               "Expected: local PC reachable; remote PCs unreachable before OSPF.",
               f"Report: {report}"]
    (folder / "summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")
    (folder / "summary.txt").chmod(0o600)
    print("\n=== PRE-AUTOMATION SUMMARY ===")
    print("\n".join(summary[2:]))
    if all_good:
        print("Baseline is ready. NEXT: python3 configure_ospf.py")
        return 0
    print("Baseline NOT ready. Inspect pre_automation_report.csv before deploying OSPF.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
