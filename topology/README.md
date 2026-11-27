# Network Topology (`topology/`)

## Deployed GNS3 Topology (Report Sections 2.2 & 2.5)

![Deployed GNS3 Topology](gns3-deployed-topology.png)

Built in **GNS3 `2.2.61`** (`021126 group discussion.gns3`): three **Dynamips Cisco 3725** routers running **Cisco IOS 12.4** (`c3725-adventerprisek9-mz.124-15.TC11.image`) and the **Ubuntu `24.04.4 LTS`** automation host (`Ubuntu1-1` / VMware `Ubuntu 1`) connect to a central **Cisco IOSvL2 (`15.2`)** switch, forming the shared `10.0.0.0/24` multiaccess Ethernet transit and SSH management segment:

| Switch Port | Connected Device & Interface | Purpose |
| --- | --- | --- |
| `Gi0/0` | `R1` (`FastEthernet0/0` — `10.0.0.1/24`) | Transit & SSH management |
| `Gi0/1` | `R2` (`FastEthernet0/1` — `10.0.0.2/24`) | Transit & SSH management |
| `Gi0/2` | `R3` (`FastEthernet0/1` — `10.0.0.3/24`) | Transit & SSH management |
| `Gi0/3` | `Ubuntu1-1` (`e0` / `ens33` — `10.0.0.10/24`) | Automation VM SSH management (`ens37` NAT: `192.168.42.118/24`) |

### Departmental LANs & End Hosts

| LAN | Router Gateway Interface | Host & Interface |
| --- | --- | --- |
| `192.168.10.0/24` (LAN 1) | `R1 FastEthernet0/1` (`192.168.10.1/24`) | `PC1 e0` (`192.168.10.10/24`) |
| `192.168.20.0/24` (LAN 2) | `R2 FastEthernet0/0` (`192.168.20.1/24`) | `PC2 e0` (`192.168.20.10/24`) |
| `192.168.30.0/24` (LAN 3) | `R3 FastEthernet0/0` (`192.168.30.1/24`) | `PC3 e0` (`192.168.30.10/24`) |

## Files in This Folder
- [`gns3-deployed-topology.png`](gns3-deployed-topology.png) — Final deployed GNS3 multiaccess OSPFv2 topology diagram (Figure 2.1 in the Final Report).
- [`proposal-topology.pkt`](proposal-topology.pkt) — Initial Cisco Packet Tracer topology created during the proposal phase (`Router0`, `Router1`, `Router2`).

> **Note:** Cisco IOS image binaries and VMware/GNS3 runtime VM snapshots are excluded via [`.gitignore`](../.gitignore) so the repository and uFuture submission archive remain well under `100 MB`.
