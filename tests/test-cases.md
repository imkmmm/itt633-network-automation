# Test Case Scenarios & Verification Results (Report Chapter 4 + Project Archives)

This document consolidates the complete verification results from Chapter 4 of the Final Report (`T01`–`T13`) together with the latest project archive outputs (`tc10_ssh_failure_report.csv`, `TC10_01`–`TC10_07` passive-interface testing, and `TC11` / `T11` timing comparisons).

---

## 1. Core Test Matrix (`T01`–`T09`, Report Table 4.1)

| Test ID | Objective & Procedure | Expected Result | Actual Result | Status | Evidence / CSV Report |
| --- | --- | --- | --- | --- | --- |
| **T01** | Collect router data over SSH with `itt633_network_health.py` | Access to R1, R2, R3 | Data & backups collected for R1–R3 | **PASS** | [`reports/health_check_20261126_232805_296404/backup_status.csv`](reports/reports/health_check_20261126_232805_296404/backup_status.csv) |
| **T02** | Run `pre_automation_check.py` before OSPF deployment | Interfaces ready; OSPF absent; local PCs only | `24/24` baseline conditions met (3 local pings `100%`, 6 remote pings `0%`) | **PASS** | [`reports/pre_automation_20261126_232223_155882/pre_automation_report.csv`](reports/reports/pre_automation_20261126_232223_155882/pre_automation_report.csv) |
| **T03** | Inspect router OSPF config & `show ip ospf interface` | Process `1`, area `0`, IDs `1.1.1.1`/`2.2.2.2`/`3.3.3.3`, priorities `200`/`100`/`0`, cost `10`, passive LANs | Intended OSPF settings applied on all 3 routers | **PASS** | [`Fig4.1_R1_OSPF_Interface_DR.png`](evidence/ospf-verification/Fig4.1_R1_OSPF_Interface_DR.png) |
| **T04** | Check `show ip ospf neighbor` & `ospf_report.py` | Two `FULL` neighbors per router; R1 DR, R2 BDR, R3 DROTHER | Expected `FULL` states & roles verified on R1–R3 | **PASS** | [`Fig4.2`](evidence/ospf-verification/Fig4.2_R1_OSPF_Neighbors.png), [`Fig4.3`](evidence/ospf-verification/Fig4.3_R3_OSPF_Neighbors.png), [`ospf_verification_report.csv`](reports/ospf_verification_report.csv) |
| **T05** | Check `show ip route ospf` | Two remote `/24` LAN routes per router | All 6 expected remote `O` routes (`[110/20]`) present | **PASS** | [`Fig4.4`](evidence/ospf-verification/Fig4.4_R1_OSPF_Routes.png), [`Fig4.5`](evidence/ospf-verification/Fig4.5_R2_OSPF_Routes.png), [`Fig4.6`](evidence/ospf-verification/Fig4.6_R3_OSPF_Routes.png) |
| **T06** | Run `test_connectivity.py` (9 router-to-PC pings) | 9 results at `100%` success | `9/9` at `100%` success | **PASS** | [`connectivity_results.csv`](reports/connectivity_results.csv) |
| **T07** | Run `itt633_network_health.py` (integrated health check) | All `30` conditions pass | `30/30 PASS` (`6` interfaces, `3` OSPF processes, `6` neighbors, `6` routes, `9` pings) | **PASS** | [`reports/health_check_20261126_232805_296404/fault_report.csv`](reports/reports/health_check_20261126_232805_296404/fault_report.csv) |
| **T08** | Collect running configs using `itt633_network_health.py` | 1 saved config per router | `3/3` files saved (`R1_backup.txt`–`R3_backup.txt`) | **PASS** | [`reports/health_check_20261126_232805_296404/backup_status.csv`](reports/reports/health_check_20261126_232805_296404/backup_status.csv) |
| **T09** | Inspect `fault_detector.py` during `R3 Fa0/0` shutdown | Identify LAN interface failure & affected routes/pings | `24/30 PASS`, `6 FAIL` detected (`R3 Fa0/0` admin down, missing `192.168.30.0/24` on R1/R2, 0% PC3 pings) | **PASS** *(detection)* | [`reports/fault_check_20261127_124247/fault_report.csv`](reports/reports/fault_check_20261127_124247/fault_report.csv) |

---

## 2. `T10` — PC-to-PC End-to-End Connectivity (`TC01`–`TC06` Host Pings)

All three departmental PC pairs were tested in both directions from VPCS consoles (5 ICMP probes each):

