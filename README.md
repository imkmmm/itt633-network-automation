# ITT633 Network Automation Project

## Course & Submission Information

| Item | Details |
| --- | --- |
| **Course** | ITT633 — Wide Area Network Technologies and Services |
| **Semester** | September 2026 – January 2027 |
| **Faculty / University** | Faculty of Computer and Mathematical Sciences (FSKM), Universiti Teknologi MARA (UiTM) |
| **Lecturer** | Kamarul Ariffin Bin Abdul Basit |
| **Group** | Group 5A / 5B *(update to your exact group)* |
| **Submission Platform** | uFuture *(submitted by Group Leader only, max 100 MB per file)* |

---

## Group Members (4 Students, Mixed Gender)

> **Guideline Rule (Sections 3 & 8):** List the **Group Leader first** and label their role clearly across the proposal, final report, slides, and all project documents. Use actual 10-digit student IDs and **do not** include state of origin.

| Order | Role | Full Name | Student ID | Assigned Responsibilities |
| --- | --- | --- | --- | --- |
| 1 | **Group Leader** | `<Leader Full Name>` | `2025XXXXXX` | Project coordination, `<tasks>` |
| 2 | Member | `<Member 2 Full Name>` | `2025XXXXXX` | `<tasks>` |
| 3 | Member | `<Member 3 Full Name>` | `2025XXXXXX` | `<tasks>` |
| 4 | Member | `<Member 4 Full Name>` | `2025XXXXXX` | `<tasks>` |

---

## Project Overview

- **Company Scenario (Section 6):** `<Describe your imaginary or realistic enterprise company, sites (HQ/branches), and networking problem.>`
- **Selected Main Automation Area (Section 4):** `<Choose ONE main area, e.g., Multiaccess OSPFv2 / VLANs & Trunking / ACLs / NAT-PAT / VPN-IPsec / DHCP / NTP / Config Backup & Verification>`
- **Objectives & Measurable Success Criteria (Section 5):**
  1. Automate configuration deployment across multiple network devices (`R1`, `R2`, `R3`, `SW1`, etc.).
  2. Perform automated post-deployment verification and compare before/after device states.
  3. Validate operational behaviour and failure recovery (`TC01`–`TC07`) with saved command outputs and screenshots.

---

## Network Topology & IP Addressing Summary

Place your topology project files and exported labelled diagram (`topology-diagram.png`) inside [`topology/`](topology/README.md).

| Device | Site / Role | Management IP | Key Interfaces & Subnets |
| --- | --- | --- | --- |
| `R1` | HQ Core Router | `192.168.100.1` | `<e.g., G0/0: 10.0.12.1/30, G0/1: 192.168.10.1/24>` |
| `R2` | Branch 1 Router | `192.168.100.2` | `<e.g., G0/0: 10.0.12.2/30, G0/1: 192.168.20.1/24>` |
| `R3` | Branch 2 Router | `192.168.100.3` | `<update with your topology>` |
| `SW1` | HQ Access Switch | `192.168.100.11` | `<update with your topology>` |

---

## Repository Structure (Mapped to uFuture Deliverables)

| Path | Purpose | uFuture Deliverable |
| --- | --- | --- |
| [`automation/`](automation/README.md) | Automation scripts, playbooks, and verification logic | Deliverable 3 (`.zip`) |
| [`inventory/`](inventory/README.md) | Device inventories (`devices.yaml`) and input variables | Deliverable 3 (`.zip`) |
| [`templates/`](templates/README.md) | Jinja2 / configuration templates | Deliverable 3 (`.zip`) |
| [`topology/`](topology/README.md) | GNS3 / EVE-NG / Packet Tracer files and labelled diagram | Deliverable 3 (`.zip`) |
| [`configs/`](configs/README.md) | Baseline (before) and post-automation (after) device configs | Deliverable 3 (`.zip`) |
| [`tests/`](tests/test-cases.md) | Test case matrix (`TC01`–`TC07`) and verification evidence | Deliverable 3 (`.zip`) |
| [`docs/proposal/`](docs/proposal/proposal-checklist.md) | Proposal checklist (Section 8) | Pre-dev approval |
| [`docs/report/`](docs/report/report-outline.md) | Final Report outline (Chapters 1–5) | Deliverable 1 (`.pdf`) |
| [`docs/slides/`](docs/slides/slides-outline.md) | Presentation slides & demo checklist | Deliverable 2 (`.pptx`) |
| [`docs/CONTRIBUTIONS.md`](docs/CONTRIBUTIONS.md) | Individual member contribution log (Section 18) | Included in Report & Repo |
| [`scripts/package-submission.ps1`](scripts/package-submission.ps1) | Packages Deliverable 3 into a <100 MB `.zip` archive | Packaging helper |

---

## Setup & Execution Instructions

### 1. Prerequisites
- Python 3.10+ (`python --version`)
- Network simulator/emulator running your topology (GNS3, EVE-NG, or Cisco Packet Tracer) with SSH reachability from your control host
- Git

### 2. Environment Setup (Windows PowerShell)
```powershell
# Clone the repository
git clone https://github.com/<your-username>/<your-repo-name>.git
cd itt633-project

# Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install automation dependencies
pip install -r requirements.txt

# Configure credentials from template (never commit .env)
Copy-Item .env.example .env
```
Edit `.env` with your lab device SSH username, password, and enable secret, then copy [`inventory/devices.example.yaml`](inventory/devices.example.yaml) to `inventory/devices.yaml` and update your device management IPs.

### 3. Execution Workflow
```powershell
# 1. Capture baseline configurations (before automation) into configs/baseline/
# 2. Run deployment script across target devices
python automation/deploy_config.py

# 3. Run automated verification & save outputs/evidence
python automation/verify_network.py
```
*(Update the exact script filenames above once your group implements them in [`automation/`](automation/README.md).)*

### 4. Package Deliverable 3 (`.zip`) for uFuture
Before uploading to uFuture, generate the clean submission archive (excludes `.git`, `.venv`, `.env`, `docs/`, and heavy VM/IOS images so the file stays well below 100 MB):
```powershell
.\scripts\package-submission.ps1
```
This creates `dist\ITT633_Project_Files.zip` and verifies that it is under the 100 MB limit. Submit `Report.pdf`, `Slides.pptx`, and `ITT633_Project_Files.zip` via the **Group Leader's** uFuture account.

---

## Originality & AI Disclosure (Section 15)
All group members must understand, explain, modify, test, and verify every script, configuration, and document in this repository. Cite all external tutorials, documentation, and AI tools used in the Final Report references.
