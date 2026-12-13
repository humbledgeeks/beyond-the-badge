# Lab hardware inventory

Last updated: 2026-12-12

Source for "Confirmed": Allen's handoff of 2026-12-12 (`response-to-checklist.md` and the three drawings) and his follow-up answers the same day. He also confirmed that the physical infrastructure is unchanged from the previous build.

Labels are explained in [README.md](README.md).

## Compute

| Item | Detail | Status |
|---|---|---|
| Chassis | 1 x Cisco UCS 5108 | Confirmed |
| Blades | 7 x Cisco UCS B200 M4 and 1 x Cisco UCS B200 M5. The M5 is in chassis slot 1. | Confirmed. Allen checked UCS Manager on 2026-12-12 and it matches. |
| Memory | 512 GB in slots 1, 4, 5 and 6. 384 GB in slots 2, 3, 7 and 8. 3,584 GB in total. | Confirmed. Allen checked UCS Manager on 2026-12-12 and it matches. |
| CPUs | Exact models not recorded | Open. See open item 1. |
| CPU support on VCF 9 | VCF deploys on these blades with a CPU support warning. Allen accepts that because this is a lab for learning. | Confirmed by Allen, 2026-12-12. See the note below. |
| Fabric interconnects | 2 x Cisco UCS 6332-16UP (FI-A and FI-B) | Confirmed |
| Chassis links | Two 10 GbE links per fabric | Confirmed. Matches the published FlexPod post. |
| Adapters (VIC), IOM model | Not recorded | Open |
| Boot device | Not confirmed for the new build | Open. See open item 2. |

## Network

| Item | Detail | Status |
|---|---|---|
| Core switches | 2 x Cisco Meraki MS425-32 | Confirmed. Matches the published workload domain post. |
| Access switches | 2 x Cisco Meraki MS350-48 | Previously documented. Allen asked for the inventory to be reconciled. Matches the published workload domain post. |
| MS350-24X | Left off the lab drawings at Allen's request | Confirmed (omit). It still appears on the supplied logical drawing. |
| Juniper | None in the lab topology | Confirmed |
| Links between the MS425-32 switches | Two 40 Gb stack ports | Per the lab network record of 2026-10-03. Allen decided on 2026-12-12 that the article, drawing and documents match that record. Not re-checked on the live switches since. |
| Uplinks to the fabric interconnects | Each MS425-32 gives one 10 GbE link to each FI. Two independent cross-stack LACP groups, two links per FI. | Link count per the lab network record of 2026-10-03 (Allen, 2026-12-12: match that record). It replaces the four links per FI in the handoff and the supplied drawing. The LACP grouping is Allen's statement; the record carries no aggregation data. |
| Gateway and firewall | A Meraki MX was the layer 3 gateway in the previous build | Open. It is not on the supplied drawings. See open item 4. |

## Storage

| Item | Detail | Status |
|---|---|---|
| NetApp ASA A30 | Fibre Channel, direct to the fabric interconnects. No external FC switch. | Confirmed |
| ASA A30 cabling | Node 1 has two FC links to FI-A. Node 2 has two FC links to FI-B. | Confirmed by Allen, with path availability and failover to be verified before deployment. See open item 5. |
| NetApp AFF A300 | Each node has one 10 GbE link to each Meraki switch, with a separate LACP interface group per node | Confirmed |
| AFF A300 role | NFS v3 supplemental storage | Proposed for the new deployment |
| ONTAP versions | Not recorded for the new build | Open |

## Supporting infrastructure, outside VCF

| Item | Detail | Status |
|---|---|---|
| Domain controllers | DC1 and DC2, Windows Server 2025 | Confirmed |
| Directory and DNS | Domain humbledgeeks.com, with AD-integrated DNS | Confirmed |
| Where they run | Independent ESXi infrastructure, outside VCF | Confirmed |
| During the teardown | Stay available | Confirmed |
| NTP source | Not stated for the new build | Open |

## What the previous build recorded

These come from the published Zero to VCAP articles. They describe the build that is being torn down.

