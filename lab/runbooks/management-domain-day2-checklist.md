# Management domain: Day 2 checklist

Chapter 6. The one place where Day 2 status is kept. The steps are in the [runbook](management-domain-day2-runbook.md), under the same task numbers and in the same order. Written 2026-12-19 for VCF 9.1.2.

**Status:** Not Started, In Progress, Completed, Validated, Blocked, Not Applicable, Deferred. A task becomes Completed when Allen says so, and Validated when there is a screenshot or a result to show for it. Actual names and addresses stay in `lab/_private/`.

## Already known

| Item | Evidence |
|---|---|
| Management domain deployed, High Availability and Small | Completion screen, 2026-12-19 |
| DNS, forward and reverse, for every component | Checked on both domain controllers, and the installer's check passed, 2026-12-18 |
| Time synchronization at deployment | The installer's check passed, 2026-12-18 |
| NSX stage, 99 of 99 tasks, operational mode Standard | Installer screens, 2026-12-19 |
| All appliance names answer on port 443 | Port test only, no sign-in, 2026-12-19 |

## Before Monday

What Allen prepares. The session does not need all of it, so the last column says what waits without it.

| # | Prepare | Detail | Without it | Status |
|---|---|---|---|---|
| P1 | Generated passwords | In the password manager, each one tried once | Nothing can start | Not Started |
| P2 | SFTP server outside VCF | Name, in lower case. Own account and directory, with read and write. Room for 7 days. RSA 2048 and ECDSA 256 host keys. If it runs OpenSSH 9.8 or later, exempt SDDC Manager and the NSX Managers from its penalty list | Phases 7, 6B and 8 wait | Completed 2026-12-22. Ubuntu 24.04 VM outside VCF, upload tested by Allen. Details in `lab/_private/` |
| P3 | Encryption passphrase | One for the backups, in the password manager, not stored inside VCF | Same | Not Started |
| P4 | License access | Sign-in to the VCF Business Services console, with the right role and site | Phases 10 and 8 wait | Completed 2026-12-22, signed in to the console |
| P5 | LDAPS on both domain controllers | A server certificate on each, and the CA's root certificate as a PEM file | Phase 8 waits | Completed 2026-12-23. Server certificates on both DCs, root CA exported as PEM |
| P6 | Bind account | A normal user with read access, password does not expire without notice | Same | Not Started |
| P7 | Groups and test users | VCF-Administrators and VCF-ReadOnly (proposed names), one test user in each, plus the base DN | Same | Not Started |
| P8 | NFS decision | Is VLAN 15 on the vNICs of the management hosts? Four free addresses, volume name and size | Phase 6B is deferred | Not Applicable. NFS removed from the plan by Allen 2026-12-23 |
| P9 | Test VM | A small Linux image, and the port group to use | Phase 12 waits | Not Started |
| P10 | Backup product for VCF Operations | Which one, and does it support 9.1.2 | Task 7.8 is a follow-up | Not Started |
| P11 | Patch decision | vCenter and ESX 9.1.2.0100 of December 17: when. See the runbook, phase 1 | Proposed: after the session | Not Started |
| P12 | VCF Inspector | Download it from the Broadcom Support Portal, if it is wanted | Task 2.4 is skipped | Not Started |

## Tasks

### Phase 1. Baseline

| Task | Class | Screenshot | Status | Result, build or note |
|---|---|---|---|---|
| 1.1 Emergency access | Required |  | Not Applicable | Skipped by Allen 2026-12-22: fresh deployment. Local access is still checked after SSO in 8.11 |
| 1.2 Versions and builds | Required |  | Not Applicable | Skipped by Allen 2026-12-22: fresh 9.1.2 deployment |
| 1.3 Overview | Required | 01 | In Progress | Screenshot 01 received 2026-12-22, taken before registration (banner visible). 1 Immediate finding explained: ESX_RemoteSysLogRule (Best Practice) on all 4 hosts, remote syslog not configured. Still to explain: 1 Critical alert on dc3-hst-esxi01. Inventory: 1 VCF instance, 1 domain, 1 vCenter, 1 cluster, 4 hosts, 17 VMs |
| 1.4 Inventory | Required | 02 | Validated | 2026-12-22: 1 VCF account, 1 vCenter, 1 cluster, 4 hosts, 17 VMs (1 off), 6 datastores, collecting |
| 1.5 Management domain summary | Required | 03 | Validated | 2026-12-22: 16 VMs, 106 vCPU, 335 GB RAM, 8.36 TB provisioned; usable 226.28 GHz, 1.48 TB RAM, 16.35 TB; 64.88% left; vCenter 9.1.2.0100.26005978 |

### Phase 2. Management services