| Subcase | Direction | Command | Replies Shown | Result | Evidence Screenshot |
| --- | --- | --- | --- | --- | --- |
| `TC01` | `PC1 -> PC2` | `ping 192.168.20.10` | `5 of 5` | **PASS** | [`TC01_PC1_to_PC2_Ping.png`](evidence/pc-to-pc-pings/TC01_PC1_to_PC2_Ping.png) |
| `TC02` | `PC1 -> PC3` | `ping 192.168.30.10` | `5 of 5` | **PASS** | [`TC02_PC1_to_PC3_Ping.png`](evidence/pc-to-pc-pings/TC02_PC1_to_PC3_Ping.png) |
| `TC03` | `PC2 -> PC1` | `ping 192.168.10.10` | `5 of 5` | **PASS** | [`TC03_PC2_to_PC1_Ping.png`](evidence/pc-to-pc-pings/TC03_PC2_to_PC1_Ping.png) |
| `TC04` | `PC2 -> PC3` | `ping 192.168.30.10` | `5 of 5` | **PASS** | [`TC04_PC2_to_PC3_Ping.png`](evidence/pc-to-pc-pings/TC04_PC2_to_PC3_Ping.png) |
| `TC05` | `PC3 -> PC1` | `ping 192.168.10.10` | `5 of 5` | **PASS** | [`TC05_PC3_to_PC1_Ping.png`](evidence/pc-to-pc-pings/TC05_PC3_to_PC1_Ping.png) |
| `TC06` | `PC3 -> PC2` | `ping 192.168.20.10` | `5 of 5` | **PASS** | [`TC06_PC3_to_PC2_Ping.png`](evidence/pc-to-pc-pings/TC06_PC3_to_PC2_Ping.png) |

---

## 3. `T11` / `TC11` — Manual vs. Automated Configuration Timing Comparison

Three manual CLI configuration runs and three automated `configure_ospf.py` runs were timed across `R1`–`R3`, followed by final OSPF verification:

| Run / Statistic | Manual (s) | Automated (s) | Final OSPF Verification | Evidence |
| --- | --- | --- | --- | --- |
| **Run 1** | `267.31` | `24.57` | `3/3` routers PASS | [`Manual_vs_Auto_Comparison.png`](evidence/timing-comparison/Manual_vs_Auto_Comparison.png) |
| **Run 2** | `267.79` | `23.65` | `3/3` routers PASS | [`Fig4.8`](evidence/timing-comparison/Fig4.8_Manual_Run2_267.79s.png), [`Fig4.9`](evidence/timing-comparison/Fig4.9_Auto_Run2_23.65s.png), [`Fig4.10`](evidence/timing-comparison/Fig4.10_Manual_Run2_OSPF_Verification.png) |
| **Run 3** | `208.30` | `23.59` | `3/3` routers PASS | [`Manual_vs_Auto_Comparison.png`](evidence/timing-comparison/Manual_vs_Auto_Comparison.png) |
| **Mean** | **`247.80`** (`4m 7.80s`) | **`23.94`** | `0` final failures each | **90.34% time reduction (`10.35×` faster)** |
| **Median** | **`267.31`** | **`23.65`** | `0` final failures each | **91.15% median reduction** |

> **Honest Experimental Notes (Report Section 4.7.1):**
> - Manual Run 2 exhibited three intermediate `% Invalid input` CLI typos on `R3` before manual correction (though final OSPF verification still passed).
> - Stopwatch screenshots capture final elapsed durations rather than uniform automated start/stop boundary logs; additionally, `Auto_Run1_OSPF_Verification.png` (`12:29:54`) and `Auto_Run2_OSPF_Verification.png` (`12:24:04`) had inverted run labels relative to timestamps, though all three automated runs independently passed OSPF verification.

---

## 4. `T12` & `tc10_ssh_failure_report.csv` — Invalid SSH Login & Multi-Router Continuation

| Test Stage | Target Router(s) | Expected Behaviour | Observed Outcome | Status | Evidence |
| --- | --- | --- | --- | --- | --- |
| **Report `T12` (Archive `TC09`)** | `R1` (`10.0.0.1`) | Reject wrong SSH password with `NetmikoAuthenticationException` | Printed `[PASS] Invalid SSH credentials rejected by R1` | **PASS** *(single-router)* | [`Fig4.14_Invalid_SSH_R1_Rejected.png`](evidence/fault-and-ssh/Fig4.14_Invalid_SSH_R1_Rejected.png) |
| **Multi-Router SSH Failure (`test_ssh_failure_reporting.py` → `tc10_ssh_failure_report.csv`, 27 Nov 2026 15:20)** | `R1`, `R2`, `R3` | Log `AUTH_FAILED` on `R1` and continue SSH connections to `R2` & `R3` | `R1`: `AUTH_FAILED` (`PASS`); `R2`: `CONNECTED` (`PASS`); `R3`: `CONNECTED` (`PASS`) (`3/3` PASS) | **PASS** *(multi-router)* | [`test_ssh_failure_reporting.py`](../automation/test_ssh_failure_reporting.py), [`reports/tc10_ssh_failure_report.csv`](reports/tc10_ssh_failure_report.csv) |