| Item | What was published | Where |
|---|---|---|
| Blade mix | One B200 M5 in slot 1 and seven B200 M4 in slots 2 to 8 | FlexPod foundation post |
| A workload host on M5 | The host summary screenshot in the VKS post shows a UCSB-B200-M5 | VKS post |
| Core count | 264 cores across 8 hosts, trimmed through the UCS BIOS to fit a 256 core subscription | Licensing post |
| Host roles | Hosts 1 to 4 in the management domain, hosts 5 to 8 in the workload domain | Deployment and workload domain posts |
| UCS firmware | Host firmware package 4.2(3e) | FlexPod foundation post |
| vNIC layout | Six vNICs and two vHBAs per service profile | FlexPod foundation post |
| FI uplinks | Described as "40 Gb aggregates" to the Meraki stack | Workload domain post |
| Switch MTU | 9578 on the Meraki switches | Workload domain post |
| VCF version | Deployed as 9.1.0.0, later upgraded | Deployment and lifecycle posts |

## Inventory reconciliation (2026-12-12)

Allen asked for the inventory to be reconciled against the supplied drawings before the drawings are updated or the article is published.

| Source | Blades | Memory |
|---|---|---|
| Allen, 2026-12-12 | One B200 M5, the rest B200 M4 | Use the lab inventory figures |
| Lab inventory record, 2026-08-27, checked against UCS Manager and vCenter when it was written | Slot 1 is a B200 M5. Slots 2 to 8 are B200 M4. | 512 GB in slots 1, 4, 5 and 6. 384 GB in slots 2, 3, 7 and 8. |
| Published FlexPod post (checked live, 2026-12-12) | "1x B200-M5 (slot 1/1), 7x B200-M4 (slots 1/2 to 1/8)" | Not stated |
| Published VKS post | A host summary screenshot shows a UCSB-B200-M5 | Not stated |
| The supplied drawings (handoff, 2026-12-12) | Eight B200 M4 | 384 GB each, 3,072 GB in total |

**Result.** Every record agrees with Allen's statement. The supplied drawings are the only source that says eight B200 M4 with 384 GB each, so the drawings are what gets corrected.

**Closed on 2026-12-12.** The comparison above was of records only, because the assistant has no access to UCS Manager. Allen then checked UCS Manager himself and confirmed it matches: slot 1 is the B200 M5, with 512 GB in slots 1, 4, 5 and 6. The inventory is validated, and the supplied drawings were the ones that were wrong.

## CPU support: what to say and what not to

Allen recently deployed VCF on these blades. The installer raises a CPU support warning, and he proceeds because this is his lab and it exists for learning.

In articles this is stated plainly, as his experience: the blades are older than what VCF 9 supports, the deployment warns about it, and that is acceptable in a learning lab. It is never presented as supported, and never as advice for production. Broadcom's own position is in [KB 318697](https://knowledge.broadcom.com/external/article/318697).

## Open items

1. **CPU models.** The exact processor models in the M4 blades and in the M5 blade are still not recorded. The published licensing post gives 264 cores across the eight hosts.
2. **Boot.** The FlexPod post describes local boot (SSD on the M5, FlexFlash SD on the M4 blades). The workload domain post calls the blades diskless and SAN booted. Which applies to the new build?
3. **Uplink speed.** The handoff says four 10 GbE links per FI. The published workload domain post calls them 40 Gb aggregates. Four 10 GbE links would add up to 40 Gb, so this may be the same thing said two ways. To confirm.
4. **The Meraki MX.** It routed every VLAN in the previous build and capped the MTU at 1500, which drove the TEP gateway move. Is it still the gateway, and should it be on the drawings?
5. **ASA A30 paths.** With both of Node 1's links on FI-A and both of Node 2's on FI-B, each fabric reaches only one controller. An earlier lab inventory lists each node with one port named for fabric A and one for fabric B. Allen has already flagged path availability and failover for verification.
6. Closed 2026-12-12: the live inventory check in UCS Manager matched the record.
