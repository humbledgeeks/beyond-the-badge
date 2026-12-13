# Architecture drawings

Editable sources for the lab drawings. Open the `.drawio` files in [draw.io](https://www.drawio.com/) (desktop or web), edit, and export a PNG with the same name.

| Drawing | Editable source | Export | Used in |
|---|---|---|---|
| Logical architecture (VCF 9.1.2, proposed) | [logical-architecture.drawio](logical-architecture.drawio) | [PNG](logical-architecture.png) | [High-level design](../design.md) |
| Physical network topology | [physical-network-topology.drawio](physical-network-topology.drawio) | [PNG](physical-network-topology.png) | [Low-level design](../low-level-design.md) |
| Meraki to fabric interconnect detail | [meraki-fi-detail.drawio](meraki-fi-detail.drawio) | [PNG](meraki-fi-detail.png) | [Low-level design](../low-level-design.md). A reference, not a required blog figure. |

To export from the command line:

```
drawio -x -f png --scale 1.5 --border 10 -o physical-network-topology.png physical-network-topology.drawio
```

## Conventions

- **Solid border:** confirmed by Allen. **Dashed border:** proposed, not built.
- **No port-channel IDs.** The IDs on the supplied drawings are illustrative, not configuration.
- **No subnets, IP addresses or hostnames,** until Allen approves them for publication.
- **No port numbers** until the cabling has been verified.
- AFF A300 Node 2 mirrors Node 1. Its links are left off the topology drawing to keep it readable.

## Relationship to the supplied drawings

Allen supplied three styled drawings on 2026-12-12. They are kept as he sent them in `posts/ch02-lab-foundation/_inbox/`, which is not committed.

| Supplied file | Notes |
|---|---|
| `btb-ch02-logical-architecture.png` | Proposed design. Still lists an MS350-24X, which Allen asked to leave out, and prints example subnets. Shows eight B200 M4 with 384 GB each, which Allen corrected on 2026-12-12. |
| `btb-ch02-physical-network-topology.png` | Had a duplicate "Po 101" callout and an obsolete "Node 2: Not Connected" note. |
| `btb-ch02-physical-network-topology-corrected.png` | A copy of the above with both of those fixed. Everything else is unchanged, so it still shows eight B200 M4 with 384 GB each and 3,072 GB in total. |
| `btb-meraki-fi-detail.png` | Reference only. |

The Draw.io versions carry the corrected blade mix and memory (seven B200 M4 and one B200 M5; four blades with 512 GB and four with 384 GB; 3,584 GB in total). The supplied originals do not.

Allen chose his styled drawings for the Chapter 2 article (2026-12-12). Corrected publication copies of the topology and logical drawings are in `posts/ch02-lab-foundation/images/`. The originals stay untouched in `_inbox/`. The corrections are listed in the [low-level design](../low-level-design.md).

The Draw.io versions are plainer than the supplied drawings. They exist so the content can be corrected quickly as facts are confirmed. Which version goes into the Chapter 2 article is Allen's call.

## Before any drawing is published

Cable endpoints, link speeds, port-channel IDs and subnet labels all need to be verified. See the list at the end of the [low-level design](../low-level-design.md).
