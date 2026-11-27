# Network Topology Files

Store your simulator/emulator topology files and exported network diagrams in this folder.

## Section 6 Compliance Checklist
- [ ] **Enterprise / Company Scenario:** Realistic HQ, branches, departments, routers, switches, servers, end-user devices, and WAN links matching your scenario.
- [ ] **Clear Labelling:** Every device name, interface, link/connection, IP address, subnet mask, VLAN, and service is clearly labelled on the exported diagram (`topology-diagram.png` / `.svg`).
- [ ] **Topology Project File:** Include your `.gns3`, `.unl` (EVE-NG), or `.pkt` (Packet Tracer) topology file.
- [ ] **Exclude Heavy Images:** Do **not** commit IOS `.bin`, `.qcow2`, `.vmdk`, `.ova`, or runtime emulator directories (`dynamips/`, `qemu/`, `vpcs/`). They are ignored by `.gitignore` and excluded from the uFuture ZIP so both GitHub and uFuture stay under 100 MB.
