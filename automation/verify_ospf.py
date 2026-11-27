
from netmiko import ConnectHandler
from getpass import getpass

routers = {
    "R1": "10.0.0.1",
    "R2": "10.0.0.2",
    "R3": "10.0.0.3"
}

username = input("SSH Username: ")
password = getpass("SSH Password: ")

commands = [
    "show ip ospf neighbor",
    "show ip route ospf",
    "show ip protocols"
]

for name, ip in routers.items():
    print(f"\n========== {name} ==========")

    device = {
        "device_type": "cisco_ios",
        "host": ip,
        "username": username,
        "password": password
    }

    try:
        with ConnectHandler(**device) as connection:
            print(f"[SUCCESS] Connected to {name}")

            for command in commands:
                print(f"\n--- {command} ---")
                output = connection.send_command(command)
                print(output)

    except Exception as error:
        print(f"[FAILED] {name}: {error}")

print("\nOSPF verification completed!")
