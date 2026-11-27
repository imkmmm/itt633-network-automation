# Test Case Scenarios & Verification Results (`TC1`–`TC12`, Report Chapter 4)

This document aligns 100% with **Chapter 4** (`Table 4.1`–`Table 4.10`, `Figures 4.1`–`4.29`, and Evidence Sources `A, B, E, F, H, J, M, P, Q, S`) of the Final Report (*Automated Multiaccess OSPFv2 Network Configuration Using Python and Netmiko*).

---

## 1. Master Test Matrix (`TC1`–`TC12`, Report Table 4.1)

| Test ID | Test Case & Procedure | Expected Result | Recorded Result & Status | Evidence / CSV Report |
| --- | --- | --- | --- | --- |
| **TC1** | **SSH connectivity** — Run `test_ssh.py` from Ubuntu (`netadmin`) | SSH sessions to R1 (`10.0.0.1`), R2 (`10.0.0.2`), and R3 (`10.0.0.3`) | **PASS** — All three routers connected; `show ip interface brief` returned `up/up` interfaces (`A`) | [`Fig 4.1: TC01_SSH_Connectivity_SUCCESS.png`](evidence/ospf-verification/TC01_SSH_Connectivity_SUCCESS.png) |
| **TC2** | **Automated OSPFv2 configuration** — Run `configure_ospf.py` and inspect saved settings | Process `1`, area `0`, intended networks, priorities (`200`/`100`/`0`), cost `10`, and passive LANs | **PASS** — Router configurations and operational output show intended settings (`H, S, M`) | [`configs/post-automation/`](../configs/post-automation/) |
| **TC3** | **Router ID verification** — Compare configured IDs with router output | Three unique router IDs matching design | **PASS** — R1 `1.1.1.1`, R2 `2.2.2.2`, R3 `3.3.3.3` (Table 4.2 & backups `H, S`) | [`ospf_report.csv`](reports/reports/health_check_20261126_232805_296404/ospf_report.csv) |
| **TC4** | **OSPF neighbour formation** — Check `show ip ospf neighbor` | Each router has the other two as `FULL` neighbours | **PASS** — All expected adjacencies are `FULL` (`H, S`) | [`Fig 4.3`](evidence/ospf-verification/Fig4.03_R1_OSPF_Neighbors.png), [`Fig 4.4`](evidence/ospf-verification/Fig4.04_R3_OSPF_Neighbors.png) |
| **TC5** | **DR/BDR election** — Inspect initial OSPF roles and priorities | R1 `DR` (`200`), R2 `BDR` (`100`), R3 `DROTHER` (`0`) | **PASS** — Observed roles match initial design (Table 4.2, `S`) | [`Fig 4.2`](evidence/ospf-verification/Fig4.02_R1_OSPF_Interface_DR.png), [`Fig 4.3`](evidence/ospf-verification/Fig4.03_R1_OSPF_Neighbors.png), [`Fig 4.4`](evidence/ospf-verification/Fig4.04_R3_OSPF_Neighbors.png) |
| **TC6** | **OSPF route verification** — Check `show ip route ospf` | Each router learns both remote `/24` LAN networks | **PASS** — Two remote `O` routes (`[110/20]`) learned per router (`S`) | [`Fig 4.5`](evidence/ospf-verification/Fig4.05_R1_OSPF_Routes.png), [`Fig 4.6`](evidence/ospf-verification/Fig4.06_R2_OSPF_Routes.png), [`Fig 4.7`](evidence/ospf-verification/Fig4.07_R3_OSPF_Routes.png) |
| **TC7** | **End-to-end connectivity** — Ping between PCs in different LANs | Communication succeeds in both directions between every PC pair | **PASS** — `6/6` directed VPCS tests (`5 of 5` replies each, Table 4.4 `P`) + `9/9` router-to-PC pings | [`evidence/pc-to-pc-pings/`](evidence/pc-to-pc-pings/), [`connectivity_results.csv`](reports/connectivity_results.csv) |
| **TC8** | **Automation efficiency** — Compare 3 manual and 3 automated runs | Lower recorded automation time with passing final OSPF checks | **PASS** — Mean: `247.80 s` manual vs. `23.94 s` automated (**90.34% mean / 91.15% median reduction**); `3/3` final OSPF PASS each (`M`) | [`evidence/timing-comparison/`](evidence/timing-comparison/) |
| **TC9** | **Automated verification** — Compare Python reports with router state | Reports reflect expected process, neighbours, routes & connectivity | **PASS** — `3/3` OSPF summaries (`ospf_report.py`), `30/30` integrated checks + `3/3` backups (`itt633_network_health.py`), preceded by `24/24` baseline (`B, H, S`) | [`Fig 4.14`](evidence/ospf-verification/Fig4.14_OSPF_Report_Output.png), [`ospf_verification_report.csv`](reports/ospf_verification_report.csv), [`fault_report.csv`](reports/reports/health_check_20261126_232805_296404/fault_report.csv) |
| **TC10** | **SSH failure reporting** — Use invalid R1 credentials and valid R2/R3 credentials | Record R1 authentication failure and continue to R2 and R3 | **PASS** — `R1: AUTH_FAILED` (`PASS`), `R2: CONNECTED` (`PASS`), `R3: CONNECTED` (`PASS`) (`3/3` expected outcomes, Table 4.9 `J`) | [`Fig 4.22`](evidence/fault-and-ssh/TC10_SSH_Failure_Reporting.png), [`tc10_ssh_failure_report.csv`](reports/tc10_ssh_failure_report.csv) |
| **TC11** | **Passive-interface configuration & restoration** — Run `manage_ospf_passive.py passive` and `restore` on `R1 Fa0/0` | Python suppresses and restores R1 OSPF participation on `Fa0/0` | **PASS** — R1 lost both neighbours while R2 (`DR`) & R3 kept mutual adjacency; `restore` regained FULL adjacencies (`3/3` OSPF & `9/9` pings PASS, Table 4.10 `Q`) | [`evidence/passive-interface/`](evidence/passive-interface/) |
| **TC12** | **Network fault detection & recovery** — Shut down `R3 Fa0/0`, run `fault_detector.py`, restore (`no shutdown`) and re-verify | Detect interface fault, missing LAN 3 routes, and failed PC3 pings; return to full pass after recovery | **PASS** — `30/30 PASS` (`12:40:19`) → `24/30 PASS, 6 FAIL` (`12:42:47`) → `30/30 PASS` (`12:45:26`) (`E`, plus earlier `24 Nov` fault record `F`) | [`Fig 4.18`](evidence/fault-and-ssh/Fig4.18_TC08_01_Fault_Before_124019_30of30.png), [`Fig 4.19`](evidence/fault-and-ssh/Fig4.19_TC08_02_Fault_Present_124247_24of30.png), [`Fig 4.20`](evidence/fault-and-ssh/Fig4.20_TC08_03_Fault_Recovered_124526_30of30.png) |