---

## 5. `T13` — Fault Detection & Recovery Sequence (Archive `TC08`)

| Sequence Step | Timestamp | `fault_detector.py` Result | Breakdown | Evidence |
| --- | --- | --- | --- | --- |
| 1. Healthy baseline | `12:40:19` | **30/30 PASS** (`0` faults) | All interfaces, OSPF states, routes & pings healthy | [`Fig4.11`](evidence/fault-and-ssh/Fig4.11_Fault_Before_124019_30of30.png), [`fault_check_20261127_124019`](reports/reports/fault_check_20261127_124019/fault_report.csv) |
| 2. Fault injected (`R3 Fa0/0` admin down) | `12:42:47` | **24/30 PASS, 6 FAIL** | Exposed `R3 Fa0/0` `administratively down/down`, missing `192.168.30.0/24` on R1/R2, 0% PC3 pings; transit neighbors stayed `FULL` | [`Fig4.12`](evidence/fault-and-ssh/Fig4.12_Fault_Present_124247_24of30.png), [`fault_check_20261127_124247`](reports/reports/fault_check_20261127_124247/fault_report.csv) |
| 3. Post-recovery (`no shutdown` + convergence) | `12:45:26` | **30/30 PASS** (`0` faults) | Full OSPF routing and PC3 reachability restored | [`Fig4.13`](evidence/fault-and-ssh/Fig4.13_Fault_Recovered_124526_30of30.png), [`fault_check_20261127_124526`](reports/reports/fault_check_20261127_124526/fault_report.csv) |

---

## 6. Project Archive `TC10` (`TC10_01`–`TC10_07`) — Automated Passive-Interface Behaviour & Restoration

Tests conducted on 27 November 2026 (`14:44`–`15:11`) using [`manage_ospf_passive.py`](../automation/manage_ospf_passive.py), [`ospf_report.py`](../automation/ospf_report.py), and [`test_connectivity.py`](../automation/test_connectivity.py) to demonstrate active vs. passive OSPF transit interface behaviour on `R1 FastEthernet0/0`:

| Step ID | Command / Action | Observed Network & Script Result | Status | Evidence Screenshot |
| --- | --- | --- | --- | --- |
| **TC10_01** | `python manage_ospf_passive.py status` | `R1` shows healthy adjacencies: `2.2.2.2` (`FULL/BDR`, `10.0.0.2`, `Fa0/0`) and `3.3.3.3` (`FULL/DROTHER`, `10.0.0.3`, `Fa0/0`) | **PASS** | [`TC10_01_Before_Passive.png`](evidence/passive-interface/TC10_01_Before_Passive.png) |
| **TC10_02** | `python manage_ospf_passive.py passive` | Applied `passive-interface FastEthernet0/0` under `router ospf 1` on `R1` (`[SUCCESS]`, temporary change not saved) | **PASS** | [`TC10_02_Automated_Passive.png`](evidence/passive-interface/TC10_02_Automated_Passive.png) |
| **TC10_03** | `R2#show ip ospf neighbor` | `R2` lost `R1` (`1.1.1.1`) adjacency; only `3.3.3.3` (`FULL/DROTHER` via `Fa0/1`) remained | **PASS** | [`TC10_03_R2_After_Passive.png`](evidence/passive-interface/TC10_03_R2_After_Passive.png) |
| **TC10_04** | `R3#show ip ospf neighbor` | `R3` lost `R1`; `R2` (`2.2.2.2`) promoted from `BDR` to `FULL/DR` via `Fa0/1` | **PASS** | [`TC10_04_R3_After_Passive.png`](evidence/passive-interface/TC10_04_R3_After_Passive.png) |
| **TC10_05** | `python manage_ospf_passive.py restore` | Applied `no passive-interface FastEthernet0/0` and saved config (`save_config()`) on `R1`; neighbors restored (`2.2.2.2 FULL/DR`, `3.3.3.3 FULL/DROTHER`) | **PASS** | [`TC10_05_Automated_Restore.png`](evidence/passive-interface/TC10_05_Automated_Restore.png) |
| **TC10_06** | `python ospf_report.py` (`15:00:25`) | `R1`, `R2`, `R3` all `PASS` (`3/3 PASS`); saved [`ospf_verification_report.csv`](reports/ospf_verification_report.csv) | **PASS** | [`TC10_06_Final_OSPF_Verification.png`](evidence/passive-interface/TC10_06_Final_OSPF_Verification.png) |
| **TC10_07** | `python test_connectivity.py` (`15:03:03`) | All `9/9` router-to-PC pings `100%` `PASS`; saved [`connectivity_results.csv`](reports/connectivity_results.csv) | **PASS** | [`TC10_07_Final_Connectivity.png`](evidence/passive-interface/TC10_07_Final_Connectivity.png) |