| Task | Class | Screenshot | Status | Result, build or note |
|---|---|---|---|---|
| 2.1 Components | Required | 04 | Validated | 2026-12-22: all 10 VCF management components on 9.1.2.0; SDDC Manager 9.1.2.0.25936686, latest version |
| 2.2 Health | Required | 05 | In Progress | 2026-12-22: vCenter, NSX, management services healthy; ESX hosts 2 Critical (to explain); vSAN not configured (FC/NFS design) |
| 2.3 SDDC Manager | Required | 06 | Validated | 2026-12-22: humbledgeeks MANAGEMENT ACTIVE, 4 hosts, Up-to-date; tasks shown are binary downloads |
| 2.4 VCF Inspector | Optional | 07 | Not Started | |

### Phase 3. vCenter and ESX

| Task | Class | Screenshot | Status | Result, build or note |
|---|---|---|---|---|
| 3.1 vCenter appliance | Required | 08 | Validated | 2026-12-22: VAMI all Good, 9.1.2.0100 build 26005978, NTP .11/.12 OK; time zone changed from Etc/UTC to America/Los_Angeles by Allen's decision |
| 3.2 Hosts | Required | 09 | In Progress | esxi01 Connected, 9.1.2.0.25946735; Hosts tab for all four still to capture |
| 3.3 Time and names | Required |  | Validated | 2026-12-22: NTP and DNS .11/.12 on all four hosts (esxi01 screenshots, esxi02 to 04 confirmed by Allen) |
| 3.4 vSphere HA | Required | 10 | Validated | HA on, admission control 25% CPU / 25% memory, VM monitoring on, Proactive HA off |
| 3.5 DRS | Required | 11 | Validated | Fully Automated, power management off, score 100% |
| 3.6 Image compliance | Required | 12 | Validated | Management-Domain-ESXi-Personality 9.1.2.0.25946735; checked 2026-12-22 9:11 PM, all hosts compliant |
| 3.7 NSX Manager placement | Required | 13 | Validated | system anti-affinity rule for nsx02/03/04 enabled, 0 conflicts |
| 3.8 Room for what comes next | Required |  | Validated | 53.74/301.68 GHz, 358.84/1,534.95 GB, 1.22/16.74 TB used |

### Phase 4. Network

| Task | Class | Screenshot | Status | Result, build or note |
|---|---|---|---|---|
| 4.1 Switches | Required | 14 | Validated | 2026-12-22: vds01 and NSX switch vds02, two uplinks each, MTU 9000 on both (confirmed by Allen) |
| 4.2 Port groups | Required | 15 | Validated | management VLAN 16, vMotion VLAN 17 |
| 4.3 VMkernel adapters | Required | 16 | Validated | 2026-12-22: esxi01 vmk0 mgmt, vmk1 vMotion, vmk10/11 overlay; vMotion works (confirmed by Allen) |
| 4.4 Physical uplinks | Required | 18 | Not Applicable | Skipped by Allen 2026-12-22; switch view shows two uplinks per switch |
| 4.5 Management path | Required |  | Validated | 2026-12-22: ping tests passed, confirmed by Allen; no output captured |
| 4.6 vMotion path | Required | 17 | Validated | 2026-12-22: ping tests passed, confirmed by Allen; no output captured |
| 4.7 Overlay path | Required |  | Validated | 2026-12-22: ping tests passed, confirmed by Allen; no output captured |

### Phase 5. NSX

| Task | Class | Screenshot | Status | Result, build or note |
|---|---|---|---|---|
| 5.1 Cluster | Required | 19 | Validated | 2026-12-23: Stable, three managers, VIP 10.103.16.102, 9.1.2|
| 5.2 Compute manager | Required | 20 | Validated | 2026-12-23: dc3-vcf-vc01 Registered and Up|
| 5.3 Transport nodes | Required | 21 | In Progress | 2026-12-23: 4 hosts Success and Up, cluster Prepared; profile mode screenshot to come|
| 5.4 Operational mode | Required | as above | Not Started | |
| 5.5 Transport zones | Recommended | 22 | Validated | 2026-12-23: management overlay and VLAN zones, 4 nodes each, Up|
| 5.6 Uplink profiles | Recommended | 23 | Validated | 2026-12-23: Load Balance Source, transport VLAN 32|
| 5.7 TEP pool | Required | 24 | Validated | 2026-12-23: 8 of 8 addresses used, two per host; a fifth host needs a larger range|
| 5.8 Alarms | Required |  | Validated | 2026-12-23: 3 open, explained: TEP pool full, remote logging not configured on one manager|

### Phase 6A. Fibre Channel