---

## 2. Supporting Pre-Automation Baseline, Router-to-PC Pings & Backups

- **Pre-Automation Baseline (Section 4.2, Source `B`):** [`pre_automation_report.csv`](reports/reports/pre_automation_20261126_232223_155882/pre_automation_report.csv) (`26 Nov 2026 23:22:23`) verified all **24/24** baseline conditions (`8` per router): interfaces `up/up` with planned IPs, no OSPF process/neighbours/routes, local PC pings `100%` (`3/3`), and remote PC pings `0%` (`6/6` expected unreachable prior to OSPF).
- **Configured OSPF Roles (Section 4.3, Table 4.2):** `R1` (`1.1.1.1`, priority `200`) = `DR`, `R2` (`2.2.2.2`, priority `100`) = `BDR`, `R3` (`3.3.3.3`, priority `0`) = `DROTHER`. All transit interfaces use cost `10`; learned remote routes carry `[110/20]`.
- **Router-to-PC Connectivity (Section 4.4, Table 4.3, Sources `H, S`):** All **9/9** router-to-PC tests (`R1`–`R3` to `192.168.10.10`, `192.168.20.10`, `192.168.30.10`, `repeat 3 timeout 2`) recorded `100% PASS` in [`connectivity_results.csv`](reports/connectivity_results.csv) and [`connectivity_report.csv`](reports/reports/health_check_20261126_232805_296404/connectivity_report.csv).
- **Integrated Health & Backups (Section 4.5, Table 4.5, Source `H`):** [`fault_report.csv`](reports/reports/health_check_20261126_232805_296404/fault_report.csv) (`26 Nov 2026 23:28:05`) recorded **30/30 PASS** (`6` interfaces, `3` OSPF processes, `6` neighbours, `6` remote routes, `9` pings), and [`backup_status.csv`](reports/reports/health_check_20261126_232805_296404/backup_status.csv) recorded **3/3 PASS** (`R1_backup.txt`–`R3_backup.txt`). Note that these totals overlap with the standalone OSPF (`3/3`) and connectivity (`9/9`) summaries and are not added as 42 separate checks.

