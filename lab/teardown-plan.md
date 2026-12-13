# Teardown and redeployment plan

Status: draft, 2026-12-12. Nothing in the lab has been touched. Nothing here has been checked against the live environment.

This plan was written from the previous documentation: the Zero to VCAP posts and working notes, and the lab's own inventory records. Where it says "the records say", that is what a file says, not what the lab looks like today. Hostnames, addresses and the record-by-record findings are in `lab/_private/teardown-notes.md`, which is not in this repository.

## What the review of the previous documentation found

1. **The physical infrastructure does not need to be rebuilt for a redeploy.** Nothing in the records ties the Cisco UCS configuration, the Meraki switch configuration or the NetApp configuration to the VCF software. A teardown of VCF leaves all three as they are. A few things are worth checking before reusing them, listed under "Reuse checks" below.
2. **The records describe more than one build.** The Zero to VCAP posts describe the original VCF 9.1 deployment. Later inventory records describe changes made after it. Any value taken from the posts may be out of date, so the capture list below is about the live system, not about copying old documentation.
3. **Several things were never saved.** No deployment specification file, no Cisco UCS configuration backup, no map of the ASA A30 LUNs and initiator groups, and no export of the switch layer 3 interfaces. These exist only in the running systems, and some of them disappear with the teardown.
4. **Some virtual machines that must survive may be running inside the environment that is being torn down.** The records are not clear on where every one of them is today. This is the first thing to confirm.
5. **The records disagree in places.** Boot method, MTU values, a VLAN that carries three different names, and the uplinks between the Meraki switches and the fabric interconnects. Each disagreement is in the private notes, and each one is a thing to look at before the teardown.

## Before anything is torn down: what has to survive

Confirm each of these on the live system. Do not start until every line has an answer.

| # | Question | Why |
|---|---|---|
| 1 | Are both domain controllers running outside the eight UCS blades, on storage the redeploy will not touch? | The records say yes. A move onto the workload domain was once planned, so confirm it never happened. |
| 2 | Is any virtual machine you want to keep running on the eight blades or on a datastore used by VCF? | The records show at least two utility virtual machines placed on the workload domain earlier this year. Where they are now is not recorded. |
| 3 | Is the VCF Installer appliance outside the environment, and does it still work once the old vCenter is gone? | Its certificate was issued by the old vCenter according to the records. |
| 4 | Which datastores and LUNs belong to VCF and which do not? | The records do not say what backs the shared VMFS datastore. Wiping the wrong LUN is the one mistake that cannot be undone. |
| 5 | Is anything else using the VLANs or address ranges the old deployment used? | The previous build hit address collisions on the overlay VLAN. |

## Capture list: document, export, back up

"Export" means a file saved somewhere outside the environment. Nothing with a password, key or license in it goes into this repository.

### VCF

- [ ] The version of every component, as shown in the running system.
- [ ] The deployment specification, exported as JSON if the installer still offers it, for the management domain and the workload domain.
- [ ] The list of components that actually exist today: vCenter instances, NSX managers, SDDC Manager, VCF Operations and its collector, VCF Automation, Identity Broker, fleet management, the Supervisor.
- [ ] Deployment sizing choices (the previous build used the smallest options because of host size).
- [ ] Network pools and the address ranges each component uses.
- [ ] License and registration state, and what has to be released or reassigned before the redeploy.
- [ ] vSphere Distributed Switch configuration, exported from vCenter.
- [ ] Host profiles or host configuration that was changed by hand after deployment.
- [ ] Backups: where SDDC Manager and NSX backups go, and whether the last one is recent.

### Cisco UCS

- [ ] A full UCS Manager configuration backup (all configuration, and a full state backup).
- [ ] Service profile templates and which template each blade's service profile is bound to. The records show one service profile no longer bound to its template.
- [ ] The boot policy of every service profile. The records disagree on whether blades boot locally or from SAN.
- [ ] vNIC and vHBA templates: the VLANs on each vNIC, the MTU and the fabric.
- [ ] Pools: MAC, UUID, WWNN, WWPN and management addresses.
- [ ] Uplink ports and port channels on each fabric interconnect, and the QoS system class MTU.
- [ ] Fibre Channel storage ports, VSANs and zoning.
- [ ] Firmware versions, and the BIOS policy (the previous build reduced the core count in BIOS to fit the license).
- [ ] The NTP and DNS settings in UCS Manager.

