# High-level design

Last updated: 2026-12-12

Status: **proposed.** Nothing in this document is built yet. The physical lab is confirmed (see [hardware-inventory.md](hardware-inventory.md)). The VCF design on top of it is Allen's proposal from the handoff of 2026-12-12 and is still to be validated.

This is a dedicated learning and demonstration environment, not a supported production reference architecture.

Labels are explained in [README.md](README.md). Physical connectivity is in [low-level-design.md](low-level-design.md).

![Logical architecture](diagrams/logical-architecture.png)

Editable source: [diagrams/logical-architecture.drawio](diagrams/logical-architecture.drawio). Solid borders are confirmed. Dashed borders are proposed.

## Scope

| Item | Detail | Status |
|---|---|---|
| Approach | Complete teardown, then a greenfield redeployment | Confirmed |
| Target version | VMware Cloud Foundation 9.1.2 | Confirmed as the target |
| Previous deployment | VCF 9.1.1 | Confirmed by Allen |
| Physical hardware | Retained as is | Confirmed |
| Purpose | Hands-on learning for three VCAP exams, and the material for the series | Confirmed |

VCF 9.1.2 became generally available on November 24, 2026 ([announcement](https://blogs.vmware.com/cloud-foundation/2026/11/24/announcing-general-availability-of-vmware-cloud-foundation-9-1-2/)). Its deployment requirements have not yet been checked against this hardware.

## The layout

| Layer | Design | Status |
|---|---|---|
| Management domain | Four hosts. Its own vCenter and NSX. VCF Operations and VCF Automation. Memory depends on which blades are assigned. | Proposed |
| VI workload domain | Four hosts. Its own vCenter and NSX. | Proposed |
| NSX Edge | Two Edge nodes in the workload domain, with Tier-0 and Tier-1 gateways | Proposed |
| Kubernetes | Supervisor and VKS in the workload domain | Proposed |
| Principal storage | VMFS over Fibre Channel on the NetApp ASA A30, in both domains | Proposed |
| Supplemental storage | NFS v3 on the NetApp AFF A300, in both domains. NFS is on VLAN 15. | Proposed |
| Identity | Active Directory on DC1 and DC2, outside VCF, with Identity Broker integration planned | DCs confirmed, integration proposed |
| DNS | AD-integrated DNS for humbledgeeks.com | Confirmed |
| Routing | BGP is what Allen wants to explore: dynamic routing, and how NSX integrates with the upstream physical network. Not committed. The Meraki infrastructure has to be validated first. Detailed design belongs to a future NSX chapter. | Open. Pending validation. |
| NSX sizing | | Open. Pending validation. |

## Design decisions

Each decision carries Allen's reasoning where he has given it. Where he has not, the reason is left open on purpose. Chapter 2 is meant to explain why, so the gaps here are questions for him, not blanks to fill in.

| # | Decision | Why | Status | Date |
|---|---|---|---|---|
| 1 | Tear down completely and redeploy greenfield | To go through the whole process again from the infrastructure up, not just study on the existing environment (Chapter 1) | Confirmed | 2026-12-12 |
| 2 | Target VCF 9.1.2 instead of 9.0 | To use the newer release for hands-on learning, and to document where it differs from the VCF 9.0 exam objectives | Confirmed | 2026-12-12 |
| 3 | Keep the existing physical hardware, including blades that VCF 9 warns about | It is the lab that exists. VCF deploys on the blades with a CPU support warning, and that is acceptable because this is a lab for learning, not a reference design. | Confirmed | 2026-12-12 |
| 4 | Separate management and VI workload domains, four hosts each | To resemble an enterprise VCF deployment as far as the existing hardware allows. Separate domains demonstrate independent lifecycle management, resource isolation and the different responsibilities of each domain. Four hosts in each allow maintenance operations, HA, DRS and host failure scenarios. | Proposed | 2026-12-12 |
| 5 | A dedicated NSX instance for each domain | To get more hands-on experience with NSX than the minimum needed to make VCF work: independent configuration, lifecycle management, troubleshooting and network isolation, and more to demonstrate in the series and the study group. The previous build shared one instance. | Proposed | 2026-12-12 |
| 6 | VMFS over Fibre Channel as principal storage in both domains | To reuse the existing storage | Proposed | 2026-12-12 |
| 7 | NFS v3 as supplemental storage in both domains | To reuse the existing storage and show both block and file protocols | Proposed | 2026-12-12 |
| 8 | Two NSX Edge nodes, Tier-0 and Tier-1, in the workload domain | To demonstrate a redundant Edge architecture, not a single node that only gets things working. The workload domain is where the workloads, Supervisor and VKS go, which gives Tier-0 and Tier-1 gateways, north-south connectivity, overlay networking, high availability and Kubernetes networking to demonstrate. Final placement and sizing are validated in the design phase. | Proposed | 2026-12-12 |
| 9 | Supervisor and VKS in the workload domain | Open. Allen to give the reasoning. | Proposed | 2026-12-12 |
| 10 | Deploy VCF Operations and VCF Automation | Open. Allen to give the reasoning. | Proposed | 2026-12-12 |
| 11 | Keep Active Directory and DNS outside VCF, on independent ESXi hosts | So they stay up through the teardown and redeploy | Confirmed | 2026-12-12 |

## What changes from the previous build

Stated by Allen:

- The VCF version: 9.1.2.
- NFS added as supplemental storage.
- Separate NSX instances, proposed.

Recorded in the published Zero to VCAP posts about the previous build, for comparison:

| Area | Previous build | New proposal |
|---|---|---|
| NSX | One instance shared by both domains | One instance per domain |
| Edge cluster | One edge cluster with an active and standby Tier-0 | Two nodes in the workload domain, Tier-0 and Tier-1 |
| Routing | Static, with BGP switched off | BGP, pending validation |
| Deployment model | Simple and small, because the highly available option was too large for the lab | Open |
| Workload domain storage | VMFS on Fibre Channel | VMFS on Fibre Channel, plus NFS v3 |
| AFF A300 | Served the older environment over NFS | Supplemental storage for both domains |

## What the previous deployment taught

Allen, 2026-12-12: in the Zero to VCAP series the focus was learning the platform, getting VCF deployed and preparing for the certifications. This time he wants to spend more time on the architectural decisions behind the deployment: exploring different configurations, testing failure scenarios, understanding dependencies and documenting the reasoning. He also wants the lab to be a resource for demonstrations and for the study group.

Specific lessons, taken from his published post [When vSphere Supervisor Hit a Wall](https://humbledgeeks.com/zero-to-vcap-when-vsphere-supervisor-hit-a-wall-building-an-nsx-edge-spine-in-vcf-91/) (checked live, 2026-12-12). Nothing here is inferred.

| Last time | Bearing on this design |
|---|---|
| The workload domain shared the management domain's NSX instance to save resources. Enabling vSphere Supervisor then stopped at an empty VPC connectivity profile, because the shared instance had no edge cluster and no Tier-0. Building them was a multi-day detour. | Decisions 5 and 8 |
| A separate edge TEP VLAN was built and never used, because the deployment wizard put the edge TEP on the host TEP VLAN. | NSX overlay networks, still to be designed |
| Static routing was chosen because the Meraki MX has limited BGP support. | Routing: BGP needs validating before it is a decision |
| The Meraki MX routed every VLAN at an MTU of 1500, so the TEP gateways were moved to the MS425-32 stack. | MTU and gateway design, still open |

## Version note for the exams

The three exams are written against VCF 9.0. The lab will run 9.1.2. Every chapter that touches an exam objective should call out where the two differ, so nobody studies a 9.1.2 behavior for a 9.0 question.

## Open items

1. Reasons for decisions 9 and 10. Decisions 4, 5 and 8 were answered on 2026-12-12.
2. BGP design. The previous build used static routing because the Meraki MX has limited BGP support (published). Allen wants to explore BGP and will validate what the Meraki infrastructure can do before committing.
3. NSX sizing.
4. Which four blades go to each domain. The blades are not identical: one is a B200 M5, and four have 512 GB while four have 384 GB, so the split decides how much memory each domain gets.
5. VCF 9.1.2 deployment requirements against this hardware. CPU support is settled as far as the lab goes: VCF deploys with a CPU support warning, which Allen accepts for a learning environment (see [hardware-inventory.md](hardware-inventory.md)).
6. Deployment model for the management domain.
7. Lessons from the previous build: answered on 2026-12-12, see below.
