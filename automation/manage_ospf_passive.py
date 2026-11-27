
import argparse
from getpass import getpass
from netmiko import ConnectHandler

# ITT633 - Automated OSPF Passive-Interface Management
# Target: R1 FastEthernet0/0 (10.0.0.1)

parser = argparse.ArgumentParser()
parser.add_argument(
    "action",
    choices=["status", "passive", "restore"]
)
args = parser.parse_args()

if args.action == "passive":
    print("WARNING: This will temporarily disrupt R1 OSPF adjacency.")
    confirm = input("Type PASSIVE R1 to continue: ")
    if confirm != "PASSIVE R1":
        print("Cancelled.")
        raise SystemExit

device = {
    "device_type": "cisco_ios",
    "host": "10.0.0.1",
    "username": "netadmin",
    "password": getpass("SSH Password: "),
    "fast_cli": False
}

try:
    with ConnectHandler(**device) as conn:
        print("\nConnected to R1.")

        ospf_config = conn.send_command(
            "show running-config | section router ospf"
        )

        if "router ospf 1" not in ospf_config:
            print("[FAILED] OSPF process 1 not found.")
            raise SystemExit(1)

        if args.action == "passive":
            commands = [
                "router ospf 1",
                "passive-interface FastEthernet0/0"
            ]

        elif args.action == "restore":
            commands = [
                "router ospf 1",
                "no passive-interface FastEthernet0/0"
            ]

        else:
            commands = []

        if commands:
            output = conn.send_config_set(commands)
            print(output)

            errors = [
                "% Invalid input",
                "% Incomplete command",
                "% Ambiguous command"
            ]

            if any(error in output for error in errors):
                print("[FAILED] Configuration error.")
                raise SystemExit(1)

            if args.action == "restore":
                conn.save_config()
                print("[SUCCESS] R1 OSPF interface restored.")
            else:
                print("[SUCCESS] R1 interface set to passive.")
                print("Temporary change not saved to startup-config.")

        print("\n=== R1 OSPF NEIGHBORS ===")
        print(conn.send_command("show ip ospf neighbor"))

except Exception as error:
    print(f"[ERROR] {type(error).__name__}: {error}")