### Meraki network

- [ ] Switch ports on both MS425-32 switches: which port goes to which device, and whether any are aggregated.
- [ ] How the two MS425-32 switches are joined.
- [ ] Layer 3 interfaces on the switch stack, their DHCP settings and the static routes.
- [ ] The VLAN list on the gateway, with DHCP settings.
- [ ] MTU on the switches and on the gateway.
- [ ] Which VLANs were created for NSX (host overlay, edge overlay, edge uplink, transit) and which of them were actually used.

### NetApp storage

- [ ] ASA A30: SVMs, Fibre Channel interfaces, initiator groups, LUNs and LUN maps, including any boot LUNs. ONTAP version.
- [ ] AFF A300: SVMs, interface groups and VLAN ports, NFS interfaces, export policies and rules, volumes. ONTAP version.
- [ ] For every LUN and volume: what uses it, and whether it belongs to VCF or has to survive.
- [ ] Certificates on both clusters and their expiry dates.

### VLAN and IP addressing

- [ ] One list of every VLAN with its purpose, subnet, gateway, where the gateway lives and the MTU. The records have at least three partial lists that do not agree.
- [ ] Every address and name the VCF components use today.
- [ ] Address ranges used by NSX: overlay pools, edge uplinks, and the blocks used for VPCs and the Supervisor.

### DNS and NTP

- [ ] Every DNS record that belongs to the VCF deployment, forward and reverse. Export the zone.
- [ ] Records that are stale and can be removed.
- [ ] The NTP source the hosts and the VCF components use today. The records give more than one answer.

### Active Directory

- [ ] The identity source configuration: how VCF connects to the directory, and through which component.
- [ ] The bind account and the groups VCF uses, with their locations in the directory.
- [ ] Which vCenter instances are joined to the domain and which use local single sign-on only.

### Certificates

- [ ] Which certificate authority issued the certificates on each component.
- [ ] Anything outside VCF that trusts a certificate issued by the old vCenter.
- [ ] Expiry dates. The records show storage management certificates that are expired or close to it.

### NSX

- [ ] Transport zones, the host switch mode and uplink profiles, and the transport node profile.
- [ ] Overlay address pools.
- [ ] Edge nodes and the edge cluster: size, placement, uplinks.
- [ ] Tier-0 and Tier-1 gateways, routing configuration and static routes, NAT rules.
- [ ] Segments, including any VLAN-backed segments added after deployment.
- [ ] VPC configuration and what the Supervisor uses.
- [ ] The NSX backup configuration and the date of the last successful backup.

### Lessons from the existing deployment

Already written down in the previous documentation, and collected in the private notes with their sources. The ones that change how the redeploy is done:

- Hosts were too small for the larger deployment sizes.
- ESXi certificates have to match the final host names before the deployment starts.
- NTP has to be set on the hosts before the deployment starts.
- The gateway routes at an MTU of 1500, so the overlay gateways were moved to the switch stack.
- The deployment wizard did not use the separate edge overlay VLAN that had been built for it.
- The host switch mode had to stay on Standard for these network adapters.
- Address collisions on the overlay VLAN broke north-south connectivity for the Supervisor.
- NSX backups stopped without anyone noticing.

## Screenshots to capture before the teardown

In the order you would reach them. Blur license keys, serial numbers and anything customer related. Host names and addresses: your call, since the publishing approval for them is still open.

