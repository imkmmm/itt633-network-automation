
from netmiko import ConnectHandler
from getpass import getpass
from datetime import datetime
from pathlib import Path
import os

routers = {
    "R1": "10.0.0.1",
    "R2": "10.0.0.2",
    "R3": "10.0.0.3"
}

username = input("SSH Username: ")
password = getpass("SSH Password: ")

backup_dir = Path("backups")
backup_dir.mkdir(exist_ok=True)
os.chmod(backup_dir, 0o700)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

for name, ip in routers.items():
    print(f"\nBacking up {name}...")

    device = {
        "device_type": "cisco_ios",
        "host": ip,
        "username": username,
        "password": password
    }

    try:
        with ConnectHandler(**device) as conn:
            config = conn.send_command(
                "show running-config",
                read_timeout=60
            )

            filename = backup_dir / f"{name}_{timestamp}.txt"

            with open(filename, "w") as file:
                file.write(config)

            os.chmod(filename, 0o600)

            print(f"[SUCCESS] Backup saved: {filename}")

    except Exception as error:
        print(f"[FAILED] {name}: {error}")

print("\nConfiguration backup completed!")