---

## 3. `TC7` — PC-to-PC End-to-End Connectivity (Table 4.4, Source `P`)

Six directed VPCS host-to-host ping tests (`5` ICMP probes per direction; archive filenames `TC01_PC1_to_PC2_Ping.png`–`TC06_PC3_to_PC2_Ping.png`):

| Figure | Archive Filename | Direction | Command | Replies Shown | Verdict |
| --- | --- | --- | --- | --- | --- |
| **Figure 4.8** | [`TC01_PC1_to_PC2_Ping.png`](evidence/pc-to-pc-pings/TC01_PC1_to_PC2_Ping.png) | `PC1 -> PC2` | `ping 192.168.20.10` | `5 of 5` | **PASS** |
| **Figure 4.9** | [`TC02_PC1_to_PC3_Ping.png`](evidence/pc-to-pc-pings/TC02_PC1_to_PC3_Ping.png) | `PC1 -> PC3` | `ping 192.168.30.10` | `5 of 5` | **PASS** |
| **Figure 4.10** | [`TC03_PC2_to_PC1_Ping.png`](evidence/pc-to-pc-pings/TC03_PC2_to_PC1_Ping.png) | `PC2 -> PC1` | `ping 192.168.10.10` | `5 of 5` | **PASS** |
| **Figure 4.11** | [`TC04_PC2_to_PC3_Ping.png`](evidence/pc-to-pc-pings/TC04_PC2_to_PC3_Ping.png) | `PC2 -> PC3` | `ping 192.168.30.10` | `5 of 5` | **PASS** |
| **Figure 4.12** | [`TC05_PC3_to_PC1_Ping.png`](evidence/pc-to-pc-pings/TC05_PC3_to_PC1_Ping.png) | `PC3 -> PC1` | `ping 192.168.10.10` | `5 of 5` | **PASS** |
| **Figure 4.13** | [`TC06_PC3_to_PC2_Ping.png`](evidence/pc-to-pc-pings/TC06_PC3_to_PC2_Ping.png) | `PC3 -> PC2` | `ping 192.168.20.10` | `5 of 5` | **PASS** |

---

## 4. `TC8` — Manual vs. Automated Timing Comparison (Section 4.7.1, Table 4.8, Source `M`)

Three manual CLI configuration runs and three automated `configure_ospf.py` runs were timed across `R1`–`R3`, followed by final OSPF verification:

| Run / Statistic | Manual (s) | Automated (s) | Final OSPF Verification | Evidence |
| --- | --- | --- | --- | --- |
| **Run 1** | `267.31` | `24.57` | `3/3` routers PASS each | [`Manual_vs_Auto_Comparison.png`](evidence/timing-comparison/Manual_vs_Auto_Comparison.png) |
| **Run 2** | `267.79` | `23.65` | `3/3` routers PASS each | [`Fig 4.15`](evidence/timing-comparison/Fig4.15_Manual_Run2_267.79s.png), [`Fig 4.16`](evidence/timing-comparison/Fig4.16_Auto_Run2_23.65s.png), [`Fig 4.17`](evidence/timing-comparison/Fig4.17_Manual_Run2_OSPF_Verification.png) |
| **Run 3** | `208.30` | `23.59` | `3/3` routers PASS each | [`Manual_vs_Auto_Comparison.png`](evidence/timing-comparison/Manual_vs_Auto_Comparison.png) |
| **Mean** | **`247.80`** (`4m 7.80s`) | **`23.94`** | `0` final failures each | **90.34% mean reduction (`10.35×` faster)** |
| **Median** | **`267.31`** | **`23.65`** | `0` final failures each | **91.15% median reduction** |

> **Methodological Notes (Report Section 4.7.1):**
> - Manual Run 2 console shows three `% Invalid input` typos on `R3` prior to manual correction; the `0` failure count reflects final OSPF verification reports rather than intermediate typing errors.
> - Both methods passed final OSPF verification (`3/3` routers) across all runs; `TC8` evaluates recorded configuration duration and final OSPF checks.

---

## 5. `TC10` — SSH Authentication Failure Reporting (Sections 4.7.3 & 4.7.3.1, Table 4.9, Sources `E, J`)

| Stage | Target Router(s) | Expected Outcome | Recorded Outcome | Status | Evidence |
| --- | --- | --- | --- | --- | --- |
| **Initial R1 rejection test** (`4.7.3`) | `R1` (`10.0.0.1`) | Reject incorrect password with `NetmikoAuthenticationException` | Printed `[PASS] Invalid SSH credentials rejected by R1` | **PASS** *(single-router snippet)* | [`Fig 4.21: TC09_Invalid_SSH_Login_Test.png`](evidence/fault-and-ssh/Fig4.21_TC09_Invalid_SSH_Login_Test.png) |
| **Dedicated `TC10` continuation test** (`4.7.3.1`, `15:20:44`) | `R1`, `R2`, `R3` | Log `R1 = AUTH_FAILED`, continue to `R2 = CONNECTED`, `R3 = CONNECTED` | `R1: AUTH_FAILED` (`PASS`), `R2: CONNECTED` (`PASS`), `R3: CONNECTED` (`PASS`) (`3/3` PASS) | **PASS** | [`Fig 4.22: TC10_SSH_Failure_Reporting.png`](evidence/fault-and-ssh/TC10_SSH_Failure_Reporting.png), [`tc10_ssh_failure_report.csv`](reports/tc10_ssh_failure_report.csv) |

---

## 6. `TC11` — Passive-Interface Configuration & Restoration (Section 4.7.4, Table 4.10, Source `Q`)

Executed using [`manage_ospf_passive.py`](../automation/manage_ospf_passive.py) on `R1 FastEthernet0/0` (screenshots retain original archive filenames `TC10_01`–`TC10_07`):

