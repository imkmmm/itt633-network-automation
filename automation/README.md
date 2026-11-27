# Automation Scripts (`automation/`)

This directory contains all **14 Python + Netmiko scripts** (`A.1`–`A.14`) developed for the ITT633 Multiaccess OSPFv2 Network Automation Project (12 core workflow scripts in Report Chapter 3 Table 3.1, plus 2 supplementary scripts in Section 3.12 Table 3.5).

## Script Inventory (Appendix A Order: `A.1`–`A.14`)

| Appendix A | Script | Purpose | Modifies Router Config? |
| --- | --- | --- | --- |
| `A.1` | [`test_ssh.py`](test_ssh.py) | Tests SSH reachability to R1–R3 (`netadmin`) and prints `show ip interface brief` (`TC1`) | No |
| `A.2` | [`reset_ospf.py`](reset_ospf.py) | Saves pre-reset running-config backups and removes `router ospf 1`, cost, and priority (`--dry-run` supported; requires typing `RESET OSPF`) | Yes (on confirmation) |
| `A.3` | [`pre_automation_check.py`](pre_automation_check.py) | Verifies 24 pre-automation baseline conditions (interfaces `up/up`, OSPF absent, local PC reachable, remote PCs unreachable) | No |
| `A.4` | [`configure_ospf.py`](configure_ospf.py) | Deploys `ip ospf priority`, `ip ospf cost 10`, `router ospf 1`, `router-id`, area 0 networks, and `passive-interface`; checks IOS error patterns and calls `save_config()` (`TC2`) | Yes |
| `A.5` | [`verify_ospf.py`](verify_ospf.py) | Collects and prints `show ip ospf neighbor`, `show ip route ospf`, and `show ip protocols` across R1–R3 | No |
| `A.6` | [`ospf_report.py`](ospf_report.py) | Validates OSPF process `1`, exact DR/BDR/DROTHER `FULL` neighbour roles, and remote `/24` routes; writes `ospf_verification_report.csv` (`TC9`) | No |
| `A.7` | [`test_connectivity.py`](test_connectivity.py) | Runs 9 router-to-PC ping tests (`repeat 3 timeout 2`) and exports `connectivity_results.csv` | No |
| `A.8` | [`fault_detector.py`](fault_detector.py) | Identifies interface, OSPF, and ping failures, highlights suspected local faults, and saves `fault_report.csv` (`TC12`) | No |
| `A.9` | [`itt633_network_health.py`](itt633_network_health.py) | Performs 30 integrated checks (6 interfaces, 3 OSPF processes, 6 neighbours, 6 routes, 9 pings) + running-config backups + timestamped CSV reports (`TC9`) | No |
| `A.10` | [`backup_config.py`](backup_config.py) | Saves timestamped `show running-config` backups to `backups/` (`chmod 0600`) | No |
| `A.11` | [`master_automation.py`](master_automation.py) | Earlier combined script running OSPF checks, router-to-PC pings, and backups (does not configure OSPF) | No |
| `A.12` | [`demo_runner.py`](demo_runner.py) | Orchestrates stages 1–6 (plus optional R3 `Fa0/0` fault/recovery demo) via `--guided` or interactive menu | Calls stages 1 & 3 |
| `A.13` | [`test_ssh_failure_reporting.py`](test_ssh_failure_reporting.py) | `TC10` multi-router SSH failure test: tests invalid password on `R1` (`AUTH_FAILED`), continues to `R2`/`R3` (`CONNECTED`), and writes `tc10_ssh_failure_report.csv` | No (read-only) |
| `A.14` | [`manage_ospf_passive.py`](manage_ospf_passive.py) | `TC11` passive-interface control on `R1 FastEthernet0/0`: `status`, `passive` (`PASSIVE R1` confirmation, temporary), and `restore` (saves config) | Yes (`passive` temporary; `restore` saves) |

---

## Execution Sequences

### A. Recommended CLI Sequence (Report Appendix B.5, Table B.3)

| Step | Command | Purpose |
| --- | --- | --- |
| 1 | `python test_ssh.py` | Verify SSH connectivity to R1, R2, and R3 |
| 2 | `python reset_ospf.py` | Back up and clear existing OSPF process 1 settings for controlled baseline |
| 3 | `python pre_automation_check.py` | Confirm clean OSPF-free baseline (`24/24 PASS`) |
| 4 | `python configure_ospf.py` | Automatically deploy and save OSPFv2 configuration on R1–R3 |
| 5 | `python ospf_report.py` | Verify OSPF process, DR/BDR/DROTHER states, and remote routes (`3/3 PASS`) |
| 6 | `python test_connectivity.py` | Run 9 router-to-PC ping tests (`9/9 PASS`) |
| 7 | `python itt633_network_health.py` | Perform 30-check integrated health verification & running-config backups (`30/30 PASS`) |

### B. Additional Verification Procedures (Appendix B.6, Table 3.5)

- **TC10 (SSH Failure Reporting):** `python test_ssh_failure_reporting.py`
- **TC11 (Passive Interface):** `python manage_ospf_passive.py status` → `python manage_ospf_passive.py passive` → `python manage_ospf_passive.py restore`
- **TC12 (Fault Detection & Recovery):** `python fault_detector.py` (followed by `python ospf_report.py` and `python test_connectivity.py` after interface restoration)

### C. Guided Demonstration (`demo_runner.py` — Table 3.3)

Runs `reset_ospf.py` → `pre_automation_check.py` → `configure_ospf.py` → `verify_ospf.py` → `test_connectivity.py` → `itt633_network_health.py` (plus optional `R3 Fa0/0` `fault_detector.py` stage). Note that `ospf_report.py` is executed separately outside `demo_runner.py`.

---

## Credential & Safety Handling
- **No hardcoded passwords:** Every script prompts at runtime using Python's `getpass` (`configure_ospf.py`, `test_ssh.py`, `manage_ospf_passive.py`, and `test_ssh_failure_reporting.py` pre-set username `netadmin`; the others prompt for both username and password).
- **Restricted file permissions:** Generated reports and backups set `0700` on output directories and `0600` on CSV/backup files.
