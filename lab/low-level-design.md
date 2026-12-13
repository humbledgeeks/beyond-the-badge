# Low-level design

Last updated: 2026-12-12

This document covers the physical connectivity of the lab: Meraki switches, Cisco UCS fabric interconnects, the UCS 5108 chassis, the NetApp ASA A30 and the NetApp AFF A300.

Source for "Confirmed": Allen's handoff of 2026-12-12 and his physical network topology drawing. The physical infrastructure is unchanged from the previous build.

This is a dedicated learning and demonstration environment, not a supported production reference architecture.

Labels are explained in [README.md](README.md). The VCF design that sits on top is in [design.md](design.md).

![Physical network topology](diagrams/physical-network-topology.png)

Editable source: [diagrams/physical-network-topology.drawio](diagrams/physical-network-topology.drawio).

## Connectivity, link by link

| From | To | Links | Bundling | Status |
|---|---|---|---|---|
| Meraki MS425-32 (SW1) | Meraki MS425-32 (SW2) | 2 x 40 Gb | Stack ports | Per the 2026-10-03 record |
| SW1 | FI-A | 1 x 10 GbE | Part of the LACP group to FI-A | Per the 2026-10-03 record |
| SW2 | FI-A | 1 x 10 GbE | Part of the LACP group to FI-A | Per the 2026-10-03 record |
| SW1 | FI-B | 1 x 10 GbE | Part of the LACP group to FI-B | Per the 2026-10-03 record |
| SW2 | FI-B | 1 x 10 GbE | Part of the LACP group to FI-B | Per the 2026-10-03 record |
| FI-A | UCS 5108 chassis | 2 x 10 GbE | Fabric A | Confirmed |
| FI-B | UCS 5108 chassis | 2 x 10 GbE | Fabric B | Confirmed |
| ASA A30 Node 1 | FI-A | 2 x Fibre Channel | Direct attach, no FC switch | Confirmed, failover to verify |
| ASA A30 Node 2 | FI-B | 2 x Fibre Channel | Direct attach, no FC switch | Confirmed, failover to verify |
| AFF A300 Node 1 | SW1 | 1 x 10 GbE | Node 1 LACP interface group | Confirmed |
| AFF A300 Node 1 | SW2 | 1 x 10 GbE | Node 1 LACP interface group | Confirmed |
| AFF A300 Node 2 | SW1 | 1 x 10 GbE | Node 2 LACP interface group | Confirmed |
| AFF A300 Node 2 | SW2 | 1 x 10 GbE | Node 2 LACP interface group | Confirmed |

## Meraki to the fabric interconnects

![Meraki to fabric interconnect detail](diagrams/meraki-fi-detail.png)

Each MS425-32 contributes one 10 GbE link to each fabric interconnect. That gives two independent cross-stack LACP groups, one per FI, with two links in each. The two switches are joined by two 40 Gb stack ports.

**Source, 2026-12-12.** The link counts come from the lab network record of 2026-10-03 (neighbor discovery and port status on both switches). The handoff and the supplied drawing said two links from each switch to each FI and a four-link 10 GbE interconnect. Allen decided on 2026-12-12 that the article, the drawing and these documents match the record. The record is ten weeks old, was not re-checked on the live switches, and carries no aggregation data, so the LACP grouping rests on Allen's statement.

Because every group has links from both switches, either MS425-32 can be lost without taking a fabric interconnect off the network.

**Port-channel IDs.** The IDs on the supplied drawings (Po 100, Po 101, Po 10) are illustrative. They are not configuration values. Allen decided on 2026-12-12 to keep them on the published topology drawing, and the article says they are illustrative. They are not used in the Draw.io sources or anywhere else in this repository. The real IDs and the port numbers at both ends are open.

## Fibre Channel: ASA A30

- Node 1 has two FC links to FI-A.
- Node 2 has two FC links to FI-B.
- There is no external FC switch. The fabric interconnects carry the storage traffic directly.

Allen has flagged storage path availability and failover for verification before deployment. As drawn, each fabric reaches one controller only. See [hardware-inventory.md](hardware-inventory.md), open item 5.

From the published FlexPod post about the previous build: zoning was done in UCS Manager, with one VSAN per fabric and single initiator zones. Whether that carries over unchanged is open.

## NFS: AFF A300

- Each node has one 10 GbE link to each Meraki switch.
- Each node has its own LACP interface group. The two nodes do not share one.
- The supplied drawing shows only Node 1's links, to keep it readable. Node 2 mirrors Node 1. Its links are omitted from the drawing, not absent from the lab.

Role in the new deployment: NFS v3 supplemental storage (proposed). NFS is on VLAN 15 (confirmed by Allen, 2026-12-12).

## MTU

Not stated in the handoff. From the previous build, as published:

- The Meraki switches ran at an MTU of 9578.
- The Meraki MX routed every VLAN at 1500 and could not go higher.
- NSX overlay traffic needs at least 1600, so the gateways for the TEP network were moved from the MX to the MS425-32 stack.

Whether the same arrangement is kept for the redeploy is open. It is one of the more interesting "why" stories from the previous build and a natural fit for Chapter 2 or the NSX chapter.

## Corrections made to the supplied drawings

Allen's originals are kept untouched in `posts/ch02-lab-foundation/_inbox/`.

| Drawing | Correction | Where |
|---|---|---|
| Physical network topology | Duplicate "Po 101" callout removed | Corrected copy in `_inbox/`, and absent from the Draw.io source |
| Physical network topology | "Node 2: Not Connected (next step)" replaced with "Node 2 mirrors Node 1; links omitted for visual clarity" | Corrected copy in `_inbox/`, and the Draw.io source |
| Physical network topology, publication copy | Blade mix and memory corrected: header, chassis label, the slot 1 blade label and the key note | `posts/ch02-lab-foundation/images/btb-ch02-01-physical-network-topology.png` |
| Logical architecture, publication copy | Blade mix and memory corrected. Per-domain memory removed, because it depends on which blades are assigned. MS350-24X removed. Internet provider's name removed. VLAN 15 (NFS) added. Subnet column removed, pending publication approval. | `posts/ch02-lab-foundation/images/btb-ch02-02-logical-architecture.png` |
| All Draw.io sources | Port-channel IDs left out, because they are illustrative | `diagrams/` |
| All Draw.io sources | Subnets left out, pending publication approval | `diagrams/` |

## To verify before anything is published

1. Cable endpoints and port numbers at both ends of every link.
2. Link speeds. The published workload domain post calls the FI uplinks "40 Gb aggregates".
3. How the two MS425-32 switches are joined. Settled on 2026-12-12 from the 2026-10-03 record: two 40 Gb stack ports. Worth a look in the Meraki dashboard during the teardown review, with the LACP configuration.
4. Real port-channel IDs, if they are ever to replace the illustrative ones.
5. ASA A30 path availability and failover.
6. Where the Meraki MX sits, and whether it belongs on the drawing.
7. MTU end to end.
8. Blade model and memory per slot: done. Allen confirmed against UCS Manager on 2026-12-12.
