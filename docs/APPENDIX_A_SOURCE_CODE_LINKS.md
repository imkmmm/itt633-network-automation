# Appendix A: Python Source Code (GitHub Links for Word Report)

Reference table matching **Appendix A (`A.1`–`A.14`)** of `ITT633_REPORT ASSIGNMENT.pdf`:

- **Repository URL:** https://github.com/imkmmm/itt633-network-automation

### Table A.1: Python Source Files and Supporting Repository Paths

| Ref | File / Path | Description | Direct GitHub Link |
| --- | --- | --- | --- |
| `A.1` | `test_ssh.py` | Verifies Netmiko SSH connectivity to R1–R3 and displays interface status (`TC1`) | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/test_ssh.py |
| `A.2` | `reset_ospf.py` | Backs up configurations and removes OSPF process 1 and transit interface settings after confirmation | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/reset_ospf.py |
| `A.3` | `pre_automation_check.py` | Validates 24 pre-automation baseline conditions (OSPF absent, local reachability only) | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/pre_automation_check.py |
| `A.4` | `configure_ospf.py` | Deploys and saves OSPFv2 router IDs, area 0 networks, priorities, cost `10`, and passive LAN interfaces (`TC2`) | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/configure_ospf.py |
| `A.5` | `verify_ospf.py` | Displays OSPF neighbours, learned OSPF routes, and routing protocol details | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/verify_ospf.py |
| `A.6` | `ospf_report.py` | Compares live OSPF state against expected DR/BDR/DROTHER roles and saves `ospf_verification_report.csv` (`TC9`) | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/ospf_report.py |
| `A.7` | `test_connectivity.py` | Executes nine router-to-PC ping tests and saves `connectivity_results.csv` | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/test_connectivity.py |
| `A.8` | `fault_detector.py` | Identifies interface, OSPF, and ping failures and saves a diagnostic fault report (`TC12`) | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/fault_detector.py |
| `A.9` | `itt633_network_health.py` | Performs 30 integrated interface, OSPF, and ping checks with CSV reports and backups (`TC9`) | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/itt633_network_health.py |
| `A.10` | `backup_config.py` | Captures timestamped running-configuration backups for R1–R3 | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/backup_config.py |
| `A.11` | `master_automation.py` | Earlier combined verification, connectivity, and configuration backup script | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/master_automation.py |
| `A.12` | `demo_runner.py` | Guided demonstration runner executing workflow stages sequentially or via menu | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/demo_runner.py |
| `A.13` | `test_ssh_failure_reporting.py` | `TC10` multi-router SSH failure test (invalid R1 password, continues to R2–R3; writes `tc10_ssh_failure_report.csv`) | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/test_ssh_failure_reporting.py |
| `A.14` | `manage_ospf_passive.py` | `TC11` automated R1 `FastEthernet0/0` `status` / `passive` / `restore` control (`save_config()` on `restore`) | https://github.com/imkmmm/itt633-network-automation/blob/main/automation/manage_ospf_passive.py |
| — | `router_inventory.csv` | Reference inventory table listing R1–R3 management IPs, Router IDs, interfaces, subnets, priorities, and cost | https://github.com/imkmmm/itt633-network-automation/blob/main/inventory/router_inventory.csv |
| — | `tests/reports/` | Saved CSV verification outputs, including `tc10_ssh_failure_report.csv` and 37 timestamped run folders | https://github.com/imkmmm/itt633-network-automation/tree/main/tests/reports |
| — | `tests/evidence/` | Categorized test evidence screenshots (`Figures 4.1`–`4.29`, `TC1`–`TC12`) | https://github.com/imkmmm/itt633-network-automation/tree/main/tests/evidence |
