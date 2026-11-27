# Automated Multiaccess OSPFv2 Network Configuration Using Python and Netmiko

[![Course](https://img.shields.io/badge/Course-ITT633-purple)](#course--group-information)
[![Group](https://img.shields.io/badge/Group-CDCS2555B-blue)](#group-members)
[![Python](https://img.shields.io/badge/Python-3.12.3-yellow)](requirements.txt)
[![Netmiko](https://img.shields.io/badge/Netmiko-4.8.0-green)](requirements.txt)

> **Source Code Appendix Repository:** This GitHub repository serves as **Appendix A (Python Source Code)** and the project deliverables archive for the ITT633 Network Automation Project at Universiti Teknologi MARA (UiTM).

---

## Course & Group Information

| Item | Details |
| --- | --- |
| **Project Title** | Automated Multiaccess OSPFv2 Network Configuration Using Python and Netmiko |
| **Programme** | Bachelor of Computer Science (Hons.) Computer Networks (`CDCS255`) |
| **Course** | `ITT633` — Wide Area Network Technologies and Services |
| **Group** | `CDCS2555B` |
| **Semester** | September 2026 – January 2027 |
| **Faculty / University** | Faculty of Computer Science and Mathematical Sciences (FSKM), Universiti Teknologi MARA (UiTM) |
| **Lecturer** | Kamarul Ariffin Bin Abdul Basit |
| **Submission Platform** | uFuture *(submitted by Group Leader)* |

---

## Group Members

> Listed in compliance with ITT633 Guidelines (Sections 3 & 8) with the **Group Leader first**.

| Order | Role | Full Name | Student ID | Key Contributions |
| --- | --- | --- | --- | --- |
| 1 | **Group Leader** | **Umar Abdul Aziz Bin Mohamad Hiswandy** | `2024666724` | Project coordination, OSPFv2 technical discussions, final report lead (specs, implementation, testing results & analysis) |
| 2 | Member | **Muhammad Imran Hakim Bin Azam** (`@imkmmm`) | `2024651972` | GNS3 setup, Cisco IOS image/licensing resolution, baseline router & SSH setup, initial Python OSPFv2 scripts, GitHub source organization, slides |
| 3 | Member | **Nur Hadifah Binti Zainuddin** | `2024246792` | OSPF verification, connectivity testing, health monitoring, fault detection & passive-interface scripts, timing trials, evidence collection, documentation review & slides |
| 4 | Member | **Tuan Aira Farzana Binti Tuan Shaharum** | `2024202526` | Network topology design, initial router configuration support, presentation slides lead, technical organization & final report preparation |

See [`docs/CONTRIBUTIONS.md`](docs/CONTRIBUTIONS.md) for the detailed contribution matrix.

---

## Appendix A — Python Source Code Index

All 14 Python automation scripts (12 core scripts in [Table 3.1](automation/README.md) plus 2 supplementary scripts) and the device inventory are organized below for direct inspection from the Final Report:

| Script / File | Responsibility | GitHub Link |
| --- | --- | --- |
| `test_ssh.py` | Verify SSH access to R1–R3 and display `show ip interface brief` | [`automation/test_ssh.py`](automation/test_ssh.py) |
| `configure_ospf.py` | Deploy and save router IDs, area 0 networks, OSPF priorities, cost `10`, and passive LAN interfaces | [`automation/configure_ospf.py`](automation/configure_ospf.py) |
| `verify_ospf.py` | Display `show ip ospf neighbor`, `show ip route ospf`, and `show ip protocols` for inspection | [`automation/verify_ospf.py`](automation/verify_ospf.py) |
| `ospf_report.py` | Validate OSPF process, exact DR/BDR/DROTHER `FULL` roles, and remote prefixes; save `ospf_verification_report.csv` | [`automation/ospf_report.py`](automation/ospf_report.py) |
| `test_connectivity.py` | Execute 9 router-to-PC ping tests (`repeat 3 timeout 2`) and save `connectivity_results.csv` | [`automation/test_connectivity.py`](automation/test_connectivity.py) |
| `backup_config.py` | Save timestamped `show running-config` backups with `0600` file permissions | [`automation/backup_config.py`](automation/backup_config.py) |
| `pre_automation_check.py` | Confirm OSPF-free baseline (24/24 expected conditions: interfaces up, OSPF absent, local pings only) | [`automation/pre_automation_check.py`](automation/pre_automation_check.py) |
| `reset_ospf.py` | Back up running configs and safely remove `router ospf 1`, cost, and priority (`--dry-run` or `RESET OSPF`) | [`automation/reset_ospf.py`](automation/reset_ospf.py) |
| `itt633_network_health.py` | Run 30 read-only health checks (interfaces, OSPF, pings) + backups + timestamped CSV reports | [`automation/itt633_network_health.py`](automation/itt633_network_health.py) |
| `fault_detector.py` | Detect interface, OSPF, and ping failures (`fault_report.csv`) and pinpoint likely local faults | [`automation/fault_detector.py`](automation/fault_detector.py) |
| `master_automation.py` | Combined verification, router-to-PC pings, and running-config backup script | [`automation/master_automation.py`](automation/master_automation.py) |
| `demo_runner.py` | Guided 6-stage + optional fault demonstration runner (`--guided` or interactive menu) | [`automation/demo_runner.py`](automation/demo_runner.py) |
| `manage_ospf_passive.py` | Automated R1 `FastEthernet0/0` `status` / `passive` / `restore` control (`save_config()` on `restore`) | [`automation/manage_ospf_passive.py`](automation/manage_ospf_passive.py) |
| `test_ssh_failure_reporting.py` | TC10 read-only multi-router SSH failure reporting test (invalid R1 password, continues to R2–R3; writes `tc10_ssh_failure_report.csv`) | [`automation/test_ssh_failure_reporting.py`](automation/test_ssh_failure_reporting.py) |
| `router_inventory.csv` | Tabular reference of R1–R3 management IPs, Router IDs, interfaces, LAN subnets, area, priorities, and cost | [`inventory/router_inventory.csv`](inventory/router_inventory.csv) |

*(A copy-pasteable list of full HTTPS links for Microsoft Word is available in [`docs/APPENDIX_A_SOURCE_CODE_LINKS.md`](docs/APPENDIX_A_SOURCE_CODE_LINKS.md).)*

---

## Project Overview & Network Design

This project automates **multiaccess OSPFv2 configuration, operational verification, connectivity testing, health monitoring, and fault detection** across three Cisco IOS 12.4 routers (`R1`, `R2`, `R3`) connected through a central `CiscoIOSvL2` switch in **GNS3**, managed via SSH from an **Ubuntu 24.04.4 LTS** automation VM (`Ubuntu1-1`, Python `3.12.3`, Netmiko `4.8.0`).

![GNS3 Deployed Topology](topology/gns3-deployed-topology.png)

### IPv4 Addressing & OSPFv2 Parameters

| Device | Transit Interface (SSH) | LAN Interface (Passive) | Router ID | Priority | Cost | Planned Role |
| --- | --- | --- | --- | --- | --- | --- |
| **R1** | `FastEthernet0/0` (`10.0.0.1/24`) | `FastEthernet0/1` (`192.168.10.1/24`) | `1.1.1.1` | `200` | `10` | **DR** |
| **R2** | `FastEthernet0/1` (`10.0.0.2/24`) | `FastEthernet0/0` (`192.168.20.1/24`) | `2.2.2.2` | `100` | `10` | **BDR** |
| **R3** | `FastEthernet0/1` (`10.0.0.3/24`) | `FastEthernet0/0` (`192.168.30.1/24`) | `3.3.3.3` | `0` | `10` | **DROTHER** |
| **Ubuntu1-1** | `ens33` / `e0` (`10.0.0.10/24`) | `ens37` / `e1` (`192.168.42.118/24` NAT) | — | — | — | SSH Management Host |
| **PC1 / PC2 / PC3** | — | `e0`: `.10.10`, `.20.10`, `.30.10` (`/24`) | — | — | — | End-User LAN Hosts |

---

## Key Testing & Performance Summary

| Area | Summary Result | Evidence / Reports |
| --- | --- | --- |
| **Baseline & OSPF Deployment (`T01`–`T09`)** | Pre-automation `24/24 PASS`, OSPF DR/BDR/DROTHER `FULL` states verified, `6/6` remote `/24` routes (`[110/20]`), `9/9` router-to-PC pings `100%`, `30/30` integrated health PASS | [`tests/test-cases.md`](tests/test-cases.md), [`tests/reports/`](tests/reports/) |
| **PC-to-PC Connectivity (`T10`)** | All `6/6` directed VPCS ping pairs (`PC1↔PC2`, `PC1↔PC3`, `PC2↔PC3`) succeeded with `5/5` replies | [`tests/evidence/pc-to-pc-pings/`](tests/evidence/pc-to-pc-pings/) |
| **Timing Comparison (`T11` / `TC11`)** | **Manual mean:** `247.80 s` (median `267.31 s`) vs. **Automated mean:** `23.94 s` (median `23.65 s`) — **90.34% mean reduction (`10.35×` faster)** with `3/3` OSPF PASS | [`tests/evidence/timing-comparison/`](tests/evidence/timing-comparison/) |
| **Invalid SSH & Multi-Router Continuation (`T12` / `TC10` CSV)** | Invalid SSH rejected on `R1` (`NetmikoAuthenticationException`); [`test_ssh_failure_reporting.py`](automation/test_ssh_failure_reporting.py) recorded `R1 AUTH_FAILED` (`PASS`) while continuing cleanly to `R2` & `R3` (`CONNECTED` `PASS`) | [`tests/reports/tc10_ssh_failure_report.csv`](tests/reports/tc10_ssh_failure_report.csv), [`tests/evidence/fault-and-ssh/`](tests/evidence/fault-and-ssh/) |
| **Fault Detection & Recovery (`T13`)** | Before fault `30/30 PASS` → `R3 Fa0/0` admin down `24/30 PASS, 6 FAIL` → Restored `30/30 PASS` | [`tests/evidence/fault-and-ssh/`](tests/evidence/fault-and-ssh/) |
| **Passive Interface Behaviour (`TC10_01`–`TC10_07`)** | Setting `R1 Fa0/0` passive via [`manage_ospf_passive.py`](automation/manage_ospf_passive.py) caused R1 neighbor drop and `R2` promotion to `DR`; restoring active interface returned `3/3` OSPF PASS & `9/9` ping PASS | [`tests/evidence/passive-interface/`](tests/evidence/passive-interface/) |

---

## Repository Structure

| Path | Contents |
| --- | --- |
| [`automation/`](automation/README.md) | 14 Python/Netmiko automation, verification, reset, health-check, passive-interface, and fault-testing scripts |
| [`inventory/`](inventory/README.md) | `router_inventory.csv` device and OSPF parameter table |
| [`topology/`](topology/README.md) | Deployed GNS3 topology diagram (`gns3-deployed-topology.png`) and Packet Tracer proposal (`proposal-topology.pkt`) |
| [`configs/`](configs/README.md) | Sanitized baseline (pre-OSPF) and post-automation (OSPFv2) router configurations |
| [`tests/`](tests/test-cases.md) | Master test matrix (`T01`–`T13` & `TC10`/`TC11`), 37 timestamped CSV report folders, and all screenshot evidence |
| [`docs/`](docs/CONTRIBUTIONS.md) | Individual contributions, report/slide outlines, proposal checklist, and Appendix A link reference |
| [`scripts/package-submission.ps1`](scripts/package-submission.ps1) | Packages Deliverable 3 (`README.md`, `requirements.txt`, `automation/`, `inventory/`, `topology/`, `configs/`, `tests/`) into a clean `<100 MB` `.zip` for uFuture |

---

## Setup & Execution Instructions

### 1. Environment Setup (Ubuntu 24.04.4 LTS / Python 3.12+)
```bash
# Clone the repository
git clone https://github.com/imkmmm/itt633-network-automation.git
cd itt633-network-automation

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install Netmiko
pip install -r requirements.txt
```

### 2. Run the Guided Demonstration or Individual Scripts
Ensure your GNS3 topology (`R1` at `10.0.0.1`, `R2` at `10.0.0.2`, `R3` at `10.0.0.3`) is running and reachable from `Ubuntu1-1` (`10.0.0.10/24`) over SSH as `netadmin`:

```bash
cd automation

# Option A: Guided 6-stage demonstration (reset -> pre-check -> configure -> verify -> connectivity -> health check)
python3 demo_runner.py --guided

# Option B: Interactive menu
python3 demo_runner.py

# Option C: Run core steps individually
python3 test_ssh.py
python3 pre_automation_check.py
python3 configure_ospf.py
python3 verify_ospf.py
python3 ospf_report.py
python3 test_connectivity.py
python3 itt633_network_health.py
```

### 3. Package Deliverable 3 (`.zip`) for uFuture (Windows PowerShell)
```powershell
.\scripts\package-submission.ps1
```
Generates `dist\ITT633_CDCS2555B_Project_Files.zip` and verifies it is under uFuture's `100 MB` limit.
