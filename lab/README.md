# The HumbleGeeks Solutions lab

Everything about the lab that supports the series.

This is a dedicated learning and demonstration environment. It is not a supported production reference architecture, and nothing here should be read as one.

| File | Contents |
|---|---|
| [hardware-inventory.md](hardware-inventory.md) | What is physically in the lab |
| [design.md](design.md) | High-level design: the VCF 9.1.2 target and the design decisions, with the reasoning |
| [low-level-design.md](low-level-design.md) | Low-level design: physical connectivity, link by link |
| [network.md](network.md) | VLAN and IP addressing inventory |
| [diagrams/](diagrams/) | Editable Draw.io sources and exports of the architecture drawings |
| [teardown-plan.md](teardown-plan.md) | What to capture before the teardown, the screenshot list, reuse checks and the proposed order of work |
| [deployment-log.md](deployment-log.md) | What was deployed, when, and how it went |
| [issues.md](issues.md) | Problems hit along the way and how they were resolved |

## How to read these documents

Every statement carries one of three labels. They are not interchangeable.

| Label | Meaning |
|---|---|
| **Confirmed** | Allen has stated it for the current lab. The date and source are given. |
| **Proposed** | A design decision for the new deployment. Not built, not validated, may change. |
| **Open** | Not known yet, or two sources disagree. Nothing is written as fact until Allen settles it. |

"Previous build" means the VCF 9.1 deployment documented in the Zero to VCAP series. It describes what was there before the teardown, not what will be built.

## What is published here

This repository is public. Until Allen approves the actual values for publication, these documents carry VLAN IDs and purposes only. Subnets, IP addresses and hostnames are kept in a local file that is not committed.

Passwords, license keys, activation codes and anything belonging to a customer or employer never appear here.
