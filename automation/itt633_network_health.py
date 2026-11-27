"""ITT633 — Cisco network health checks, OSPF verification, ping, and backup.

Read-only: uses SSH 'show' and 'ping' commands; does not change configurations.
Designed for the existing R1/R2/R3 GNS3 topology.
"""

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

CHECK_FIELDS = ["Router", "Check", "Target", "Result", "Detail"]
PING_FIELDS = ["Router", "Destination", "IP", "Success Rate", "Status"]
OSPF_FIELDS = ["Router", "Process", "Neighbors", "Routes", "Overall"]
BACKUP_FIELDS = ["Router", "Status", "Filename", "Detail"]


def write_csv(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    path.chmod(0o600)


def record(rows, router, category, target, status, detail):
    rows.append({"Router": router, "Check": category, "Target": target,
                 "Result": status, "Detail": detail})
    if status != "PASS":
        print(f"  [{status}] {router} | {category} | {target}: {detail}")


def parse_interfaces(output):
    """Parse classic IOS `show ip interface brief` (including 'administratively down')."""
    parsed = {}
    for line in output.splitlines():
        columns = line.split()
        if len(columns) >= 6 and columns[0].startswith("FastEthernet"):
            parsed[columns[0]] = {
                "ip": columns[1],
                "status": " ".join(columns[4:-1]).lower(),
                "protocol": columns[-1].lower(),
            }
    return parsed


def parse_neighbors(output):
    # Example: 2.2.2.2 100 FULL/BDR 00:00:30 10.0.0.2 FastEthernet0/0
    return dict(re.findall(
        r"(?m)^\s*(\d+(?:\.\d+){3})\s+\d+\s+(\S+)", output
    ))


def route_exists(output, network):
    return bool(re.search(rf"(?m)^\s*O\s+{re.escape(network)}(?=\s|\[|$)", output))


def ping_result(output):
    match = re.search(r"Success rate is (\d+) percent", output)
    if not match:
        return "ERROR", "", "Could not parse Cisco ping output"
    rate = int(match.group(1))
    status = "PASS" if rate == 100 else "PARTIAL" if rate > 0 else "FAIL"
    return status, str(rate), f"{rate}% success"


def mark_unreachable(name, info, checks, pings, backups, error):
    """Record missing data as ERROR rather than reporting a misleading PASS."""
    for iface in info["interfaces"]:
        record(checks, name, "Interface", iface, "ERROR", "SSH/command collection interrupted")
    record(checks, name, "OSPF process", "ospf 1", "ERROR", "SSH/command collection interrupted")
    for neighbor in info["neighbors"]:
        record(checks, name, "OSPF neighbor", neighbor, "ERROR", "SSH/command collection interrupted")
    for route in info["remote_routes"]:
        record(checks, name, "OSPF route", route, "ERROR", "SSH/command collection interrupted")
    for pc, ip in PCS.items():
        record(checks, name, "Ping", f"{pc} ({ip})", "ERROR", "SSH/command collection interrupted")
        pings.append({"Router": name, "Destination": pc, "IP": ip,
                      "Success Rate": "", "Status": "ERROR"})
    backups.append({"Router": name, "Status": "ERROR", "Filename": "", "Detail": error})


def check_router(name, info, username, password, folder, checks, pings, backups):
    print(f"\nChecking {name} ({info['ip']})...")
    device = {
        "device_type": "cisco_ios", "host": info["ip"],
        "username": username, "password": password,
        "conn_timeout": 10, "auth_timeout": 10,
    }
    try:
        with ConnectHandler(**device) as conn:
            interface_output = conn.send_command("show ip interface brief")
            neighbor_output = conn.send_command("show ip ospf neighbor")
            route_output = conn.send_command("show ip route ospf")
            protocol_output = conn.send_command("show ip protocols")

            interfaces = parse_interfaces(interface_output)
            for iface, ip in info["interfaces"].items():
                data = interfaces.get(iface)
                if data is None:
                    status, detail = "FAIL", "Interface not found"
                elif data["ip"] != ip:
                    status, detail = "FAIL", f"IP mismatch: expected {ip}, actual {data['ip']}"
                elif data["status"] != "up" or data["protocol"] != "up":
                    status, detail = "FAIL", f"{data['status']}/{data['protocol']} (IP {data['ip']})"
                else:
                    status, detail = "PASS", f"up/up (IP {data['ip']})"
                record(checks, name, "Interface", iface, status, detail)

            process_ok = 'Routing Protocol is "ospf 1"' in protocol_output
            record(checks, name, "OSPF process", "ospf 1", "PASS" if process_ok else "FAIL",
                   "Enabled" if process_ok else "Not detected")

            neighbors = parse_neighbors(neighbor_output)
            for router_id in info["neighbors"]:
                neighbor_state = neighbors.get(router_id, "MISSING")
                record(checks, name, "OSPF neighbor", router_id,
                       "PASS" if neighbor_state.startswith("FULL/") else "FAIL", neighbor_state)

            for network in info["remote_routes"]:
                learned = route_exists(route_output, network)
                record(checks, name, "OSPF route", network,
                       "PASS" if learned else "FAIL",
                       "Learned" if learned else "Missing from OSPF routing table")

            for pc, ip in PCS.items():
                try:
                    output = conn.send_command(f"ping {ip} repeat 3 timeout 2", read_timeout=30)
                    status, rate, detail = ping_result(output)
                except Exception as exc:
                    status, rate, detail = "ERROR", "", f"Ping command error: {exc}"
                record(checks, name, "Ping", f"{pc} ({ip})", status, detail)
                pings.append({"Router": name, "Destination": pc, "IP": ip,
                              "Success Rate": rate, "Status": status})

            try:
                config = conn.send_command("show running-config", read_timeout=60)
                if not re.search(r"(?m)^hostname\s+\S+", config):
                    raise ValueError("Missing hostname in running-config output; backup not saved")
                filename = f"{name}_backup.txt"
                backup_path = folder / filename
                backup_path.write_text(config + "\n", encoding="utf-8")
                backup_path.chmod(0o600)
                backups.append({"Router": name, "Status": "PASS",
                                "Filename": filename, "Detail": "Running-config saved"})
                print(f"  [BACKUP SAVED] {backup_path}")
            except Exception as exc:
                backups.append({"Router": name, "Status": "ERROR",
                                "Filename": "", "Detail": str(exc)})
                print(f"  [BACKUP ERROR] {name}: {exc}")

    except Exception as exc:
        print(f"  [COLLECTION ERROR] {name}: {exc}")
        # Discard partial rows for this router before writing 10 consistent ERROR checks.
        checks[:] = [row for row in checks if row["Router"] != name]
        pings[:] = [row for row in pings if row["Router"] != name]
        backups[:] = [row for row in backups if row["Router"] != name]
        mark_unreachable(name, info, checks, pings, backups, str(exc))


def main():
    username = input("SSH Username: ").strip()
    password = getpass("SSH Password: ")
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    folder = Path("reports") / f"health_check_{stamp}"
    folder.mkdir(parents=True, exist_ok=False)
    folder.chmod(0o700)

    checks, pings, backups = [], [], []
    print("\n===== ITT633 INTEGRATED NETWORK HEALTH CHECK (READ-ONLY) =====")
    for name, info in ROUTERS.items():
        check_router(name, info, username, password, folder, checks, pings, backups)

    ospf = []
    for name in ROUTERS:
        statuses = {}
        for category, heading in (("OSPF process", "Process"),
                                  ("OSPF neighbor", "Neighbors"),
                                  ("OSPF route", "Routes")):
            values = [row["Result"] for row in checks
                      if row["Router"] == name and row["Check"] == category]
            statuses[heading] = "PASS" if values and all(x == "PASS" for x in values) else "FAIL"
        overall = "PASS" if all(x == "PASS" for x in statuses.values()) else "FAIL"
        ospf.append({"Router": name, **statuses, "Overall": overall})

    write_csv(folder / "fault_report.csv", CHECK_FIELDS, checks)
    write_csv(folder / "ospf_report.csv", OSPF_FIELDS, ospf)
    write_csv(folder / "connectivity_report.csv", PING_FIELDS, pings)
    write_csv(folder / "backup_status.csv", BACKUP_FIELDS, backups)

    good = sum(row["Result"] == "PASS" for row in checks)
    ospf_good = sum(row["Overall"] == "PASS" for row in ospf)
    ping_good = sum(row["Status"] == "PASS" for row in pings)
    backup_good = sum(row["Status"] == "PASS" for row in backups)
    local_faults = [row for row in checks
                    if row["Check"] == "Interface" and row["Result"] == "FAIL"]

    summary = [
        "ITT633 NETWORK HEALTH SUMMARY",
        f"Generated: {datetime.now().isoformat(timespec='seconds')}",
        f"Health checks: {good}/{len(checks)} PASS",
        f"OSPF: {ospf_good}/{len(ospf)} PASS",
        f"Connectivity: {ping_good}/{len(pings)} PASS",
        f"Configuration backups: {backup_good}/{len(backups)} saved",
    ]
    if local_faults:
        summary.append("Suspected local faults (inspect these interfaces first):")
        summary += [f"  - {row['Router']} {row['Target']}: {row['Detail']}"
                    for row in local_faults]
    elif good < len(checks):
        summary.append("Fault(s) detected: inspect fault_report.csv for details")
    else:
        summary.append("No faults detected in the monitored checks")
    summary.append(f"Reports saved in: {folder}")

    (folder / "summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")
    (folder / "summary.txt").chmod(0o600)
    print("\n===== FINAL SUMMARY =====")
    print("\n".join(summary[2:]))
    print("Note: running-config backups may contain sensitive information; do not publish them.")


if __name__ == "__main__":
    main()
