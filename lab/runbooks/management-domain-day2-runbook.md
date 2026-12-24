# Management domain: Day 2 runbook

Chapter 6. Written 2026-12-19 for VCF 9.1.2, for the session on Monday, December 21. It starts from Allen's Day 2 brief and corrects it against Broadcom's 9.1 documentation, read the same day.

- **This file is the how.** Status lives in one place only, the [checklist](management-domain-day2-checklist.md), under the same task numbers. Nothing here has been done yet.
- **Screens** can differ a little from the documentation. If a menu is not where this says it is, note the real path, because the article needs it.
- **Actual names and addresses** are in `lab/_private/day2-inputs.md`, which is not in the repository.

| Class | Meaning |
|---|---|
| Required | Required for operational readiness |
| Recommended | Recommended best practice |
| Optional | Optional lab exercise |
| Follow-up | Do it after this session |
| Deferred | Belongs to a later chapter |

## Running order

The phase numbers and screenshot names are Allen's. The order changes in three places, and the documentation gives the reason for each.

| Order | Phase | Time | Why here |
|---|---|---|---|
| 1 | 1. Baseline | 15 to 30 min | |
| 2 | 2. Management services | 20 to 30 min | |
| 3 | 3. vCenter and ESX | 30 to 45 min | |
| 4 | 4. Network | 30 to 45 min | |
| 5 | 5. NSX | 30 min | |
| 6 | 6A. Fibre Channel | 15 min | Read only |
| 7 | **10. Licensing and depot** | 15 to 30 min | **Moved up.** VCF Single Sign-On requires a VCF license on the management vCenter |
| 8 | 7. Backups | 45 to 60 min, plus run time | Before anything is changed |
| 9 | **6B. NFS datastore** | 20 to 30 min | **Moved after backups.** It is the first real change |
| 10 | 8. Active Directory and VCF SSO | 45 to 90 min | Needs phases 10 and 7 |
| 11 | 9. Certificates, passwords, hosts | 20 to 30 min | Review only |
| 12 | 11. Operations baseline | 20 to 30 min | |
| 13 | 12. Functional tests | 30 to 45 min | |

About 6 to 8 hours. **A good place to stop** is after phase 7: the platform is checked, licensed and protected, and the rest can be another day.

**Stop and fix first** if a management service, vCenter, the NSX cluster or a storage path is unhealthy, or if a local administrator cannot sign in.

---

## Phase 1. Baseline

**Why:** everything later is compared with this. **Needs:** the generated passwords in the password manager.

| Task | Where | Do this | Good result | Screenshot | Class |
|---|---|---|---|---|---|
| 1.1 Emergency access | Each interface, one at a time | Sign in with the local administrator: VCF Operations, SDDC Manager, vCenter, vCenter management on port 5480, NSX Manager on the cluster name, VCF Automation | All sign in. Anything that fails is fixed before going on | None | Required |
| 1.2 Versions and builds | vSphere Client and VCF Operations | Write down the version and build of vCenter, ESX, NSX, SDDC Manager and VCF Operations | Recorded in the checklist. See the patch note below | None | Required |
| 1.3 Overview | VCF Operations, home | Look at health and open alerts | Every alert is listed with a reason or a fix | `01-vcf-operations-overview` | Required |
| 1.4 Inventory | VCF Operations, Inventory | Open the VCF instance | Instance, management domain, vCenter, NSX and four hosts | `02-vcf-instance-inventory` | Required |
| 1.5 Management domain summary | VCF Operations, Inventory, the domain | Record CPU, memory and storage in use | Figures recorded | `03-management-domain-summary` | Required |

**The December 17 patches.** Broadcom released vCenter 9.1.2.0100 and ESX 9.1.2.0100 two days before this was written ([patch list](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/patch-releases-9-1-2-x.html)).

- The vCenter patch resolves three CVEs, described in VMSA-2026-0012.
- Both patches fix file transfers larger than 256 KB that fail on 9.1.2. Broadcom says it usually shows up with backup products that copy files through the datastore. That matters for image based backups of VCF Operations (task 7.8).
- **Proposed:** leave this session on the deployed version, and patch in its own window after the first good backup and before the workload domain. New hosts have to match the management domain's ESX version. Allen decides.

## Phase 2. Management services

