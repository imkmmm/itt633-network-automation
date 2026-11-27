#!/usr/bin/env python3
"""Guided ITT633 GNS3 network automation demonstration.

Runs existing project scripts in a safe order. Only reset_ospf.py changes the
router OSPF configuration automatically; it requires explicit confirmation.
The failure demo is intentionally manual (R3 console shutdown/no shutdown).
"""

import argparse
from pathlib import Path
import subprocess
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
STEPS = {
    "1": ("Remove OSPF process 1 (backs up config and requires confirmation)", "reset_ospf.py"),
    "2": ("Pre-automation baseline: prove OSPF is absent", "pre_automation_check.py"),
    "3": ("Configure OSPF via Python + Netmiko", "configure_ospf.py"),
    "4": ("Verify OSPF neighbors and routes", "verify_ospf.py"),
    "5": ("Run nine router-to-PC connectivity tests", "test_connectivity.py"),
    "6": ("Run integrated health check + backup + reports", "itt633_network_health.py"),
    "7": ("Run fault detection after MANUAL R3 shutdown", "fault_detector.py"),
    "8": ("Optional: run older master automation script", "master_automation.py"),
    "9": ("Optional: run standalone config backups", "backup_config.py"),
}


def run_step(number):
    label, filename = STEPS[number]
    path = SCRIPT_DIR / filename
    print(f"\n{'=' * 66}\nSTAGE {number}: {label}\nFILE: {filename}\n{'=' * 66}", flush=True)
    if not path.is_file():
        print(f"[MISSING] {path}\nCopy this file to ~/itt633-ospf/ first.")
        return False
    result = subprocess.run([sys.executable, str(path)], cwd=str(SCRIPT_DIR), check=False)
    if result.returncode != 0:
        print(f"\n[STOP] {filename} ended with exit status {result.returncode}.")
        return False
    return True


def human_confirm(prompt):
    try:
        return input(prompt + " Type YES to continue: ").strip() == "YES"
    except EOFError:
        return False


def guided():
    print("\n=== ITT633 GUIDED DEMONSTRATION ===")
    print("Only use on your disposable GNS3 demo topology.")
    print("The scripts will ask for SSH credentials on each run.")
    print("Do not save the temporary OSPF-free configuration to NVRAM.")
    if not human_confirm("Are you ready to reset OSPF on R1-R3?"):
        return
    for stage in ("1", "2", "3", "4", "5", "6"):
        if not run_step(stage):
            print("Guided demo stopped. Fix the issue before progressing.")
            return
        if stage in ("3", "4", "5", "6"):
            if not human_confirm("Did the displayed output meet the expected PASS results?"):
                print("Paused so you can troubleshoot; use the menu to resume individual steps.")
                return

    print("\nHealthy network demonstration complete.")
    if not human_confirm("Continue with OPTIONAL simulated fault and recovery?"):
        return

    print("\nOn the R3 GNS3 console ONLY, enter:")
    print("R3#configure terminal")
    print("R3(config)#interface FastEthernet0/0")
    print("R3(config-if)#shutdown")
    print("R3(config-if)#end")
    fault_demo_started = True
    try:
        if not human_confirm("Have you manually shut down R3 FastEthernet0/0?"):
            return
        if not run_step("7"):
            return
        if not human_confirm("Did the detector identify R3 FastEthernet0/0 as down?"):
            return
    finally:
        if fault_demo_started:
            print("\nIMPORTANT: RESTORE R3's LAN now on the GNS3 console:")
            print("R3#configure terminal")
            print("R3(config)#interface FastEthernet0/0")
            print("R3(config-if)#no shutdown")
            print("R3(config-if)#end")

    if not human_confirm("Have you restored R3 FastEthernet0/0 and allowed routes to converge?"):
        return
    if run_step("6"):
        print("\nDemo sequence finished. Verify 30/30 health and 9/9 connectivity results.")


def menu():
    while True:
        print("\n=== ITT633 DEMO MENU ===")
        print("g. Full guided demo: reset -> pre-check -> deploy -> verify -> test -> health -> optional fault")
        for number, (label, _) in STEPS.items():
            print(f"{number}. {label}")
        print("q. Quit")
        selection = input("Choose stage: ").strip().lower()
        if selection == "q":
            return
        if selection == "g":
            guided()
        elif selection in STEPS:
            run_step(selection)
        else:
            print("Unknown option")


def main():
    parser = argparse.ArgumentParser(description="ITT633 group project guided demonstration")
    parser.add_argument("--guided", action="store_true", help="Begin the guided sequence immediately")
    args = parser.parse_args()
    if args.guided:
        guided()
    else:
        menu()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted. If R3 was shut down for the demo, remember to run 'no shutdown' on R3 FastEthernet0/0.")
        sys.exit(130)
