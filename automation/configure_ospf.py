
from netmiko import ConnectHandler
from getpass import getpass

# ITT633 - Automated OSPFv2 Configuration

routers = {
    "R1": {
        "ip": "10.0.0.1",
        "router_id": "1.1.1.1",
        "lan": "192.168.10.0",
        "lan_interface": "FastEthernet0/1",
        "ospf_interface": "FastEthernet0/0",
        "priority": 200
    },
    "R2": {
        "ip": "10.0.0.2",
        "router_id": "2.2.2.2",
        "lan": "192.168.20.0",
        "lan_interface": "FastEthernet0/0",
        "ospf_interface": "FastEthernet0/1",
        "priority": 100
    },
    "R3": {
        "ip": "10.0.0.3",
        "router_id": "3.3.3.3",
        "lan": "192.168.30.0",
        "lan_interface": "FastEthernet0/0",
        "ospf_interface": "FastEthernet0/1",
        "priority": 0
    }
}

username = "netadmin"
password = getpass("Enter SSH password: ")

for name, router in routers.items():
    print(f"\nConfiguring OSPF on {name}...")

    device = {
        "device_type": "cisco_ios",
        "host": router["ip"],
        "username": username,
        "password": password,
        "fast_cli": False
    }

    commands = [
        f"interface {router['ospf_interface']}",
        f"ip ospf priority {router['priority']}",
        "ip ospf cost 10",
        "exit",
        "router ospf 1",
        f"router-id {router['router_id']}",
        "network 10.0.0.0 0.0.0.255 area 0",
        f"network {router['lan']} 0.0.0.255 area 0",
        f"passive-interface {router['lan_interface']}"
    ]

    try:
        with ConnectHandler(**device) as conn:

            output = conn.send_config_set(commands)
            print(output)

            if any(error in output for error in
                   ["% Invalid input", "% Incomplete command",
                    "% Ambiguous command"]):
                print(f"[FAILED] Check {name} configuration")
                continue

            conn.save_config()
            print(f"[SUCCESS] OSPF deployed on {name}")

    except Exception as error:
        print(f"[FAILED] {name}: {error}")

print("\nOSPF deployment script finished.")