| # | Where | Screen | What must be visible |
|---|---|---|---|
| 1 | VCF Operations | Fleet or inventory overview | Every component and its version |
| 2 | vCenter (each instance) | Hosts and Clusters tree, expanded | Datacenters, clusters, hosts, the virtual machines on them |
| 3 | vCenter (each instance) | Datastores view | Every datastore, type, capacity, free space |
| 4 | vCenter (each instance) | Networking view, each distributed switch | Port groups, uplinks, MTU |
| 5 | vCenter | A host's physical adapters and VMkernel adapters | Adapter to switch mapping, VMkernel services |
| 6 | SDDC Manager or VCF Operations | Workload domains | Both domains and their state |
| 7 | SDDC Manager or VCF Operations | Lifecycle view | Current versions and anything pending |
| 8 | NSX Manager | System overview | Managers, cluster state, version |
| 9 | NSX Manager | Host transport nodes | Every host, its state, host switch mode |
| 10 | NSX Manager | Edge transport nodes and edge cluster | Nodes, size, state |
| 11 | NSX Manager | Tier-0 gateway | Interfaces, routing, high availability mode |
| 12 | NSX Manager | Tier-1 gateways and segments | The list |
| 13 | NSX Manager | Network topology view | The whole picture in one image |
| 14 | vCenter | Supervisor summary | State, version, networking |
| 15 | UCS Manager | Equipment, chassis view | All eight blades and their state |
| 16 | UCS Manager | Service profiles list | Each profile, its template and its blade |
| 17 | UCS Manager | One service profile: boot order, vNICs and vHBAs | The boot policy and the adapter layout |
| 18 | UCS Manager | LAN uplinks on each fabric interconnect | Uplink ports and port channels |
| 19 | UCS Manager | SAN storage ports and VSANs | Fibre Channel ports to the ASA A30 |
| 20 | Meraki dashboard | Switch stack page | How the two MS425-32 switches are joined |
| 21 | Meraki dashboard | Switch ports for each MS425-32 | Port names, speeds, aggregation groups |
| 22 | Meraki dashboard | Switch routing and DHCP | Layer 3 interfaces on the stack |
| 23 | Meraki dashboard | Gateway addressing and VLANs | The VLAN list |
| 24 | ONTAP System Manager, ASA A30 | LUNs and initiator groups | Names, sizes, mappings |
| 25 | ONTAP System Manager, ASA A30 | Fibre Channel interfaces and port status | Both nodes, all paths |
| 26 | ONTAP System Manager, AFF A300 | Volumes and export policies | What is exported to whom |
| 27 | ONTAP System Manager, AFF A300 | Network interfaces and interface groups | NFS interfaces and the ports behind them |
| 28 | DNS manager | The forward zone, filtered to the VCF records | The records as they are today |

Screenshots 1 to 14 are the "before" pictures for the teardown chapter. Screenshots 15 to 28 are mostly for the records, and several of them settle open questions in [hardware-inventory.md](hardware-inventory.md) and [low-level-design.md](low-level-design.md).

## Reuse checks on the physical infrastructure

Not reconfiguration. These are checks that what is there is what the redeploy expects.

| Area | Check |
|---|---|
| Cisco UCS | Every service profile bound to the intended template. Boot policy the same on all eight blades, or different on purpose. vNIC MTU as intended. BIOS core setting still matches the license. |
| Meraki | The links between the switches and the fabric interconnects, and how the two switches are joined, match the drawings. The overlay and uplink VLANs from the previous build still exist and are free of other devices. |
| NetApp | ASA A30 path availability and failover. Which LUN backs the shared VMFS datastore. Certificates renewed. |
| ESXi | Whether the hosts are re-imaged for the redeploy. The previous build installed ESXi fresh, then hardened the hosts and regenerated their certificates before deployment. |

## Proposed order of work

Proposed, not approved.

1. Answer the "what has to survive" questions and move anything that is in the wrong place.
2. Work through the capture list and the screenshots.
3. Take a final NSX and SDDC Manager backup, and confirm where it landed.
4. Release or note the license and registration state.
5. Tear down the VCF software environment. The exact method depends on what is running today and is still to be written, from the official documentation for the installed version.
6. Clean up what the old deployment leaves behind: DNS records, datastores and LUNs that belonged to it, directory objects that are no longer needed.
7. Run the reuse checks.
8. Prepare the hosts for VCF 9.1.2.

## Still to decide before the redeploy

These are also in [design.md](design.md) and the task list.

- Which four blades go to each domain.
- Host names and the address plan for the new domains.
- The NTP source.
- The boot method for the blades.
- NSX and Edge sizing, and whether BGP is possible with the Meraki infrastructure.
- Whether and how to get hands-on time with vSAN for the Administrator exam.
