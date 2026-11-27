# Verification Evidence (`tests/evidence/`)

All screenshot captures and CSV report artifacts are organized by test category and cross-referenced in [`../test-cases.md`](../test-cases.md):

| Folder | Contents |
| --- | --- |
| [`ospf-verification/`](ospf-verification/) | `Fig4.1`–`Fig4.7` — `show ip ospf interface`, `show ip ospf neighbor`, `show ip route ospf`, and `ospf_report.py` output (`T03`–`T05`) |
| [`pc-to-pc-pings/`](pc-to-pc-pings/) | `TC01_PC1_to_PC2_Ping.png`–`TC06_PC3_to_PC2_Ping.png` — 6 directed VPCS host-to-host pings (`T10`) |
| [`fault-and-ssh/`](fault-and-ssh/) | `Fig4.11`–`Fig4.14` — Before/fault/after `fault_detector.py` sequence (`T13`) and invalid SSH rejection on R1 (`T12`) |
| [`passive-interface/`](passive-interface/) | `TC10_01`–`TC10_07` — Automated passive-interface test on `R1 Fa0/0`, R2/R3 neighbor transition, restoration, and final verification |
| [`timing-comparison/`](timing-comparison/) | `Manual_vs_Auto_Comparison.png` + `Fig4.8`–`Fig4.10` — Manual vs. automated stopwatch trials & OSPF checks (`T11` / `TC11`) |
| [`../reports/`](../reports/) | `ospf_verification_report.csv`, `connectivity_results.csv`, `tc10_ssh_failure_report.csv`, and 37 timestamped `reports/` folders |
