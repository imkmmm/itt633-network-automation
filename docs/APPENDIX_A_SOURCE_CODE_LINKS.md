# Appendix A: Python Source Code (GitHub Links for Word Report)

Paste the section below directly under **# APPENDIX A: PYTHON SOURCE CODE** in `ITT633_REPORT ASSIGNMENT.docx`.

---

The complete Python automation scripts, device inventory, network topology, and verification reports for this project are hosted in our GitHub repository:

- **Repository URL:** https://github.com/imkmmm/itt633-network-automation

### Table A.1: Python Automation Scripts and Supporting Files

| No. | File Name | Description | Direct GitHub Link |
| --- | --- | --- | --- |
| 1 | `test_ssh.py` | Verifies Netmiko SSH connectivity to R1–R3 and displays interface status | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/test_ssh.py |
| 2 | `configure_ospf.py` | Deploys OSPFv2 router IDs, area 0 networks, priorities, costs, and passive LAN interfaces | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/configure_ospf.py |
| 3 | `verify_ospf.py` | Displays OSPF neighbours, learned OSPF routes, and routing protocol details | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/verify_ospf.py |
| 4 | `ospf_report.py` | Compares live OSPF state against expected DR/BDR/DROTHER roles and saves `ospf_verification_report.csv` | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/ospf_report.py |
| 5 | `test_connectivity.py` | Executes nine router-to-PC ping tests and saves `connectivity_results.csv` | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/test_connectivity.py |
| 6 | `backup_config.py` | Captures timestamped running-configuration backups for R1–R3 | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/backup_config.py |
| 7 | `pre_automation_check.py` | Validates 24 pre-automation baseline conditions (OSPF absent, local reachability only) | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/pre_automation_check.py |
| 8 | `reset_ospf.py` | Backs up configurations and removes OSPF process 1 and transit interface settings after confirmation | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/reset_ospf.py |
| 9 | `itt633_network_health.py` | Performs 30 integrated interface, OSPF, and ping checks with CSV reports and backups | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/itt633_network_health.py |
| 10 | `fault_detector.py` | Identifies interface, OSPF, and ping failures and saves a diagnostic fault report | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/fault_detector.py |
| 11 | `master_automation.py` | Earlier combined verification, connectivity, and configuration backup script | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/master_automation.py |
| 12 | `demo_runner.py` | Guided demonstration runner executing all workflow stages sequentially or via menu | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/demo_runner.py |
| 13 | `manage_ospf_passive.py` | Automated R1 `FastEthernet0/0` `status` / `passive` / `restore` control (`save_config()` on `restore`) | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/manage_ospf_passive.py |
| 14 | `test_ssh_failure_reporting.py` | TC10 multi-router SSH failure test (invalid R1 password, continues to R2–R3; writes `tc10_ssh_failure_report.csv`) | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/test_ssh_failure_reporting.py |
| 15 | `router_inventory.csv` | Reference inventory table listing R1–R3 management IPs, Router IDs, interfaces, subnets, and priorities | https://github.com/imkmmm/itt633-network-automation/blob/main/inventory/router_inventory.csv |
| 16 | `tests/reports/` | Saved CSV verification outputs, including `tc10_ssh_failure_report.csv` and timestamped run folders | https://github.com/imkmmm/itt633-network-automation/tree/main/tests/reports |
| 17 | `tests/evidence/` | Categorized test evidence screenshots (`T01`–`T13`, `TC10_01`–`TC10_07`, `TC11` timing) | https://github.com/imkmmm/itt633-network-automation/tree/main/tests/evidence |