**Why:** VCF 9.1 runs fleet services such as the identity broker, the software depot and lifecycle on its own runtime. If they are unhealthy, licensing, backups and sign-on fail later with confusing errors.

| Task | Where | Do this | Good result | Screenshot | Class |
|---|---|---|---|---|---|
| 2.1 Components | VCF Operations, Build > Lifecycle > VCF Management | List the components and their versions | All present and on the 9.1.2 release | `04-vcf-management-components` | Required |
| 2.2 Health | Same page, then the VCF Health view | Check services, runtime and the tasks list | Healthy, and no task running or failed | `05-management-services-health` | Required |
| 2.3 SDDC Manager | SDDC Manager, Inventory > Workload Domains, then Tasks | Open the management domain | Active, four hosts, no failed task | `06-sddc-manager-inventory` | Required |
| 2.4 VCF Inspector | Admin workstation | See the note below | Report saved, findings reviewed | `07-vcf-inspector-health` | Optional |

**VCF Inspector.** A VMware Fling, so it is unsupported. [Broadcom's article](https://blogs.vmware.com/cloud-foundation/2026/07/28/vcf-inspector-fling/) says it is built for VCF 9.1 and does not mention 9.1.2. It needs administrator credentials for a control plane node or SDDC Manager. It also has **repair actions**, such as certificate renewal and DNS restarts. Use the reports only. Skip it if time is short.

**If it goes wrong:** in VCF Operations, look at the failed task's details before retrying. Download the log bundle for the task first, so the evidence survives the retry.

## Phase 3. vCenter and ESX

| Task | Where | Do this | Good result | Screenshot | Class |
|---|---|---|---|---|---|
| 3.1 vCenter appliance | `https://<vcenter>:5480`, Summary and Monitor | Health, disk use, DNS, NTP | All green, both DNS servers listed, time in sync | `08-vcenter-vami-health` | Required |
| 3.2 Hosts | vSphere Client, the cluster, Hosts | Connection state, version, alarms | Four connected, same build, no red alarms | `09-management-cluster-hosts` | Required |
| 3.3 Time and names | Each host, Configure > Time Configuration and TCP/IP | NTP and DNS | Same sources on every host | None | Required |
| 3.4 vSphere HA | Cluster, Configure > vSphere Availability | Read the settings, change nothing | On. Admission control written down, one host failure tolerated | `10-ha-configuration` | Required |
| 3.5 DRS | Cluster, Configure > vSphere DRS | Same | On. Automation level written down | `11-drs-configuration` | Required |
| 3.6 Image compliance | Cluster, Updates > Image, Check Compliance | Check only. **Do not remediate** | Compliant, or the difference is understood | `12-lifecycle-image-compliance` | Required |
| 3.7 NSX Manager placement | Cluster, VMs, then Configure > VM/Host Rules | Which host runs each NSX Manager, and which rules exist | Three managers on three hosts. Do not add a rule if one exists | `13-nsx-manager-placement` | Required |
| 3.8 Room for what comes next | Cluster, Monitor > Utilization | CPU, memory and datastore space, counted with one host down | Enough for the workload domain's vCenter | None | Required |

**Note on 3.6:** the Cisco and NetApp add-ons are not in the image unless somebody added them. That is a later decision, not something to fix on Monday.

## Phase 4. Network

**Why:** a switch that is wrong by one MTU setting looks fine until vMotion or an overlay is busy.

| Task | Where | Do this | Good result | Screenshot | Class |
|---|---|---|---|---|---|
| 4.1 Switches | vSphere Client, Networking, each distributed switch, Configure > Topology | Compare with the choices in Chapter 5 | Two switches, two uplinks each, MTU as designed | `14-distributed-switch-topology` | Required |
| 4.2 Port groups | Each switch, Networks | VLAN and teaming of each port group | VLANs match the [network inventory](../network-inventory.md) | `15-distributed-port-groups` | Required |
| 4.3 VMkernel adapters | Each host, Configure > VMkernel adapters | Adapter, network, TCP/IP stack and MTU of each | Management, vMotion and two TEPs on every host | `16-vmkernel-adapters` | Required |
| 4.4 Physical uplinks | Each host, Configure > Physical adapters | Which adapter serves which switch, speed | Four up, two on each switch | `18-physical-uplink-assignments` | Required |
| 4.5 Management path | Host shell | Test A | No loss | None | Required |
| 4.6 vMotion path | Host shell | Test B, every host to every other host | No loss at 8972 | `17-vmotion-jumbo-frame-test` | Required |
| 4.7 Overlay path | Host shell | Test C, every host to both TEPs of the others | No loss | None | Required |

Turn SSH on for one host at a time, and **off again afterwards**. First see which adapter is which. Do not assume the numbers:

```bash
esxcli network ip interface list
```

```bash
esxcli network ip interface ipv4 get
```

```bash
esxcli network ip netstack list
```

Test A, standard frames on management:

```bash
vmkping -I <management vmk> -d -s 1472 <address of another host>
```

Test B, jumbo frames on vMotion. `-S vmotion` is needed when the adapter is on the vMotion TCP/IP stack:

```bash
vmkping -I <vMotion vmk> -S vmotion -d -s 8972 <vMotion address of another host>
```

Test C, jumbo frames between tunnel endpoints. They live on their own stack:

```bash
vmkping ++netstack=vxlan -d -s 8972 <TEP address of another host>
```

`-d` forbids fragmenting. 8972 is 9000 minus 28 bytes of IP and ICMP headers, so it only fits an MTU of 9000. If the overlay MTU is lower, use that MTU minus 28.

| Result | What it usually means |
|---|---|
| `Message too long` | The adapter or its switch on this host has a smaller MTU |
| No answer at 8972, good at 1472 | Something between the hosts has a smaller MTU: vNIC, fabric interconnect or switch |
| No answer at all | Wrong adapter, wrong stack or wrong VLAN |

Source: Broadcom KB 313061 for tests A and B, seen through search results because the page needs a browser. Test C is the usual form for NSX and is not in that article.

## Phase 5. NSX

**Why:** the workload domain joins this NSX Manager cluster, so a problem here becomes a problem in both domains. **No NSX Manager is taken down on Monday.**

| Task | Where | Do this | Good result | Screenshot | Class |
|---|---|---|---|---|---|
| 5.1 Cluster | NSX Manager on the cluster name, System > Appliances | State of the cluster and all three nodes | Stable, three nodes up, the virtual IP is assigned | `19-nsx-ha-cluster-health` | Required |
| 5.2 Compute manager | System > Fabric > Compute Managers | Connection to vCenter | Registered and Up | `20-nsx-compute-manager` | Required |
| 5.3 Transport nodes | System > Fabric > Hosts (the brief says Nodes > Host Transport Nodes, an older path) | All four hosts | Success and Up, tunnels up where there is overlay traffic | `21-nsx-host-transport-nodes` | Required |
| 5.4 Operational mode | Same place, the transport node profile | Mode of the NSX switch | **Standard**, as chosen in Chapter 5 | Same | Required |
| 5.5 Transport zones | System > Fabric > Transport Zones | Overlay and VLAN zones | As created by VCF. Change nothing | `22-nsx-transport-zones` | Recommended |
| 5.6 Uplink profiles | System > Fabric > Profiles | Teaming, transport VLAN, MTU | Matches the wizard | `23-nsx-uplink-profiles` | Recommended |
| 5.7 TEP pool | Networking > IP Address Pools | Addresses used and free | **Expected: none free.** Four hosts with two tunnel endpoints use the whole pool of eight | `24-nsx-tep-ip-pool` | Required |
| 5.8 Alarms | Home > Alarms | Open alarms | Cleared or explained | None | Required |

**5.7 decides something for Chapter 7.** Four more hosts need eight more addresses. The range is an open question for Allen, not a fault to fix on Monday.

Tunnels can show as down or not at all while no virtual machine uses an overlay network. That is not a failure by itself. Test C in phase 4 proves the path.

## Phase 6A. Fibre Channel

**Why:** this is where the management domain lives. One path missing is invisible until the other one fails.

| Task | Where | Do this | Good result | Screenshot | Class |
|---|---|---|---|---|---|
| 6.1 Adapters | Each host, Configure > Storage Adapters | Both Fibre Channel adapters | Two online, one per fabric | `25-fibre-channel-adapters` | Required |
| 6.2 Paths | Each host, Storage Devices, the LUN, Paths | Count, state and policy | Same count on every host, active paths on both fabrics, none dead | `26-fc-multipathing` | Required |
| 6.3 Datastore | vSphere Client, Storage | Capacity and which hosts see it | Mounted on all four, space recorded | `29-management-domain-datastores` | Required |

```bash
esxcli storage san fc list
```

```bash
esxcli storage core path list
```

```bash
esxcli storage nmp device list
```

Also available if something looks wrong: `esxcli storage core adapter list`, `esxcli storage core device list` and `esxcli storage filesystem list`. Cover WWNs and device IDs in screenshots.

## Phase 10. Licensing and software depot

**Why it moved:** Broadcom's [prerequisites for VCF Single Sign-On](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/fleet-management/managing-identity-and-access-using-vcf-single-sign-on/what-is/points-to-consider-while-setting-up-vmware-cloud-foundation-sso.html) say the management vCenter "must have a VCF license assigned". The evaluation period is 90 days.

| Task | Where | Do this | Good result | Screenshot | Class |
|---|---|---|---|---|---|
| 10.1 Register, offline | VCF Operations, Manage > Licensing > Licenses & Registration, and the VCF Business Services console | See the steps below | Registered, with the license server listed | None | Required |
| 10.2 Assign | Same page, the vCenter | Assign the primary license to the management vCenter. The hosts follow automatically | Licensed | `49-vcf-license-status` | Required |
| 10.3 Capacity | Same page | Cores used and cores left | Enough for the four workload hosts | None | Required |
| 10.4 Depot | VCF Operations, Build > Software Depot (confirm the path) | Connection mode and state | Connected, or offline on purpose. VCF carries over the installer's depot settings | `50-vcf-software-depot` | Required |
| 10.5 Binaries | Binary Management | What the workload domain needs | vCenter 9.1.2 is there, or a download is planned | None | Recommended |

**Offline registration is an exchange of files in both directions, and it is longer than it was in 9.0:**

1. VCF Operations: choose Disconnected and download the **registration** file.
2. Console: upload it, name the instance, download the **verification** file.
3. VCF Operations: import the verification file, download the **confirmation** file.
4. Console: upload the confirmation file. **It is only valid for 3 hours.**
5. Console: add licenses to the license server, download the **license** file.
6. VCF Operations: import the license file, then assign the license.

Afterwards a usage report is due at least every 180 days. Source: [register in disconnected mode](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/licensing/register-vcf-operations/register-vcf-operations-in-disconnected-mode.html).

**Never capture** keys, activation codes, site IDs, depot IDs or account names. The files themselves stay out of this repository.

## Phase 7. Backups

**Why:** from here on the session changes things. **Needs:** an SFTP server outside VCF. [Prerequisites](management-domain-day2-checklist.md#before-monday) are in the checklist. If there is no server on Monday, the session stops at the end of phase 10, because identity should not be changed without a way back.

| Task | Where | Do this | Good result | Screenshot | Class |
|---|---|---|---|---|---|
| 7.1 SDDC Manager and NSX target | VCF Operations, Operate > Administration > SDDC Manager, the instance, Backup Settings > Site Settings | Server, account, directory, confirm the fingerprint, passphrase | Saved. **One setting serves both components** | None | Required |
| 7.2 SDDC Manager schedule | Same tab, SDDC Manager Configurations | Weekly with all seven days ticked, 23:55, on state change, keep 7 | Saved. Backup Now succeeds | `34-sddc-manager-backup-schedule`, `35-sddc-manager-backup-success` | Required |
| 7.3 vCenter | `https://<vcenter>:5480`, Backup > Configure | `sftp://` location, daily 23:55, encrypted, keep 7, all data options | Saved. Back up Now succeeds | `30-vcenter-backup-schedule`, `31-vcenter-backup-success` | Required |
| 7.4 Management services and VCF Automation | VCF Operations, Build > Lifecycle > VCF Management > Backup & Restore | Add Backup Location, then Create Schedule: daily, keep 7 | SFTP status good for every component, first backup good | `32-vcf-management-backup-location`, `33-vcf-management-backup-success` | Required |
| 7.5 NSX | NSX Manager, System > Backup & Restore | **Look only.** VCF set an hourly schedule | Last backup went to the new server | `36-nsx-backup-success` | Required |
| 7.6 Distributed switches | vSphere Client, Networking, right-click each switch, Settings > Export Configuration | Switch and all port groups | Two files, stored outside VCF | `37-vds-configuration-export` | Recommended |
| 7.7 Look at the files | The SFTP server | List the directory | A recent file for each of the four | None | Required |
| 7.8 VCF Operations | A backup product for virtual machines | Image based, daily, keep at least 3 days, quiescing off, all nodes at the same time, not around 2 a.m. | A first job works | None | Recommended |

**What the documentation changes in the brief:**

- **23:55, not 23:00, for vCenter.** SDDC Manager and all vCenter backups have to start within the same 5 minutes so that they match each other.
- **One base directory is enough.** Each component creates its own folders below it. Three directories also work, but SDDC Manager and NSX share one whatever you do.
- **The server name in lower case.** Broadcom warns against capitals in the SFTP address.
- **The server needs both key types,** RSA 2048 with SHA-2 and ECDSA 256. With OpenSSH 9.8 or later, the addresses of SDDC Manager and the NSX Managers have to be exempt from its penalty list (`PerSourcePenaltyExemptList`).
- **New in vCenter 9.1.2:** "Verify server identity" is on by default. Compare the fingerprint before accepting it.
- **Before 7.4, no task may be running** in the management services. A wrong password there is pushed to every component.
- **The license server has no backup.** The documented recovery is a new one and a new registration.
- VCF Operations is **not** in any of the file based backups. Without task 7.8 it has no protection, and the article should say so.

**Watch the disk.** NSX writes every hour, and KB 442696 (seen in search results) says the retention set in SDDC Manager is not applied to NSX in 9.0 and 9.1. The NSX 9.1.2 release notes also describe an upgrade check that fails when too many old backups pile up. Plan a cleanup on the server.

**A successful backup is not a tested restore.** Say that in the article.

Sources: [SDDC Manager and NSX target](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/fleet-management/backup-and-restore-of-cloud-foundation/configure-backup-target-and-schedules-in-vmware-cloud-foundation/reconfigure-sftp-backups-for-sddc-manager-and-nsx-manager.html), [schedules](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/fleet-management/backup-and-restore-of-cloud-foundation/configure-backup-target-and-schedules-in-vmware-cloud-foundation/file-based-backups-for-sddc-manager-and-vcenter-server.html), [vCenter](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/fleet-management/backup-and-restore-of-cloud-foundation/configure-backup-target-and-schedules-in-vmware-cloud-foundation/file-based-backups-for-sddc-manager-and-vcenter-server/configure-a-backup-schedule-for-vcenter-server.html), [management services](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/fleet-management/backup-and-restore-of-cloud-foundation/configure-backup-target-and-schedules-in-vmware-cloud-foundation/configure-sftp-backup-target-in-vmware-cloud-foundation-operations.html), [image based](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/fleet-management/backup-and-restore-of-cloud-foundation/configure-backup-target-and-schedules-in-vmware-cloud-foundation/configure-vmware-cloud-foundation-operations-vm-level-backup.html).

## Phase 6B. NFS datastore for the management domain

**Why:** a second place to put virtual machines, and a target for the Storage vMotion test. Fibre Channel stays the principal storage. Broadcom's [NFS model](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/design/design-library/storage-models-9-x/nfs-storage.html) supports NFS v3 as supplemental storage in the management domain.

| Task | Where | Do this | Good result | Screenshot | Class |
|---|---|---|---|---|---|
| 6.4 Network path | UCS Manager, Meraki, vSphere Client | VLAN 15 on the vNICs and uplinks that will carry it. One MTU from end to end | Confirmed before anything is created | None | Optional |
| 6.5 VMkernel adapters | Each host, on a port group for VLAN 15 | One per host, default TCP/IP stack, no gateway needed in the same subnet | `vmkping` reaches the storage address from every host | None | Optional |
| 6.6 Volume and export | AFF A300, System Manager | A **new** volume and a **new** export rule for these four hosts only | Mounted at its own path | `27-netapp-nfs-volume` | Optional |
| 6.7 Datastore | vSphere Client, cluster, Storage > New Datastore, NFS 3 | Same server name or address and same path for all four hosts | One datastore, mounted on four hosts, read and write | `28-nfs-datastore-wizard`, `29-management-domain-datastores` | Optional |

**Do not touch** an existing export policy, volume, igroup or LUN mapping. Typing the server as a name on one host and an address on another creates two datastores, so let the wizard do all four at once.

This is optional in the sense that the workload domain does not wait for it. If VLAN 15 turns out not to reach these hosts, defer it and move on.

## Phase 8. Active Directory and VCF Single Sign-On

**Why:** named users instead of shared administrator accounts, with one place to manage them.

**Needs:** phase 10 done, phase 7 done, and the Active Directory items from the checklist. **Keep one browser signed in as the local administrator the whole time.**

| Task | Where | Do this | Good result | Screenshot | Class |
|---|---|---|---|---|---|
| 8.1 LDAPS | Admin workstation | The test below, for both domain controllers | Certificate matches the name, `Verify return code: 0` | None | Required |
| 8.2 Open | VCF Operations, Manage > Fleet Management > Identity & Access > VCF SSO Overview | Get Started with SSO, Configure SSO, confirm the prerequisites | The setup page opens | `38-vcf-sso-overview` | Required |
| 8.3 Broker | Choose deployment mode | **Instance (Recommended)**, then the existing broker | Selected | `39-identity-broker-selection` | Required |
| 8.4 Directory | Configure Identity Provider, AD/LDAP | See the values below | Saved | `40-ad-directory-configuration` | Required |
| 8.5 Users and groups | Same wizard | Attribute mapping. With on-demand lookup there is nothing to synchronize | Mapping reviewed | None | Required |
| 8.6 Test Login | Same wizard | Sign in as a directory user | Success | `41-ad-validation-success` | Required |
| 8.7 vCenter and NSX | Enable SSO for vCenter and NSX | Select both | Both configured | `42-vcf-sso-component-selection` | Required |
| 8.8 Roles | Assign VCF Roles, then Look Up | Administrator role for the admin group, read-only role for the read-only group | Both listed | `43-vcf-role-assignments` | Required |
| 8.9 VCF Operations and Automation | VCF SSO Overview, VCF Management tab | Select each, Join VCF SSO | Joined, with roles assigned | `44-vcf-sso-topology` | Recommended |
| 8.10 Prove it | A private browser window | Admin and read-only test users, in vCenter, NSX and VCF Operations | The admin can change things. The read-only user cannot | `45-ad-login-success` | Required |
| 8.11 Local access | Every interface | Sign in with the local administrators again | All still work | None | Required |

```bash
openssl s_client -connect <domain controller>:636 -servername <domain controller> -showcerts </dev/null
```

This shows what the domain controller presents. It runs from the workstation, so it does not prove that the broker can reach it.

**Values for 8.4:** a directory name, both domain controllers as `ldaps://<name>:636`, the CA's root certificate in PEM format, the base DN, the bind account, and `sAMAccountName` or `userPrincipalName` as the search attribute. Tick **On-demand lookup**, new in 9.1.1: membership is checked at sign-in, and nothing has to be synchronized first.

**Decided by the documentation:**

- **Instance, not embedded.** The installer already deployed the broker, Broadcom recommends this mode, and says embedded will be deprecated.
- **Users sign in as `user@domain`.** The `DOMAIN\user` form does not work.
- **The SDDC Manager interface does not accept VCF SSO users.** Only local accounts work there, so leave it out of the test in 8.10. Its API does accept them.
- **After this, vCenter's own identity sources cannot be edited.** VCF Operations manages them.
- ESX hosts keep their local accounts.

**Risk:** the wrong role can lock people out, which is why 8.11 exists. **If the test login fails,** check in this order: certificate chain, name against certificate, bind account, base DN.

Sources: [prerequisites](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/fleet-management/managing-identity-and-access-using-vcf-single-sign-on/what-is/points-to-consider-while-setting-up-vmware-cloud-foundation-sso.html), [deployment mode](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/fleet-management/managing-identity-and-access-using-vcf-single-sign-on/what-is/setting-up-sso/choose-the-deployment-mode.html), [on-demand roles](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/fleet-management/managing-identity-and-access-using-vcf-single-sign-on/what-is/setting-up-sso/assign-a-vcf-role/assign-vcf-roles-for-groups-and-users-using-on-demand-lookup.html), [overview of the steps](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/fleet-management/managing-identity-and-access-using-vcf-single-sign-on/what-is/setting-up-sso.html).

## Phase 9. Certificates, passwords and hosts

**Review only.** No replacement and no rotation without a reason and a good backup.

| Task | Where | Do this | Good result | Screenshot | Class |
|---|---|---|---|---|---|
| 9.1 Certificates | VCF Operations, Manage > Fleet Management > Certificates | Issuer and expiry of each | Dates written down, none close | `46-certificate-management` | Required |
| 9.2 Passwords | VCF Operations, Manage > Fleet Management > Passwords | State and last change of each account | No account expired or disconnected | `47-password-management` | Required |
| 9.3 Password policy | Same area, new in 9.1 | Look at the options. Do not assign one yet | Decision written down | None | Follow-up |
| 9.4 Host services | Each host, Configure > Services | SSH and ESX Shell | Stopped, and not set to start with the host | `48-esxi-security-settings` | Required |
| 9.5 Lockdown mode | Each host, Security Profile | Read the current setting | Decision written down | Same | Follow-up |
| 9.6 Full hardening | | | | None | Deferred |

Certificates are managed in VCF Operations, not in vCenter. The menu names in 9.1 and 9.2 are to be confirmed on screen.

**Allen's earlier ESXi script:** the Ansible host configuration playbook was read, not run. Do not use it on these hosts. It turns on SSH and the ESX Shell, hides the SSH warning, joins hosts to the domain, and creates vMotion and NFS adapters on a standard switch. VCF owns the host networking here. Its NetApp NFS settings could be compared with current NetApp guidance later.

## Phase 11. Operations baseline

| Task | Where | Do this | Good result | Screenshot | Class |
|---|---|---|---|---|---|
| 11.1 VCF integration | VCF Operations, Operate > Administration > Integrations | State of the VCF account | Collecting, no warning | `51-vcf-operations-integration` | Required |
| 11.2 vCenter | Same | Last collection | Within the last few minutes | `52-vcenter-data-collection` | Required |
| 11.3 NSX | Same | Same | Same | `53-nsx-data-collection` | Required |
| 11.4 Logs | Same, or the log management pages | Is the component deployed, and is anything arriving | Recorded either way | `54-log-collection-status` | Recommended |
| 11.5 Dashboards, use cases, network flows | | | Chapters 10 and 11 | None | Deferred |

Log management is its own component in 9.1. If it was not deployed, do not deploy it on Monday. It uses management domain capacity, so decide it with the numbers from task 3.8.

## Phase 12. Functional tests

| Task | Where | Do this | Good result | Screenshot | Class |
|---|---|---|---|---|---|
| 12.1 Test virtual machine | vSphere Client | A small Linux VM on an existing VLAN-backed port group | Boots, has an address, resolves names | `55-test-vm-deployment` | Required |
| 12.2 vMotion | Same VM | To each of the other three hosts, with a ping running | Every move works. Lost pings written down | `56-vmotion-success` | Required |
| 12.3 Storage vMotion | Same VM | From Fibre Channel to NFS and back | Both moves work. Skip it if 6B was deferred | `57-storage-vmotion-success` | Optional |
| 12.4 Final cluster health | Cluster, Summary and Monitor | Compare with phase 3 | No new alarm | `58-final-management-cluster-health` | Required |
| 12.5 Final NSX health | NSX Manager, Home | Compare with phase 5 | No new alarm | `59-final-nsx-health` | Required |
| 12.6 Final overview | VCF Operations, home | Compare with `01` | Before and after, side by side | `60-final-vcf-operations-dashboard` | Required |
| 12.7 NSX Manager failure test | | Only with good backups and its own window | | None | Follow-up |
| 12.8 Host failure test | | Same | | None | Follow-up |

Do not move the management appliances for a screenshot. Delete the test VM at the end, or keep it on purpose for Chapter 10.

## At the end

1. SSH is off on every host.
2. The [readiness gate](management-domain-day2-checklist.md#readiness-gate) is filled in from what was seen, not from memory.
3. Screenshots are in `posts/ch06-management-domain-day2/_inbox/`.
4. Real paths, surprises and times are noted. They are what makes the article worth reading.
