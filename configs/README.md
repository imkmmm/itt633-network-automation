# Device Configurations (`configs/`)

Per ITT633 Section 13, device configurations are separated into **baseline (pre-automation)** and **post-automation (OSPFv2 deployed)** states for before/after comparison.

- [`baseline/`](baseline/) — Pre-automation baseline configurations for `R1`, `R2`, and `R3` (interfaces, IPv4 addresses, and SSHv2 management access configured, with **no** `router ospf 1` process).
- [`post-automation/`](post-automation/) — Configurations after [`configure_ospf.py`](../automation/configure_ospf.py) applies `ip ospf priority`, `ip ospf cost 10`, `router ospf 1`, `router-id`, area `0` networks, and passive LAN interfaces.

> **Security Note (Report Section 3.7):** Raw `R1_backup.txt`–`R3_backup.txt` files captured live with `itt633_network_health.py` / `backup_config.py` (`chmod 0600`) are kept private offline because they contain local user password secrets/hashes. The `.cfg` files in this folder are **sanitized reference configurations** reflecting the exact baseline and post-automation states verified in `pre_automation_check.py`, `configure_ospf.py`, and Chapter 4.
