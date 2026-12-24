# Chapter 6 notes

Started 2026-12-19. This file is in a public repository, so no passwords, keys or real addresses. Nothing from Day 2 has been done yet.

| What | Where |
|---|---|
| Steps | [Runbook](../../lab/runbooks/management-domain-day2-runbook.md) |
| Status, prerequisites, readiness gate | [Checklist](../../lab/runbooks/management-domain-day2-checklist.md) |
| 60 screenshots, 22 marked for the article | [Screenshot tracking](../../tracking/screenshot-tracking.md) |
| Allen's handoff and artwork | `originals/` |

The folder tree in the handoff maps onto these files, so there are no duplicates.

## What the documentation changed

| Handoff | Broadcom's 9.1 documentation | What the runbook does |
|---|---|---|
| Identity in phase 8, licensing in phase 10 | VCF Single Sign-On needs a VCF license on the management vCenter | Licensing before backups and identity |
| NFS in phase 6, backups in phase 7 | | The Fibre Channel check stays in place. NFS is a change, so it moves after the backups |
| vCenter backup at 11 PM | SDDC Manager and all vCenter backups start within the same 5 minutes | Both at 23:55, the time in Broadcom's example |
| Three SFTP directories | Each component creates its own folders. SDDC Manager and NSX share one setting | One base directory, or his layout. Both work |
| Backups cover the platform | VCF Operations needs an image based backup. The license server has none | Its own task, and a sentence in the article |
| Test sign-on in all components | The SDDC Manager interface does not accept single sign-on users | Left out of the test |
| Choose the broker mode | Instance is recommended, embedded will be deprecated | Instance |
| VCF Inspector, diagnostic | It also has repair actions, and 9.1.2 is not mentioned | Optional, reports only |
| No unnecessary updates | vCenter 9.1.2.0100 of December 17 resolves three CVEs | Allen decides. Proposed for its own window |
| Review earlier hardening scripts | The old host playbook turns SSH on and builds a standard switch | Not used on these hosts |

## Discrepancies for Allen

- **Title.** The handoff has an en dash, and the series does not use them. The outline has a comma.
- **Lab name.** The supplied introduction says HumbledGeeks Solutions. The articles so far say HumbleGeeks Solutions. Left as supplied until he chooses.
- **NSX menu.** The handoff gives an older path for host transport nodes. To confirm on screen.

## Certification objectives

From the official guides, as listed in `certifications/`. Only completed tasks go into the article.

| Exam | Objective | Tasks in the runbook | 9.0 against 9.1.2 |
|---|---|---|---|
| Administrator | 4.35 VCF Operations Day 2 operational tasks | Phases 1, 2, 11 | The 9.1 menus are different |
| Administrator | 4.46 VCF SSO using Identity and Access Management | Phase 8 | On-demand lookup is new in 9.1.1 |
| Operations | 4.1 Day 2 tasks in VCF Operations | Phase 11, access control in phase 8 | Same |
| Operations | 4.14 Fleet management: certificates, passwords, SSO | Phases 8 and 9 | Password policies are new in 9.1 |
| Operations | 4.15 Licensing | Phase 10 | License server and confirmation file are new in 9.1 |

Related experience, not a claim of coverage: Administrator 4.49 and 4.60 (NSX components, NSX backup), which Chapter 9 covers, and 4.16 (monitoring vSphere). VKS has no direct objective here. Its 2.4 on identity is in Chapter 12.

## Visuals

| Visual | Recommendation |
|---|---|
| Hero | Ready. Featured image and LinkedIn |
| Three Guardians, Protecting the Kingdom, Keys to the Kingdom | Ready. One each in the NSX, backup and identity sections |
| Foundation Comes to Life, Operational Readiness | Both show green ticks, so only after the checks pass |
| Diagram: backup and recovery | **Draw it.** The most useful one: which component goes where, by which method |
| Diagram: Active Directory and VCF SSO | **Draw it.** Domain controllers outside VCF, broker, components |
| Diagram: management domain, NSX cluster, storage | One drawing instead of three, from the [logical architecture](../../lab/diagrams/logical-architecture.png) |

The diagrams are drawn after Monday, from what was actually configured.

## Sources checked 2026-12-19

Broadcom's 9.1 pages are linked in the runbook next to the step they support.

| Reference | Result |
|---|---|
| TechDocs 9.1: backups, SSO, licensing, passwords, certificates, depot, NFS model | Read |
| Release notes 9.1.2: SDDC Manager, VCF Operations, NSX, vCenter. Patch notes of December 17 | Read, the parts that matter here |
| VCF Inspector, and single sign-on in 9.1.1 (VMware blogs) | Read |
| Security and licensing for 9.1 (VMware blogs) | Open. Not used |
| KB 433972, 462236, 321411, 313061, 442696 | Need a browser with a Broadcom sign-in. Only seen as search results. Allen to open them before the article cites one |
| vStellar, SSO with AD over LDAPS, and bring-up | Blocks automated checks. Allen to open them |

## After Monday

1. Allen drops the screenshots into `_inbox/` and says which tasks are done.
2. Statuses and the gate are filled in, and the two diagrams are drawn.
3. The article is written from the results and reviewed. The WordPress draft is only created when Allen says so.