| Task | Class | Screenshot | Status | Result, build or note |
|---|---|---|---|---|
| 6.1 Adapters | Required | 25 | Not Applicable | Removed from the plan by Allen 2026-12-23: Fibre Channel storage is in daily use |
| 6.2 Paths | Required | 26 | Not Applicable | Removed from the plan by Allen 2026-12-23: Fibre Channel storage is in daily use |
| 6.3 Datastore | Required | 29 | Not Applicable | Removed from the plan by Allen 2026-12-23: Fibre Channel storage is in daily use |

### Phase 10. Licensing and software depot

| Task | Class | Screenshot | Status | Result, build or note |
|---|---|---|---|---|
| 10.1 Register | Required |  | Validated | 2026-12-22, Connected mode (not offline as planned). Activation code applied, licenses added and downloaded. Screenshots x10a to x10i |
| 10.2 Assign | Required | 49 | Validated | 2026-12-22. dc3-vcf-vc01 Fully Licensed, 1 successful assignment, 144 cores and 4 hosts Licensed. Before assignment the banner showed evaluation expiring Mar 19, 2027 |
| 10.3 Capacity | Required |  | Validated | 144 cores used, 168 available, 312 allocated (screenshot 49) |
| 10.4 Depot | Required | 50 | Validated | 2026-12-22: Build > Software Depot, Connected to Broadcom, 35.49 of 999.51 GB used |
| 10.5 Binaries | Recommended |  | Validated | 2026-12-22: confirmed by Allen. Upgrade Binaries 9.1.0.0 and 9.1.1.0 all Downloaded (170 of 477 GB used). Install Binaries tab not captured |

### Phase 7. Backups

| Task | Class | Screenshot | Status | Result, build or note |
|---|---|---|---|---|
| 7.1 SDDC Manager and NSX target | Required |  | Validated | 2026-12-23: external SFTP target registered, configure task Successful |
| 7.2 SDDC Manager schedule | Required | 34, 35 | Validated | 2026-12-23: first backup Successful, schedule set (confirmed by Allen) |
| 7.3 vCenter | Required | 30 | Validated | 2026-12-23: daily schedule active, retain 7, host key checked, first backup started (confirmed by Allen, result not captured) |
| 7.4 Management services and VCF Automation | Required | 32 | Validated | 2026-12-23: location and daily schedule created, retain 7 days (confirmed by Allen, first backup result not captured) |
| 7.5 NSX | Required | 36 | Validated | 2026-12-23: backup Successful, every 4 hours, managed by VCF |
| 7.6 Distributed switches | Recommended | 37 | Not Applicable | Removed from the plan by Allen 2026-12-23 |
| 7.7 Look at the files | Required |  | Not Applicable | Removed from the plan by Allen 2026-12-23 |
| 7.8 VCF Operations | Recommended |  | Not Applicable | Removed from the plan by Allen 2026-12-23; VCF Operations has no image-level backup yet |

### Phase 6B. NFS datastore for the management domain

| Task | Class | Screenshot | Status | Result, build or note |
|---|---|---|---|---|
| 6.4 Network path | Optional |  | Not Applicable | Removed from the plan by Allen 2026-12-23 |
| 6.5 VMkernel adapters | Optional |  | Not Applicable | Removed from the plan by Allen 2026-12-23 |
| 6.6 Volume and export | Optional | 27 | Not Applicable | Removed from the plan by Allen 2026-12-23 |
| 6.7 Datastore | Optional | 28, 29 | Not Applicable | Removed from the plan by Allen 2026-12-23 |

### Phase 8. Active Directory and VCF Single Sign-On

| Task | Class | Screenshot | Status | Result, build or note |
|---|---|---|---|---|
| 8.1 LDAPS | Required |  | Validated | 2026-12-23: both domain controllers answer LDAPS (TLS 1.3), certificate names match, issued by the lab root CA, expire Apr 2027 |
| 8.2 Open | Required | 38 | Validated | 2026-12-23: Configure VCF SSO opened |
| 8.3 Broker | Required | 39 | Validated | 2026-12-23: Instance mode, identity broker dc3-vcf-vidb |
| 8.4 Directory | Required | 40 | Validated | 2026-12-23: AD over LDAPS with the lab root CA, domain controllers found through DNS, on-demand lookup |
| 8.5 Users and groups | Required |  | Validated | 2026-12-23: default attribute mappings, userName from sAMAccountName |
| 8.6 Test Login | Required | 41 | Validated | 2026-12-23: test login with a directory account succeeded |
| 8.7 vCenter and NSX | Required | 42 | Validated | 2026-12-23: management vCenter and NSX configured for VCF SSO (2/2), setup finished |
| 8.8 Roles | Required | 43 | Validated | 2026-12-23: admin group assigned VCF Administrator across the broker's components; read-only group deferred |
| 8.9 VCF Operations and Automation | Recommended | 44 | Validated | 2026-12-23: VCF Operations, VCF Automation and Salt RaaS joined to VCF SSO |
| 8.10 Prove it | Required | 45 | In Progress | 2026-12-23: directory admin login to NSX through VCF SSO works |
| 8.11 Local access | Required |  | Validated | 2026-12-23: local admin accounts still sign in after VCF SSO was enabled |

