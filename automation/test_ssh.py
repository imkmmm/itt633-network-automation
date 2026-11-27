
from netmiko import ConnectHandler
from getpass import getpass

# ITT633 - Automated SSH Connectivity Test

routers = {
    "R1": "10.0.0.1",
    "R2": "10.0.0.2",
    "R3": "10.0.0.3"
}

username = "netadmin"
password = getpass("Enter SSH password: ")

for name, ip in routers.items():
    print(f"\nConnecting to {name} ({ip})...")

    device = {
        "device_type": "cisco_ios",
        "host": ip,
        "username": username,
        "password": password,
        "conn_timeout": 20,
        "auth_timeout": 20,
        "fast_cli": False
    }

    try:
        with ConnectHandler(**device) as connection:
            print(f"[SUCCESS] Connected to {name}")
            print("Router prompt:", connection.find_prompt())

            output = connection.send_command(
                "show ip interface brief",
                read_timeout=30
            )

            print(output)

    except Exception as error:
        print(f"[FAILED] {name}: {error}")

print("\nSSH test completed.")
