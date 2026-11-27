# Automation Scripts (`automation/`)

This directory contains all **14 Python + Netmiko scripts** developed for the ITT633 Multiaccess OSPFv2 Network Automation Project (the 12 core scripts in Report Chapter 3, Table 3.1, plus 2 additional verification/testing scripts).

## Script Inventory (Table 3.1 & Supplementary Scripts)

| Script | Purpose | Modifies Router Config? |
| --- | --- | --- |
| [`test_ssh.py`](test_ssh.py) | Tests SSH reachability to R1–R3 (`netadmin`) and prints `show ip interface brief` | No |
| [`pre_automation_check.py`](pre_automation_check.py) | Verifies 24 pre-automation baseline conditions (interfaces up/up, OSPF absent, local PC reachable, remote PCs unreachable) | No |
| [`configure_ospf.py`](configure_ospf.py) | Deploys `ip ospf priority`, `ip ospf cost 10`, `router ospf 1`, `router-id`, area 0 networks, and `passive-interface`; checks IOS error patterns and runs `save_config()` | Yes |
| [`verify_ospf.py`](verify_ospf.py) | Collects and prints `show ip ospf neighbor`, `show ip route ospf`, and `show ip protocols` across R1–R3 | No |
| [`ospf_report.py`](ospf_report.py) | Validates OSPF process `1`, exact DR/BDR/DROTHER `FULL` neighbor roles, and remote `/24` routes; writes `ospf_verification_report.csv` | No |
| [`test_connectivity.py`](test_connectivity.py) | Runs 9 router-to-PC ping tests (`repeat 3 timeout 2`) and exports `connectivity_results.csv` | No |
| [`backup_config.py`](backup_config.py) | Saves timestamped `show running-config` backups to `backups/` (`chmod 0600`) | No |
| [`reset_ospf.py`](reset_ospf.py) | Saves pre-reset running-config backups and removes `router ospf 1`, cost, and priority (`--dry-run` supported; requires typing `RESET OSPF`) | Yes (on confirmation) |
| [`itt633_network_health.py`](itt633_network_health.py) | Performs 30 integrated checks (6 interfaces, 3 OSPF processes, 6 neighbors, 6 routes, 9 pings) + running-config backups + timestamped CSV reports | No |
| [`fault_detector.py`](fault_detector.py) | Identifies interface, OSPF, and ping failures, highlights suspected local faults, and saves `fault_report.csv` | No |
| [`master_automation.py`](master_automation.py) | Earlier combined script running OSPF checks, router-to-PC pings, and backups | No |
| [`demo_runner.py`](demo_runner.py) | Orchestrates stages 1–6 (plus optional R3 `Fa0/0` fault/recovery demo) via `--guided` or interactive menu | Calls stages 1 & 3 |
| [`manage_ospf_passive.py`](manage_ospf_passive.py) | Manages `passive-interface FastEthernet0/0` on `R1` (`status`, `passive` with `PASSIVE R1` confirmation, and `restore` with `save_config()`) | Yes (`passive` temporary; `restore` saves) |
| [`test_ssh_failure_reporting.py`](test_ssh_failure_reporting.py) | TC10 multi-router SSH failure test: tests intentionally invalid password on `R1` (`AUTH_FAILED`), continues to `R2`/`R3` (`CONNECTED`), and writes `tc10_ssh_failure_report.csv` | No (read-only) |

## Guided Execution Sequence (`demo_runner.py` — Table 3.3)

| Stage | Script | Action |
| --- | --- | --- |
| 1 | `reset_ospf.py` | Back up and clear previous OSPF process 1 settings |
| 2 | `pre_automation_check.py` | Confirm clean OSPF-free baseline (`24/24 PASS`) |
| 3 | `configure_ospf.py` | Deploy and save OSPFv2 settings on R1, R2, and R3 |
| 4 | `verify_ospf.py` | Print neighbor, route, and protocol outputs |
| 5 | `test_connectivity.py` | Execute 9 router-to-PC ping tests |
| 6 | `itt633_network_health.py` | Run integrated 30-check health verification & backups |
| 7 *(Optional)* | `fault_detector.py` | Detect manually induced `R3 FastEthernet0/0` shutdown and re-verify after `no shutdown` |

## Credential & Safety Handling
- **No hardcoded passwords:** Every script prompts for the SSH password at runtime using Python's `getpass` (`configure_ospf.py`, `test_ssh.py`, `manage_ospf_passive.py`, and `test_ssh_failure_reporting.py` pre-set username `netadmin`; all others prompt for both username and password).
- **Restricted file permissions:** Generated reports and backups set `0700` on output directories and `0600` on CSV/backup files.
