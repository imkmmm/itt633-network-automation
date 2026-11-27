# Device Configurations (Before & After Automation)

Section 13 requires comparing device configuration and operational state **before** and **after** automation.

- [`baseline/`](baseline/) — Store each device's manual baseline `running-config` (`R1-baseline.cfg`, `R2-baseline.cfg`, etc.) before running automation, verifying SSH and baseline reachability.
- [`post-automation/`](post-automation/) — Store each device's saved configuration after the automation script/playbook runs (`R1-post.cfg`, `R2-post.cfg`, etc.).
