"""ITT633: Read-only Cisco OSPF, interface, and end-to-end fault detector."""
from datetime import datetime
from getpass import getpass
from pathlib import Path
import csv
import re

from netmiko import ConnectHandler

ROUTERS = {
    "R1": {
        "ip": "10.0.0.1",
        "interfaces": {"FastEthernet0/0": "10.0.0.1", "FastEthernet0/1": "192.168.10.1"},
        "neighbors": ["2.2.2.2", "3.3.3.3"],
        "remote_routes": ["192.168.20.0/24", "192.168.30.0/24"],
    },
    "R2": {
        "ip": "10.0.0.2",
        "interfaces": {"FastEthernet0/0": "192.168.20.1", "FastEthernet0/1": "10.0.0.2"},
        "neighbors": ["1.1.1.1", "3.3.3.3"],
        "remote_routes": ["192.168.10.0/24", "192.168.30.0/24"],
    },
    "R3": {
        "ip": "10.0.0.3",
        "interfaces": {"FastEthernet0/0": "192.168.30.1", "FastEthernet0/1": "10.0.0.3"},
        "neighbors": ["1.1.1.1", "2.2.2.2"],
        "remote_routes": ["192.168.10.0/24", "192.168.20.0/24"],
    },
}

PCS = {"PC1": "192.168.10.10", "PC2": "192.168.20.10", "PC3": "192.168.30.10"}


def parse_interfaces(output):
    """Parse classic Cisco IOS 'show ip interface brief' format."""
    found = {}
    for line in output.splitlines():
        cols = line.split()
        if len(cols) >= 6 and cols[0].startswith("FastEthernet"):
            found[cols[0]] = {
                "ip": cols[1],
                "status": " ".join(cols[4:-1]).lower(),
                "protocol": cols[-1].lower(),
            }
    return found


def add(rows, router, category, target, status, detail):
    rows.append({
        "Router": router, "Check": category, "Target": target,
        "Result": status, "Detail": detail,
    })
    if status != "PASS":
        print(f"[{status}] {router} | {category} | {target}: {detail}")


def main():
    username = input("SSH Username: ").strip()
    password = getpass("SSH Password: ")
    report_dir = Path("reports") / ("fault_check_" + datetime.now().strftime("%Y%m%d_%H%M%S"))
    report_dir.mkdir(parents=True, exist_ok=True)
    report_dir.chmod(0o700)

    checks = []
    suspected_interfaces = []
    print("\n=== ITT633 FAULT DETECTOR (READ-ONLY) ===")

    for name, info in ROUTERS.items():
        print(f"\nChecking {name} ({info['ip']})...")
        device = {
            "device_type": "cisco_ios", "host": info["ip"],
            "username": username, "password": password,
            "conn_timeout": 10, "auth_timeout": 10,
        }
        try:
            with ConnectHandler(**device) as conn:
                intf_raw = conn.send_command("show ip interface brief")
                ospf_raw = conn.send_command("show ip ospf neighbor")
                routes_raw = conn.send_command("show ip route ospf")
                protocols_raw = conn.send_command("show ip protocols")

                interfaces = parse_interfaces(intf_raw)
                for iface, expected_ip in info["interfaces"].items():
                    state = interfaces.get(iface)
                    if state is None:
                        result, detail = "FAIL", "Interface not found in CLI output"
                    elif state["ip"] != expected_ip:
                        result = "FAIL"
                        detail = f"IP mismatch: expected {expected_ip}, actual {state['ip']}"
                    elif state["status"] != "up" or state["protocol"] != "up":
                        result = "FAIL"
                        detail = f"{state['status']}/{state['protocol']} (IP {state['ip']})"
                    else:
                        result, detail = "PASS", f"up/up (IP {state['ip']})"
                    add(checks, name, "Interface", iface, result, detail)
                    if result == "FAIL":
                        suspected_interfaces.append((name, iface, detail))

                process_ok = 'Routing Protocol is "ospf 1"' in protocols_raw
                add(checks, name, "OSPF process", "ospf 1",
                    "PASS" if process_ok else "FAIL",
                    "Enabled" if process_ok else "Not detected")

                # Every expected neighbor should be FULL; DR/BDR election may change.
                neighbor_states = dict(re.findall(
                    r"(?m)^\s*(\d+(?:\.\d+){3})\s+\d+\s+(\S+)", ospf_raw
                ))
                for rid in info["neighbors"]:
                    state = neighbor_states.get(rid, "MISSING")
                    result = "PASS" if state.startswith("FULL/") else "FAIL"
                    add(checks, name, "OSPF neighbor", rid, result, state)

                for network in info["remote_routes"]:
                    pattern = rf"(?m)^\s*O\s+{re.escape(network)}(?=\s|\[|$)"
                    is_present = bool(re.search(pattern, routes_raw))
                    add(checks, name, "OSPF route", network,
                        "PASS" if is_present else "FAIL",
                        "Learned" if is_present else "Missing from OSPF routing table")

                for pc_name, pc_ip in PCS.items():
                    try:
                        ping_output = conn.send_command(
                            f"ping {pc_ip} repeat 3 timeout 2", read_timeout=30
                        )
                        match = re.search(r"Success rate is (\d+) percent", ping_output)
                        if match is None:
                            result, detail = "ERROR", "Could not parse ping output"
                        else:
                            rate = int(match.group(1))
                            result = "PASS" if rate == 100 else "PARTIAL" if rate > 0 else "FAIL"
                            detail = f"{rate}% success"
                    except Exception as exc:
                        result, detail = "ERROR", f"Ping command error: {exc}"
                    add(checks, name, "Ping", f"{pc_name} ({pc_ip})", result, detail)

        except Exception as exc:
            add(checks, name, "SSH connection", info["ip"], "ERROR", str(exc))
            continue

    csv_path = report_dir / "fault_report.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Router", "Check", "Target", "Result", "Detail"])
        writer.writeheader()
        writer.writerows(checks)
    csv_path.chmod(0o600)

    failed = [x for x in checks if x["Result"] != "PASS"]
    print("\n=== SUMMARY ===")
    print(f"Checks passed: {len(checks) - len(failed)}/{len(checks)}")
    print(f"Checks not passing: {len(failed)}")
    if suspected_interfaces:
        print("\nLIKELY LOCAL FAULT(S) — check these first:")
        for router, iface, details in suspected_interfaces:
            print(f"- {router} {iface}: {details}")
    elif failed:
        print("No monitored interface reported a failure; inspect SSH, OSPF, and ping details.")
    else:
        print("No faults detected in the monitored checks.")
    print(f"CSV saved: {csv_path}")


if __name__ == "__main__":
    main()
