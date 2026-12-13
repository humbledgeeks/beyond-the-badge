# VLAN and IP addressing inventory

Last updated: 2026-12-12

**What is in this file.** VLAN IDs and what each one is for.

**What is not.** Subnets, gateways, IP addresses and hostnames. Allen has not yet approved the actual values for publication, so they are kept in a local working file (`lab/_private/vlan-ip-inventory.md`) that is not committed to this public repository. The subnets printed on the supplied logical drawing are labelled as examples and are not used here.

Labels are explained in [README.md](README.md).

## VLANs confirmed for the lab

Source: Allen's handoff of 2026-12-12 and his follow-up answers the same day.

| VLAN | Purpose | Status |
|---|---|---|
| 12 | Out-of-band management | Confirmed |
| 15 | NFS | Confirmed, 2026-12-12 |
| 16 | ESXi and ONTAP management | Confirmed |
| 17 | vMotion | Confirmed |
| 18 | vApps (VM network) | Confirmed |
| 20 | Domain controllers | Confirmed |
| 22 | LabBuilder, the lab automation VLAN | Confirmed. Allen, 2026-12-12: "LabBuilder is my lab automation VLAN." An earlier lab inventory gives the VLAN a different name; his description stands. |

## VLANs named on the supplied drawing only

| VLAN | What the drawing says | Status |
|---|---|---|
| 13 | "Additional L2-only VLAN" | Open. Purpose not stated in the handoff. |
| 14 | "Additional L2-only VLAN" | Open. Purpose not stated in the handoff. |
| 32 | "Additional L2-only VLAN" | Open. In the previous build this was the host TEP network and it was routed on the switch stack, not layer 2 only. |

## VLANs from the previous build

Source: the published Zero to VCAP articles and the as-built notes in the zero-to-vcap repository. These describe the build being torn down. Whether each one is reused is open.

| VLAN | Role in the previous build | Reused in the redeploy? |
|---|---|---|
| 32 | Host TEP. The edge TEP ended up on it as well. | Open |
| 42 | Edge TEP. Built, then never used, because the deployment wizard put the edge TEP on the host TEP VLAN. | Open |
| 44 | Tier-0 uplink, north-south | Open |
| 99 | Transit between the switch stack and the Meraki MX | Open |
| 253 | Admin and jump hosts | Open |

## Gaps

1. **NSX overlay.** Host TEP and edge TEP networks for two separate NSX instances are not defined yet.
2. **Edge uplinks and BGP.** Uplink VLANs, peer addresses and AS numbers depend on the BGP validation.
3. **MTU per VLAN.** Not stated for the new build. See [low-level-design.md](low-level-design.md).
4. **Gateways.** In the previous build the Meraki MX was the gateway for most VLANs and the MS425-32 stack routed the TEP networks. Not confirmed for the new build.
5. **Hostnames and the IP plan** for the new management and workload domains.
6. **NTP source.**

## What may be published

| Item | Publish? | Decided |
|---|---|---|
| VLAN IDs and purposes (the VLAN table) | Yes | Allen, 2026-12-12 |
| Subnets and gateways | Not decided | |
| Hostnames | Not decided | |
| Individual IP addresses | Not decided | |

Until the rest is decided, drawings and documents here carry VLAN IDs and purposes only.
