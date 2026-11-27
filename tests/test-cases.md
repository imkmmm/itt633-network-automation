# Test Case Scenarios & Verification Results (Sections 11 & 13)

Adapt these test cases to your selected automation area and topology. Record actual results honestly (including failures, root causes, fixes, and retest results), and link each row to saved command logs or screenshots in [`evidence/`](evidence/README.md).

## Test Matrix

| Test ID | Category | Objective | Procedure / Command | Expected Result | Actual Result | Status | Evidence File |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **TC01** | Device Access | Verify SSH connectivity and authentication to all target devices | Run automation connection test / script against `R1`, `R2`, `R3`, `SW1` | All target devices are reachable and authenticated over SSH | `<fill after test>` | `Pending` | `evidence/TC01_device_access.txt` |
| **TC02** | Deployment | Verify automation deploys configuration changes accurately | Run deployment script; inspect running config on each device (`show running-config`) | Intended settings are applied to the exact target interfaces/devices | `<fill after test>` | `Pending` | `evidence/TC02_deployment.png` |
| **TC03** | Operational State | Verify protocol/service state on devices | Check service state (e.g., `show ip ospf neighbor`, `show vlan brief`, `show access-lists`) | Expected adjacencies/interfaces/services reach intended operational state | `<fill after test>` | `Pending` | `evidence/TC03_operational_state.txt` |
| **TC04** | Forwarding / Routing | Verify routing or switching table population | Check `show ip route` / `show mac address-table` / `show ip dhcp binding` | Expected remote networks/entries appear with intended next hops | `<fill after test>` | `Pending` | `evidence/TC04_routes.txt` |
| **TC05** | Connectivity | Verify end-to-end communication across the network | `ping` / `traceroute` between end-user devices across target LANs/VLANs | Intended end-to-end communication succeeds (0% loss after ARP) | `<fill after test>` | `Pending` | `evidence/TC05_connectivity.png` |
| **TC06** | Automated Verification | Verify automated tool accurately reflects device CLI state | Run verification script and compare its summary with manual CLI checks | Verification script matches actual device state and flags mismatches/errors | `<fill after test>` | `Pending` | `evidence/TC06_verification.txt` |
| **TC07** | Failure & Recovery | Verify resilience / failure handling and recovery | Disable an active link or inject a fault, observe failover/error reporting, then restore | Traffic reconverges via alternate path (or error is logged clearly) and recovers upon restore | `<fill after test>` | `Pending` | `evidence/TC07_recovery.png` |

---

## Failures, Troubleshooting & Retest Log (Section 13)

| Related Test ID | Observed Issue / Failure | Root Cause | Corrective Action Taken | Retest Result & Evidence |
| --- | --- | --- | --- | --- |
| `<e.g., TC01>` | `<e.g., SSH timeout on R2>` | `<e.g., missing crypto key / wrong subnet mask>` | `<e.g., regenerated RSA key, fixed interface IP>` | `<Pass — TC01_retest.txt>` |
