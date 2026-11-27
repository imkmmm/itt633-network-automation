# Automated Multiaccess OSPFv2 Network Configuration Using Python and Netmiko

[![Course](https://img.shields.io/badge/Course-ITT633-purple)](#course--group-information)
[![Group](https://img.shields.io/badge/Group-CDCS2555B-blue)](#group-members)
[![Python](https://img.shields.io/badge/Python-3.12.3-yellow)](requirements.txt)
[![Netmiko](https://img.shields.io/badge/Netmiko-4.8.0-green)](requirements.txt)

> **Appendix A & Deliverable 3 Repository:** This GitHub repository serves as **Appendix A (Python Source Code)** and the project deliverables archive for the Final Report (`ITT633` Network Automation Project, Universiti Teknologi MARA).

---

## Course & Group Information

| Item | Details |
| --- | --- |
| **Project Title** | Automated Multiaccess OSPFv2 Network Configuration Using Python and Netmiko |
| **Programme** | Bachelor of Computer Science (Hons.) Computer Networks (`CDCS255`) |
| **Course** | `ITT633` — Wide Area Network Technologies and Services |
| **Group** | `CDCS2555B` |
| **Semester** | September 2026 – January 2027 |
| **Faculty / University** | Faculty of Computer Science and Mathematics, Universiti Teknologi MARA (UiTM) |
| **Lecturer** | Kamarul Ariffin Bin Abdul Basit |
| **Submission Platform** | uFuture *(submitted by Group Leader)* |

---

## Group Members

> Listed with the **Group Leader first** in compliance with ITT633 guidelines.

| Order | Role | Full Name | Student ID | Key Contributions |
| --- | --- | --- | --- | --- |
| 1 | **Group Leader** | **Umar Abdul Aziz Bin Mohamad Hiswandy** | `2024666724` | Project coordination, OSPFv2 technical discussions, final report lead (specifications, implementation procedures, testing results & analysis) |
| 2 | Member | **Muhammad Imran Hakim Bin Azam** (`@imkmmm`) | `2024651972` | GNS3 setup, Cisco IOS image/licensing resolution, baseline router & SSH setup, initial Python OSPFv2 automation, GitHub organization & slides |
| 3 | Member | **Nur Hadifah Binti Zainuddin** | `2024246792` | Python scripts for OSPF verification, connectivity testing, health monitoring, fault detection & passive-interface management, timing trials, evidence collection & documentation review |
| 4 | Member | **Tuan Aira Farzana Binti Tuan Shaharum** | `2024202526` | Network topology design, initial router configuration support, presentation slides lead, technical organization & final report preparation |

See [`docs/CONTRIBUTIONS.md`](docs/CONTRIBUTIONS.md) for the full contribution table.

---

## Appendix A — Python Source Code Index (`A.1`–`A.14`)

All **14 Python scripts** (12 core scripts from Report Chapter 3 Table 3.1 plus 2 supplementary scripts from Section 3.12 Table 3.5) and the device inventory are ordered below identically to **Appendix A** of the Final Report:

| Ref | Script / File | Responsibility | GitHub Path |
| --- | --- | --- | --- |
| `A.1` | `test_ssh.py` | Verify SSH access to R1–R3 (`netadmin`) and display `show ip interface brief` (`TC1`) | [`automation/test_ssh.py`](automation/test_ssh.py) |
| `A.2` | `reset_ospf.py` | Back up running configs and safely remove `router ospf 1`, cost, and priority (`--dry-run` or `RESET OSPF`) | [`automation/reset_ospf.py`](automation/reset_ospf.py) |
| `A.3` | `pre_automation_check.py` | Confirm OSPF-free baseline (`24/24 PASS`: interfaces `up/up`, OSPF absent, local pings only) | [`automation/pre_automation_check.py`](automation/pre_automation_check.py) |
| `A.4` | `configure_ospf.py` | Deploy and save router IDs, area 0 networks, priorities (`200`/`100`/`0`), cost `10`, and passive LAN interfaces (`TC2`) | [`automation/configure_ospf.py`](automation/configure_ospf.py) |
| `A.5` | `verify_ospf.py` | Display `show ip ospf neighbor`, `show ip route ospf`, and `show ip protocols` for manual inspection | [`automation/verify_ospf.py`](automation/verify_ospf.py) |
| `A.6` | `ospf_report.py` | Validate OSPF process `1`, exact DR/BDR/DROTHER `FULL` roles, and remote `/24` prefixes; write `ospf_verification_report.csv` (`TC9`) | [`automation/ospf_report.py`](automation/ospf_report.py) |
| `A.7` | `test_connectivity.py` | Execute 9 router-to-PC ping tests (`repeat 3 timeout 2`) and write `connectivity_results.csv` (`TC7` / `TC9`) | [`automation/test_connectivity.py`](automation/test_connectivity.py) |
| `A.8` | `fault_detector.py` | Detect interface, OSPF, and ping failures (`fault_report.csv`) and pinpoint likely local faults (`TC12`) | [`automation/fault_detector.py`](automation/fault_detector.py) |
| `A.9` | `itt633_network_health.py` | Perform 30 integrated read-only health checks (interfaces, OSPF, pings) + running-config backups + timestamped CSVs (`TC9`) | [`automation/itt633_network_health.py`](automation/itt633_network_health.py) |
| `A.10` | `backup_config.py` | Save timestamped `show running-config` backups with `0600` permissions | [`automation/backup_config.py`](automation/backup_config.py) |
| `A.11` | `master_automation.py` | Earlier combined verification, router-to-PC ping, and running-config backup script | [`automation/master_automation.py`](automation/master_automation.py) |
| `A.12` | `demo_runner.py` | Guided 6-stage + optional fault demonstration runner (`--guided` or interactive menu) | [`automation/demo_runner.py`](automation/demo_runner.py) |
| `A.13` | `test_ssh_failure_reporting.py` | `TC10` SSH failure reporting test (invalid R1 password `AUTH_FAILED`, continues cleanly to R2 & R3; writes `tc10_ssh_failure_report.csv`) | [`automation/test_ssh_failure_reporting.py`](automation/test_ssh_failure_reporting.py) |
| `A.14` | `manage_ospf_passive.py` | `TC11` automated `passive-interface FastEthernet0/0` `status` / `passive` / `restore` control on `R1` (`save_config()` on `restore`) | [`automation/manage_ospf_passive.py`](automation/manage_ospf_passive.py) |
| — | `router_inventory.csv` | Tabular reference of R1–R3 management IPs, Router IDs, interfaces, LAN subnets, area, priorities, and cost | [`inventory/router_inventory.csv`](inventory/router_inventory.csv) |

*(A copy-pasteable list of full HTTPS GitHub links for Word is maintained in [`docs/APPENDIX_A_SOURCE_CODE_LINKS.md`](docs/APPENDIX_A_SOURCE_CODE_LINKS.md).)*

---

## Project Overview, Platform Specs & Network Design

This project automates **multiaccess OSPFv2 configuration, operational verification, connectivity testing, health monitoring, fault detection, and passive-interface control** across three **Dynamips Cisco 3725** routers (`R1`–`R3`, Cisco IOS `12.4`, `c3725-adventerprisek9-mz.124-15.TC11.image`) connected via a central **Cisco IOSvL2** (`15.2`) switch inside **GNS3 `2.2.61`** (`021126 group discussion.gns3`), managed over SSH (TCP port 22) from an **Ubuntu `24.04.4 LTS`** automation VM (`Ubuntu1-1` / VMware `Ubuntu 1`, Python `3.12.3`, Netmiko `4.8.0`).

![GNS3 Deployed Topology](topology/gns3-deployed-topology.png)

### IPv4 Addressing & OSPFv2 Design (Tables 2.2 & 2.3)

| Device | Transit / Management Interface | LAN Interface (Passive) | Router ID | Priority | Cost | Initial Planned Role |
| --- | --- | --- | --- | --- | --- | --- |
| **R1** | `FastEthernet0/0` (`10.0.0.1/24`, `Gi0/0`) | `FastEthernet0/1` (`192.168.10.1/24`) | `1.1.1.1` | `200` | `10` | **DR** |
| **R2** | `FastEthernet0/1` (`10.0.0.2/24`, `Gi0/1`) | `FastEthernet0/0` (`192.168.20.1/24`) | `2.2.2.2` | `100` | `10` | **BDR** |
| **R3** | `FastEthernet0/1` (`10.0.0.3/24`, `Gi0/2`) | `FastEthernet0/0` (`192.168.30.1/24`) | `3.3.3.3` | `0` | `10` | **DROTHER** |
| **Ubuntu1-1** | `ens33` / `e0` (`10.0.0.10/24`, `Gi0/3`) | `ens37` (`192.168.42.118/24` NAT) | — | — | — | Automation Host (`~/itt633-ospf`) |
| **PC1 / PC2 / PC3** | — | `e0`: `.10.10`, `.20.10`, `.30.10` (`/24`) | — | — | — | End-User LAN Hosts (VPCS) |

---

## Key Testing & Verification Summary (`TC1`–`TC12`, Report Chapter 4 Table 4.1)

All **12 project test cases (`TC1`–`TC12`)** passed verification. Detailed tables, methodological notes, and cross-referenced CSVs/screenshots (`Figures 4.1`–`4.29`, Evidence Sources `A, B, E, F, H, J, M, P, Q, S`) are documented in [`tests/test-cases.md`](tests/test-cases.md).

| Test ID | Test Case | Summary Result | Status | Evidence / Reports |
| --- | --- | --- | --- | --- |
| **TC1** | SSH connectivity | `test_ssh.py` connected to `R1`, `R2`, `R3` and retrieved `up/up` interfaces | **PASS** | [`TC01_SSH_Connectivity_SUCCESS.png`](tests/evidence/ospf-verification/TC01_SSH_Connectivity_SUCCESS.png) |
| **TC2** | Automated OSPFv2 configuration | `configure_ospf.py` deployed & saved process `1`, area `0`, networks, priorities (`200`/`100`/`0`), cost `10`, passive LANs | **PASS** | [`configs/post-automation/`](configs/post-automation/) |
| **TC3** | Router ID verification | Verified `R1 = 1.1.1.1`, `R2 = 2.2.2.2`, `R3 = 3.3.3.3` | **PASS** | [`tests/test-cases.md`](tests/test-cases.md) |
| **TC4** | OSPF neighbour formation | Each router formed two `FULL` adjacencies on `10.0.0.0/24` | **PASS** | [`Fig4.03`](tests/evidence/ospf-verification/Fig4.03_R1_OSPF_Neighbors.png), [`Fig4.04`](tests/evidence/ospf-verification/Fig4.04_R3_OSPF_Neighbors.png) |
| **TC5** | DR/BDR election | Initial configured roles verified: `R1 = DR`, `R2 = BDR`, `R3 = DROTHER` | **PASS** | [`Fig4.02`](tests/evidence/ospf-verification/Fig4.02_R1_OSPF_Interface_DR.png) |
| **TC6** | OSPF route verification | Each router learned both remote `/24` LAN prefixes (`O [110/20]`) | **PASS** | [`tests/evidence/ospf-verification/`](tests/evidence/ospf-verification/) |
| **TC7** | End-to-end connectivity | `6/6` directed VPCS PC-to-PC ping pairs (`5/5` replies each) + `9/9` router-to-PC pings (`100%`) | **PASS** | [`tests/evidence/pc-to-pc-pings/`](tests/evidence/pc-to-pc-pings/), [`connectivity_results.csv`](tests/reports/connectivity_results.csv) |
| **TC8** | Automation efficiency | **Manual mean:** `247.80 s` (median `267.31 s`) vs. **Automated mean:** `23.94 s` (median `23.65 s`) — **90.34% mean reduction (`10.35×` faster)**; `3/3` final OSPF PASS each | **PASS** | [`tests/evidence/timing-comparison/`](tests/evidence/timing-comparison/) |
| **TC9** | Automated verification | `24/24` baseline PASS; `ospf_report.py` `3/3 PASS`; `itt633_network_health.py` `30/30 PASS` + `3/3` backups | **PASS** | [`Fig4.14`](tests/evidence/ospf-verification/Fig4.14_OSPF_Report_Output.png), [`tests/reports/`](tests/reports/) |
| **TC10** | SSH failure reporting | [`test_ssh_failure_reporting.py`](automation/test_ssh_failure_reporting.py) recorded `R1: AUTH_FAILED` (`PASS`) and continued to `R2` & `R3` (`CONNECTED` `PASS`, `3/3 PASS`) | **PASS** | [`tc10_ssh_failure_report.csv`](tests/reports/tc10_ssh_failure_report.csv), [`TC10_SSH_Failure_Reporting.png`](tests/evidence/fault-and-ssh/TC10_SSH_Failure_Reporting.png) |
| **TC11** | Passive-interface configuration & restoration | [`manage_ospf_passive.py`](automation/manage_ospf_passive.py) set `R1 Fa0/0` passive (R1 lost neighbours; R2 became `DR`) and restored active state (`3/3` OSPF PASS & `9/9` ping PASS; R2 stayed `DR` per non-preemptive OSPF election) | **PASS** | [`tests/evidence/passive-interface/`](tests/evidence/passive-interface/) |
| **TC12** | Network fault detection & recovery | [`fault_detector.py`](automation/fault_detector.py): healthy `30/30 PASS` (`12:40:19`) → `R3 Fa0/0` `shutdown` `24/30 PASS, 6 FAIL` (`12:42:47`) → `no shutdown` `30/30 PASS` (`12:45:26`) | **PASS** | [`tests/evidence/fault-and-ssh/`](tests/evidence/fault-and-ssh/) |

---

## Repository Structure

| Path | Contents |
| --- | --- |
| [`automation/`](automation/README.md) | All 14 Python + Netmiko scripts (`A.1`–`A.14`) |
| [`inventory/`](inventory/README.md) | `router_inventory.csv` device and OSPFv2 parameter table |
| [`topology/`](topology/README.md) | Deployed GNS3 topology diagram (`gns3-deployed-topology.png`) and Packet Tracer proposal (`proposal-topology.pkt`) |
| [`configs/`](configs/README.md) | Sanitized baseline (pre-OSPF) and post-automation (OSPFv2) router configurations |
| [`tests/`](tests/test-cases.md) | Master test matrix (`TC1`–`TC12`), 37 timestamped CSV report folders, and `Figure 4.1`–`4.29` screenshot evidence |
| [`docs/`](docs/CONTRIBUTIONS.md) | Member contributions, report/slide outlines, proposal checklist, and Appendix A HTTPS link reference |
| [`scripts/package-submission.ps1`](scripts/package-submission.ps1) | Packages Deliverable 3 (`README.md`, `requirements.txt`, `automation/`, `inventory/`, `topology/`, `configs/`, `tests/`) into a clean `<100 MB` `.zip` for uFuture |

---

## Setup & Execution Guide (Report Appendix B)

### 1. Environment Setup (Ubuntu `24.04.4 LTS` / Python `3.12.3`)
```bash
# Clone the repository (or extract GitHub ZIP to ~/itt633-ospf per Appendix B.2)
git clone https://github.com/imkmmm/itt633-network-automation.git ~/itt633-ospf
cd ~/itt633-ospf

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install Netmiko 4.8.0 and verify versions
pip install -r requirements.txt
python --version
pip show netmiko
```

### 2. Core Execution Sequence (Appendix B.5, Table B.3)
Ensure the GNS3 topology (`R1` `10.0.0.1`, `R2` `10.0.0.2`, `R3` `10.0.0.3`, `Ubuntu1-1` `10.0.0.10/24`) is running with SSH enabled for `netadmin`:

```bash
cd automation

# Option A: Guided 6-stage + optional fault demo
python demo_runner.py --guided

# Option B: Interactive stage menu
python demo_runner.py

# Option C: Individual recommended execution sequence (Table B.3)
python test_ssh.py
python reset_ospf.py
python pre_automation_check.py
python configure_ospf.py
python ospf_report.py
python test_connectivity.py
python itt633_network_health.py
```

### 3. Additional Verification Procedures (Appendix B.6)
```bash
# TC10 — SSH Authentication Failure Reporting
python test_ssh_failure_reporting.py

# TC11 — OSPF Passive-Interface Management on R1 FastEthernet0/0
python manage_ospf_passive.py status
python manage_ospf_passive.py passive
python manage_ospf_passive.py restore

# TC12 — Network Fault Detection & Post-Recovery Re-check
python fault_detector.py
python ospf_report.py
python test_connectivity.py

# End virtual environment session (Appendix B.8)
deactivate
```

### 4. Package Deliverable 3 (`.zip`) for uFuture (Windows PowerShell)
```powershell
.\scripts\package-submission.ps1
```
Generates `dist\ITT633_CDCS2555B_Project_Files.zip` and verifies it is under uFuture's `100 MB` limit.
