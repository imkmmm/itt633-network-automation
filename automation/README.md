# Automation Scripts & Playbooks

Place all network automation source code, playbooks, and helper modules in this directory.

## Section 5 & Section 9 Guideline Checklist
- [ ] **Single main area:** Focus on one main automation area (e.g., OSPFv2, VLANs/Trunking, ACLs, NAT/PAT, VPN/IPsec, DHCP, NTP, or Config Backup & Verification).
- [ ] **Multi-device execution:** Configure and verify **multiple** network devices (not a single device or single trivial command).
- [ ] **Separate input/inventory:** Read target devices and parameters from `inventory/` and `templates/` rather than hardcoding IPs or credentials in scripts.
- [ ] **Error handling:** Catch and clearly report SSH timeouts, authentication failures, and CLI configuration errors per device.
- [ ] **Post-deployment verification:** Do not assume a script succeeding without exceptions means the network works; retrieve operational state (`show` commands) and compare against expected values.

## Recommended File Layout
- `deploy_config.py` (or Ansible playbook) — Connects over SSH, applies configuration templates, and captures post-automation configs to `configs/post-automation/`.
- `verify_network.py` — Collects operational outputs (e.g., `show ip ospf neighbor`, `show ip route`, `show vlan brief`), compares against expected state, and saves evidence logs under `tests/evidence/`.
