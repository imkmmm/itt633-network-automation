# Device Inventory (`inventory/`)

[`router_inventory.csv`](router_inventory.csv) records the management IP addresses, OSPF Router IDs, transit/LAN interfaces, departmental subnets, OSPF area (`0`), interface priorities (`200`, `100`, `0`), and transit cost (`10`) for `R1`, `R2`, and `R3`.

## Design Note (Report Sections 2.6 & 3.3)
- `router_inventory.csv` serves as the central tabular reference for the three routers.
- The current Python scripts in [`../automation/`](../automation/README.md) embed these topology dictionaries directly (`routers` / `ROUTERS`) and prompt for credentials separately at runtime via `getpass` so no passwords are stored on disk.
- Future enhancement (Report Section 5.5): parse `router_inventory.csv` dynamically across both configuration and verification scripts so design changes update from one single source.