### Phase 9. Certificates, passwords and hosts

| Task | Class | Screenshot | Status | Result, build or note |
|---|---|---|---|---|
| 9.1 Certificates | Required | 46 | Validated | 2026-12-23: VCF management and instance certificates active, none expiring soon |
| 9.2 Passwords | Required | 47 | Validated | 2026-12-22: SDDC Manager Password Management, all 10 accounts Active |
| 9.3 Password policy | Follow-up |  | Not Started | |
| 9.4 Host services | Required | 48 | Not Applicable | Skipped by Allen 2026-12-23: host SSH warning accepted for the lab |
| 9.5 Lockdown mode | Follow-up | as above | Not Started | |
| 9.6 Full hardening | Deferred |  | Deferred | |

### Phase 11. Operations baseline

| Task | Class | Screenshot | Status | Result, build or note |
|---|---|---|---|---|
| 11.1 VCF integration | Required | 51 | Validated | 2026-12-23: VCF account, management vCenter and NSX all collecting |
| 11.2 vCenter | Required | 52 | Validated | 2026-12-23: management vCenter collecting |
| 11.3 NSX | Required | 52 | Validated | 2026-12-23: NSX collecting, shown in the same screenshot as vCenter |
| 11.4 Logs | Recommended | 54 | Deferred | Log management is planned for a later chapter |
| 11.5 Dashboards, use cases, network flows | Deferred |  | Deferred | |

### Phase 12. Functional tests

| Task | Class | Screenshot | Status | Result, build or note |
|---|---|---|---|---|
| 12.1 Test virtual machine | Required | 55 | Deferred | Skipped by Allen 2026-12-23 |
| 12.2 vMotion | Required | 56 | Deferred | Skipped by Allen 2026-12-23 |
| 12.3 Storage vMotion | Optional | 57 | Not Applicable | No NFS datastore (removed from the plan 2026-12-23) |
| 12.4 Final cluster health | Required | 58 | Deferred | Skipped by Allen 2026-12-23 |
| 12.5 Final NSX health | Required | 59 | Deferred | Skipped by Allen 2026-12-23 |
| 12.6 Final overview | Required | 60 | Deferred | Skipped by Allen 2026-12-23 |
| 12.7 NSX Manager failure test | Follow-up |  | Deferred | Skipped by Allen 2026-12-23 |
| 12.8 Host failure test | Follow-up |  | Deferred | Skipped by Allen 2026-12-23 |

## Readiness gate

Filled in at the end of the session. All of it has to be Passed or Deferred with a reason before Chapter 7. The workload domain still has [its own checks](workload-domain-deployment-checklist.md).

| # | Check | From tasks | Result | Evidence or reason |
|---|---|---|---|---|
| 1 | Management services healthy | 2.1, 2.2 | Pending | |
| 2 | Management vCenter healthy | 3.1 | Pending | |
| 3 | Four hosts operational | 3.2, 3.3 | Pending | |
| 4 | Three NSX Managers healthy | 5.1 | Pending | |
| 5 | Transport nodes validated | 5.3, 5.4 | Pending | |
| 6 | Fibre Channel principal storage healthy | 6.1 to 6.3 | Not Applicable | Removed from the plan by Allen 2026-12-23, storage in daily use |
| 7 | NFS validated or deferred | 6.4 to 6.7 | Deferred | Removed from the plan by Allen 2026-12-23 |
| 8 | Network connectivity validated | 4.1 to 4.7 | Pending | |
| 9 | vMotion tested | 12.2 | Deferred | Functional tests skipped by Allen 2026-12-23 |
| 10 | Infrastructure backups successful | 7.1 to 7.5, 7.7 | Pending | |
| 11 | Local administrator access verified | 1.1, 8.11 | Pending | |
| 12 | Active Directory and VCF SSO validated or deferred | 8.1 to 8.10 | Pending | |
| 13 | Licensing reviewed | 10.1 to 10.3 | Pending | |
| 14 | Software depot ready | 10.4, 10.5 | Pending | |
| 15 | Capacity reviewed | 3.8 | Pending | |
| 16 | TEP pool capacity reviewed | 5.7 | Pending | |
| 17 | Critical issues resolved or documented | All | Pending | |

**Minimum for Chapter 7:** everything except 7 and 12, which can be deferred. Without row 12 the workload domain still deploys, and its administrators stay local until sign-on is done.

## Issues found

| Date | Task | What | Severity | Resolution |
|---|---|---|---|---|
| | | | | |