| Figure | Archive Filename | Command / Action | Expected & Observed Outcome | Status |
| --- | --- | --- | --- | --- |
| **Figure 4.23** | [`TC10_01_Before_Passive.png`](evidence/passive-interface/TC10_01_Before_Passive.png) | `python manage_ospf_passive.py status` | `R1` shows two `FULL` neighbours: `2.2.2.2` (`FULL/BDR`) and `3.3.3.3` (`FULL/DROTHER`) | **PASS** |
| **Figure 4.24** | [`TC10_02_Automated_Passive.png`](evidence/passive-interface/TC10_02_Automated_Passive.png) | `python manage_ospf_passive.py passive` (`PASSIVE R1`) | Applied temporary `passive-interface FastEthernet0/0` (unsaved); `R1` neighbour list is empty | **PASS** |
| **Figure 4.25** | [`TC10_03_R2_After_Passive.png`](evidence/passive-interface/TC10_03_R2_After_Passive.png) | `R2#show ip ospf neighbor` | `R2` dropped `R1` and retains only `3.3.3.3` (`FULL/DROTHER`) | **PASS** |
| **Figure 4.26** | [`TC10_04_R3_After_Passive.png`](evidence/passive-interface/TC10_04_R3_After_Passive.png) | `R3#show ip ospf neighbor` | `R3` dropped `R1` and retains only `R2` (`2.2.2.2`, promoted to `FULL/DR`) | **PASS** |
| **Figure 4.27** | [`TC10_05_Automated_Restore.png`](evidence/passive-interface/TC10_05_Automated_Restore.png) | `python manage_ospf_passive.py restore` | Applied `no passive-interface FastEthernet0/0` + `save_config()`; `R1` regained `2.2.2.2` (`FULL/DR`) and `3.3.3.3` (`FULL/DROTHER`) | **PASS** |
| **Figure 4.28** | [`TC10_06_Final_OSPF_Verification.png`](evidence/passive-interface/TC10_06_Final_OSPF_Verification.png) | `python ospf_report.py` (`15:00:25`) | `3/3` router summaries recorded `PASS` ([`ospf_verification_report.csv`](reports/ospf_verification_report.csv)) | **PASS** |
| **Figure 4.29** | [`TC10_07_Final_Connectivity.png`](evidence/passive-interface/TC10_07_Final_Connectivity.png) | `python test_connectivity.py` (`15:03:03`) | Fresh `9/9` router-to-PC pings `100% PASS` ([`connectivity_results.csv`](reports/connectivity_results.csv)) | **PASS** |

> **OSPF Protocol Note:** After `R1` returned, `R2` retained the `DR` role because OSPFv2 DR election is **non-preemptive** (RFC 2328 Section 9.4). The earlier `R1 = DR`, `R2 = BDR` captures (`TC5`) remain valid records of the initial clean-baseline state.

---

## 7. `TC12` — Network Fault Detection & Recovery Sequence (Sections 4.6 & 4.7.2, Table 4.6, Sources `E, F`)

| Sequence Step | Timestamp | `fault_detector.py` Result | Breakdown | Evidence |
| --- | --- | --- | --- | --- |
| **Earlier fault capture** (`4.6`, Table 4.6 `F`) | `2026-11-24 11:53:06` | `24/30 PASS`, `6 FAIL` | `R3 Fa0/0` administratively down/down, missing `192.168.30.0/24` on R1 & R2, `0%` PC3 pings; OSPF transit neighbours stayed `FULL` | [`fault_check_20261124_115306`](reports/reports/fault_check_20261124_115306/fault_report.csv) |
| **1. Before fault** (`TC12`, Fig 4.18) | `2026-11-27 12:40:19` | **30/30 PASS** (`0` faults) | All interfaces, OSPF states, remote routes, and pings healthy | [`Fig 4.18`](evidence/fault-and-ssh/Fig4.18_TC08_01_Fault_Before_124019_30of30.png), [`fault_check_20261127_124019`](reports/reports/fault_check_20261127_124019/fault_report.csv) |
| **2. Fault present** (`R3 Fa0/0` `shutdown`, Fig 4.19) | `2026-11-27 12:42:47` | **24/30 PASS, 6 FAIL** | Exposed `R3 Fa0/0` admin down, missing `192.168.30.0/24` on R1/R2, `0%` PC3 pings | [`Fig 4.19`](evidence/fault-and-ssh/Fig4.19_TC08_02_Fault_Present_124247_24of30.png), [`fault_check_20261127_124247`](reports/reports/fault_check_20261127_124247/fault_report.csv) |
| **3. After recovery** (`no shutdown`, Fig 4.20) | `2026-11-27 12:45:26` | **30/30 PASS** (`0` faults) | Full OSPF route advertisement and PC3 reachability restored | [`Fig 4.20`](evidence/fault-and-ssh/Fig4.20_TC08_03_Fault_Recovered_124526_30of30.png), [`fault_check_20261127_124526`](reports/reports/fault_check_20261127_124526/fault_report.csv) |
