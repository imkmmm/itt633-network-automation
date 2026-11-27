# Verification Evidence (`tests/evidence/`)

All screenshot captures (`Figures 4.1`–`4.29`) and CSV report artifacts are organized by test category and cross-referenced in [`../test-cases.md`](../test-cases.md) (`TC1`–`TC12`):

| Folder | Contents |
| --- | --- |
| [`ospf-verification/`](ospf-verification/) | `Fig 4.1` (`TC01_SSH_Connectivity_SUCCESS.png`), `Fig 4.2`–`Fig 4.7` (`show ip ospf interface`, `show ip ospf neighbor`, `show ip route ospf`), and `Fig 4.14` (`ospf_report.py` output) — `TC1`, `TC4`–`TC6`, `TC9` |
| [`pc-to-pc-pings/`](pc-to-pc-pings/) | `Fig 4.8`–`Fig 4.13` (`TC01_PC1_to_PC2_Ping.png`–`TC06_PC3_to_PC2_Ping.png`) — 6 directed VPCS host-to-host pings (`TC7`) |
| [`timing-comparison/`](timing-comparison/) | `Manual_vs_Auto_Comparison.png` + `Fig 4.15`–`Fig 4.17` — Manual vs. automated stopwatch trials & OSPF checks (`TC8`) |
| [`fault-and-ssh/`](fault-and-ssh/) | `Fig 4.18`–`Fig 4.20` (Before/fault/after `fault_detector.py` sequence — `TC12`), `Fig 4.21` (Initial R1 invalid SSH rejection), and `Fig 4.22` (`TC10_SSH_Failure_Reporting.png` — `TC10`) |
| [`passive-interface/`](passive-interface/) | `Fig 4.23`–`Fig 4.29` (`TC10_01_Before_Passive.png`–`TC10_07_Final_Connectivity.png`) — Automated passive-interface configuration on `R1 Fa0/0`, R2/R3 transition, restoration, and final verification (`TC11`) |
| [`../reports/`](../reports/) | `ospf_verification_report.csv`, `connectivity_results.csv`, `tc10_ssh_failure_report.csv`, and 37 timestamped `reports/` folders |
