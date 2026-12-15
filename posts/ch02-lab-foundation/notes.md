# Chapter 2 working notes

Not published. Target date: Tuesday, December 15, 2026 (moved up from December 22 by Allen on 2026-12-12).

**Working title (Allen, 2026-12-12):** Beyond the Badge: A Knight's Journey | Chapter 2: Back to the Lab: Building the Foundation

Chapter 1 promised this: "I'll cover the underlying infrastructure, compute, networking, storage and my initial architecture and design decisions for the new VMware Cloud Foundation deployment."

**What Allen wants from this chapter:** not only what infrastructure he has, but why he is making these architectural decisions.

**Voice:** the natural, conversational style of the Zero to VCAP series. Nothing that sounds AI generated, no heavy formatting, no marketing language.

## Draft status (2026-12-12, approved and pushed as a WordPress draft)

**Approved by Allen on 2026-12-12.** Pushed the same day as WordPress draft 2747 (`https://humbledgeeks.com/?p=2747`), checked after the push: status draft, slug as planned, two categories, eight tags, two images loading, no featured image set (that is Allen's step). Publishing on Tuesday 2026-12-15 and the LinkedIn post are his.

**Raised after approval, 2026-12-12, before publication:** a lab network record of 2026-10-03 shows one 10 GbE link from each MS425-32 to each fabric interconnect (two per FI, not four), and the two switches joined by two 40 Gb stack ports (not a four-link 10 GbE interconnect). The approved article and topology drawing said two links per switch per FI.

**Decided by Allen, 2026-12-12: "match what the October 3rd says".** Changed the same day:

- Article, Networking section, one paragraph. Was: "Each switch has two 10 GbE connections to FI-A and two 10 GbE connections to FI-B. That gives each fabric interconnect its own four-link, cross-stack LACP port channel." Now: "Each switch has one 10 GbE connection to FI-A and one 10 GbE connection to FI-B. That gives each fabric interconnect its own two-link, cross-stack LACP port channel." Only the counts changed.
- Topology drawing, publication copy only (the originals in `_inbox/` are untouched): one cable removed from each of the four switch to FI pairs, the stack interconnect drawn as two lines, and nine labels changed (stack interconnect to 2 x 40 GbE; Po 100 and Po 101 to 2 x 10 GbE, 1 per switch, in the callouts, the summary table and the key notes; the legend).
- The LinkedIn post did not mention link counts and is unchanged.
- Not re-checked on the live switches. The record is ten weeks old and has no aggregation data, so "LACP" stays as Allen stated it.
- Pushed to WordPress draft 2747 on 2026-12-12 with Allen's OK ("Yes, push draft"). Checked after the push: status draft, slug, categories, tags and featured image unchanged, the new sentence in place, both images loading. The earlier topology upload, with the old link counts, is still in the WordPress media library; no post uses it, and removing it is Allen's call.
- 2026-12-14, at Allen's request ("Lets update Chapter 2 blog post with any images, I dont see the header"): the hero was uploaded to WordPress (media 2788, `btb-ch02-hero-8a0b4370.png`) and set as the featured image of draft 2747. Read back afterwards: status still draft, slug, title and content unchanged, hero and both body images load. This is the copy of the hero that is in `hero/`. If Allen places a final export there, the featured image should be replaced with it.
- 2026-12-14, section images. Allen approved an illustrated layout of this chapter and sent `CH2-complete-claude-handoff.zip` with the instruction to update draft 2747, upload the 3840 pixel PNGs and make every image open at full resolution. Done the same day:
  - Nine images uploaded as supplied, byte for byte: eight section banners and The Knights' Roundtable. Each sits directly under its section heading. Both technical drawings stay where they were and now open their full-size file on click. The hero is unchanged (media 2788).
  - Read back afterwards: status draft, no date set, slug, title, excerpt, categories, tags, featured image and every text block, link and the VLAN table unchanged. Eleven image blocks, all linked.
  - WordPress keeps the 3840 upload untouched and serves it on click. On the page it uses its own reduced copy, 2560 pixels wide at most, and offers the browser smaller sizes.

| Media id | File in `images/` | Opens on click | Largest size shown on the page | Other sizes WordPress offers |
|---|---|---|---|---|
| 2789 | `btb-ch02-art-02-knights-forge.png` | 3840 x 1070, 3.7 MB | 2560 x 713 | 768, 1024, 1536, 2048, 2560 |
| 2790 | `btb-ch02-art-03-compute-foundation.png` | 3840 x 1066, 3.3 MB | 2560 x 711 | 768, 1024, 1536, 2048, 2560 |
| 2791 | `btb-ch02-art-04-connecting-the-kingdom.png` | 3840 x 1034, 4.0 MB | 2560 x 689 | 768, 1024, 1536, 2048, 2560 |
| 2748 | `btb-ch02-01-physical-network-topology.png` | 1536 x 1024, 1.7 MB | 1536 x 1024 | 768, 1024, 1536 |
| 2792 | `btb-ch02-art-06-storage-foundation.png` | 3840 x 1022, 3.4 MB | 2560 x 681 | 768, 1024, 1536, 2048, 2560 |
| 2793 | `btb-ch02-art-07-protecting-the-foundation.png` | 3840 x 1016, 3.4 MB | 2560 x 677 | 768, 1024, 1536, 2048, 2560 |
| 2794 | `btb-ch02-art-08-blueprint.png` | 3840 x 1063, 3.6 MB | 2560 x 709 | 768, 1024, 1536, 2048, 2560 |
| 2746 | `btb-ch02-02-logical-architecture.png` | 1536 x 1024, 1.5 MB | 1536 x 1024 | 768, 1024, 1536 |
| 2795 | `btb-ch02-art-10-lessons-from-the-journey.png` | 3840 x 1066, 3.9 MB | 2560 x 711 | 768, 1024, 1536, 2048, 2560 |
| 2796 | `btb-ch02-art-11-road-ahead.png` | 3840 x 1072, 3.8 MB | 2560 x 715 | 768, 1024, 1536, 2048, 2560 |
| 2797 | `btb-ch02-art-12-knights-roundtable.png` | 3840 x 2161, 9.7 MB | 2560 x 1441 | 768, 1024, 1536, 2048, 2560 |

  - The zip arrived cut short. The handoff note and the twelve 3840 pixel PNGs were recovered whole and checked against their checksums. Missing: the `images/original/` folder, the web copies, the approved illustrated PDF and the Markdown. Because the PDF is missing, the exact position of each image inside its section could not be compared with it.
  - Kept in `originals/`: the handoff note and the three 3840 pixel copies of the hero and the two drawings. Those three are enlargements of the files already in this folder, so the repository files stay the ones in use, as Allen asked. The nine uploaded files are in `images/`.
  - The 3840 pixel files are enlargements, not native renders, and the banners were cut from a larger composite (handoff note). Several banners show a thin strip of the neighbouring picture along the top or left edge: Compute, Storage, Protecting the Foundation, The Blueprint, Lessons From the Journey, The Road Ahead, and a few pixels on Connecting the Kingdom. Uploaded as supplied. Offer to Allen: trim the strips.
  - Logos in the artwork: a Windows logo on the AD server in Protecting the Foundation, and an apple-shaped logo on three laptops in the Roundtable. Uploaded as supplied. Allen's call.
  - What the banners state was checked against the article: 8 blades, 7 x B200 M4, 1 x B200 M5, 3,584 GB; ASA A30 on Fibre Channel with VMFS; AFF A300 on NFS v3; VCF 9.1.2 with four hosts in each domain; static routing or BGP still open. All match.
  - Alt text for the nine images is the assistant's wording and is in `post.md`. No captions were added.
  - Not checked: the draft as it looks in the theme, because the preview needs Allen's WordPress login. On the published Chapter 1 page, an image block of this size fills the text column and keeps its proportions.
- 2026-12-14, artwork clean-up, at Allen's request ("Lets fix the Chapter 2 artwork clean-up"). Allen confirmed the draft looks good with the hero showing, then asked for the clean-up offered above. Eight images were corrected, uploaded again and swapped on draft 2747:
  - Edge strips trimmed on seven banners (Compute, Connecting the Kingdom, Storage, Protecting the Foundation, The Blueprint, Lessons From the Journey, The Road Ahead). Each strip was a sliver of the neighbouring picture and a white frame line, 23 to 74 pixels deep. After trimming, each banner was brought back to 3840 pixels wide, so heights changed by a few pixels.
  - Protecting the Foundation: the Windows logo on the AD server is replaced by a plain directory tree icon, drawn to match the DNS globe.
  - The Knights' Roundtable: the apple-shaped mark is removed from three laptop lids. The same correction is made on the shared master in `branding/series/` and on the Chapter 3 copies.
  - The Knight's Forge needed nothing and is unchanged (media 2789).
  - The eight files as Allen supplied them moved from `images/` to `originals/`, under their supplied names.
  - Read back afterwards: status draft, text blocks identical in every revision, title, excerpt, slug, categories, tags and featured image unchanged, eleven images, each click-through identical to the file in `images/`.

| Media id now | File in `images/` | Opens on click | Largest size shown on the page |
|---|---|---|---|
| 2789 | `btb-ch02-art-02-knights-forge.png` | 3840 x 1070, 3.7 MB | 2560 x 713 |
| 2799 | `btb-ch02-art-03-compute-foundation.png` | 3840 x 1085, 3.4 MB | 2560 x 723 |
| 2800 | `btb-ch02-art-04-connecting-the-kingdom.png` | 3840 x 1014, 4.2 MB | 2560 x 676 |
| 2748 | `btb-ch02-01-physical-network-topology.png` | 1536 x 1024, 1.7 MB | 1536 x 1024 |
| 2801 | `btb-ch02-art-06-storage-foundation.png` | 3840 x 1013, 3.5 MB | 2560 x 675 |
| 2802 | `btb-ch02-art-07-protecting-the-foundation.png` | 3840 x 977, 3.2 MB | 2560 x 651 |
| 2803 | `btb-ch02-art-08-blueprint.png` | 3840 x 1044, 3.7 MB | 2560 x 696 |
| 2746 | `btb-ch02-02-logical-architecture.png` | 1536 x 1024, 1.5 MB | 1536 x 1024 |
| 2804 | `btb-ch02-art-10-lessons-from-the-journey.png` | 3840 x 1018, 3.9 MB | 2560 x 679 |
| 2805 | `btb-ch02-art-11-road-ahead.png` | 3840 x 1037, 3.9 MB | 2560 x 691 |
| 2806 | `btb-ch02-art-12-knights-roundtable.png` | 3840 x 2161, 9.7 MB | 2560 x 1441 |

  - No longer used and still in the media library: 2790 to 2797 (the first upload of these eight) and 2745 (the first topology upload of 2026-12-12). Deleting them is permanent and waits for Allen's word.

**Image scope (Allen, 2026-12-12):** the hero image, the physical network topology and the logical architecture drawing. No configuration screenshots in this chapter; those start with the deployment chapters.

**Final pass changes:** one sentence removed ("But this is my lab, and I'm working with what I have."), because "But this is my lab, and it's for learning." follows a few paragraphs later and that one is Allen's. The LinkedIn post now names the design questions and carries the expected article URL, which is only right if the slug is not changed when publishing.

Allen reviewed the first preview, liked the direction and asked for the conversational style to be kept. He answered the open questions and the answers are now in `post.md`. Not approved, not pushed to WordPress. Nothing is published until he approves the updated draft.

**His words, used as written:** the reasons for two domains, dedicated NSX instances and two Edge nodes; the BGP paragraphs; the four general lessons paragraphs. Two small adaptations for the reader, for his yes or no:

1. He wrote "We can cover the detailed routing design in a future NSX chapter." The article says "I'll cover the detailed routing design in a future NSX chapter."
2. He wrote "This gives readers an understanding of what I am working toward before we start the technical deployment." The article says "That way, you'll have an understanding of what I'm working toward before we start the technical deployment."

**Specific lessons added from his published post.** He asked for specific lessons from the Zero to VCAP articles, with nothing invented. Three were added, all from [When vSphere Supervisor Hit a Wall](https://humbledgeeks.com/zero-to-vcap-when-vsphere-supervisor-hit-a-wall-building-an-nsx-edge-spine-in-vcf-91/), checked on the live site on 2026-12-12. The wording in the article is the assistant's summary of what that post says. His to approve or cut:

| In the article | What the published post says |
|---|---|
| Shared NSX to save resources, then Supervisor "hit a wall": no edge cluster and no Tier-0 behind the shared instance, a multi-day detour | "Resource saver in the lab"; an empty VPC Connectivity Profile dropdown; "a multi-day detour" |
| A separate VLAN for the edge TEPs that the wizard never used; "Part of that wall was self-inflicted." | "Part of this underlay wall was self-inflicted." |
| Static routing because the BGP support on the Meraki MX is limited | "Why static, not BGP? The MX's BGP support is limited" |

**Still marked in the draft** (`grep -n "\[IMAGE:\|\[BLOG LINK" post.md linkedin.txt`):

| Marker | Where | What is needed |
|---|---|---|
| none | | The article has no markers. `linkedin.txt` carries the expected URL: confirm it after publishing. |

**Sentences that are the assistant's wording.** They were in the first preview, which Allen reviewed without striking any. Still his to change:

1. "Some of this hardware is a few generations old. In a customer environment, every component would be validated against the compatibility guides before anything was racked."
2. (removed in the final pass)
3. "I'd rather tell you what I don't know yet than pretend the design is finished."
4. "Planning doesn't feel like exam preparation, but it is. You can't design a deployment without understanding what each component needs from the infrastructure underneath it."
5. "It also gives me block and file in the same environment, which means I get to work with both protocols instead of just one."
6. "I fully expect some of it to change once I start deploying."

**Before publishing:**

- Inventory: done. Allen checked UCS Manager on 2026-12-12 and it matches the article and both drawings (seven B200 M4, one B200 M5, 3,584 GB).
- VLAN table (IDs and purposes): approved for publication by Allen, 2026-12-12. VLAN 22 is described in the table as "LabBuilder (lab automation)", from Allen's "LabBuilder is my lab automation VLAN" (2026-12-12).
- On the drawings: cable endpoints and link speeds. The link counts and the stack interconnect now follow the 2026-10-03 record (see the draft status above). The port-channel IDs stay on the topology drawing (Allen, 2026-12-12), and the article says they are illustrative.
- "DC3" stays on the drawings (Allen, 2026-12-12). The internet provider's name was removed from the publication copy of the logical drawing (Allen, 2026-12-12).
- Links to check in a browser: Chapter 1, the FlexPod post, the Supervisor post, KB 318697, the VCF 9.1.2 announcement. The FlexPod and Supervisor posts were opened on 2026-12-12.

**Left out on purpose:** the Meraki MX and the MS350-48 switches in the prose (open questions), subnets, addresses, hostnames other than DC1 and DC2, CPU models, and the study group logistics.

## Where images go

Everything Allen supplies (photographs, screenshots, drawings) goes into `posts/ch02-lab-foundation/_inbox/`. That folder is never committed and the originals in it are never edited. Publication-ready copies go into `images/` under the naming convention, and only those are uploaded.

| Original in `_inbox/` | Publication copy in `images/` | Section | Alt text | Text under the image | State |
|---|---|---|---|---|---|
| `btb-ch02-physical-network-topology.png` (and `-corrected.png`, the first corrected copy) | `btb-ch02-01-physical-network-topology.png` | Networking | Physical network topology of the HumbleGeeks Solutions lab, showing two Cisco Meraki MS425-32 switches, two Cisco UCS 6332-16UP fabric interconnects, the UCS 5108 chassis, a NetApp ASA A30 and a NetApp AFF A300 | The port-channel IDs are illustrative. Only the Node 1 connections of the AFF A300 are drawn; Node 2 mirrors them with its own LACP interface group. | Corrected copy placed. Scan clean. Not verified against the live cabling. |
| `btb-ch02-logical-architecture.png` | `btb-ch02-02-logical-architecture.png` | The Plan | Proposed logical architecture for the VMware Cloud Foundation 9.1.2 redeployment, with a management domain and a VI workload domain on Cisco UCS and NetApp storage | This is the proposed architecture, not an as-built deployment. | Corrected copy placed. Scan clean. |
| `btb-meraki-fi-detail.png` | none | none | | | Reference only, as Allen described it in the handoff. Not placed. |
| (rack photo) | none | none | | | Not wanted. Allen, 2026-12-12. The marker was removed from the draft. |
| ("before" screenshots of the existing environment) | | Not for this chapter (Allen, 2026-12-12). They belong to Chapter 4, and the list of what to capture goes to him before the teardown starts. | | | Chapter 4 |

Corrections on the publication copies are listed in `lab/low-level-design.md`. The publisher writes alt text only, so the caption is the sentence that follows each image in the article.

Sources for everything below: Allen's handoff of 2026-12-12 (`_inbox/response-to-checklist.md` and three drawings), and the lab documents in [`lab/`](../../lab/). Nothing is written into the article as fact unless it is in the Confirmed list.

## Confirmed (can be stated in the article)

- Complete teardown and greenfield redeployment. Target: VCF 9.1.2. The previous deployment was 9.1.1.
- The reason for 9.1.2: use the newer release for hands-on learning, and document where it differs from the VCF 9.0 exam objectives.
- The physical hardware is unchanged. This is a lab, not a supported production reference architecture.
- FlexPod style: one Cisco UCS 5108 chassis with eight blades: seven B200 M4 and one B200 M5. Four blades have 512 GB and four have 384 GB, 3,584 GB in total. Two Cisco UCS 6332-16UP fabric interconnects. Two 10 GbE chassis links per fabric. (Allen corrected the blade mix and memory on 2026-12-12. The supplied drawings still show eight M4 with 384 GB each.)
- VCF deploys on these blades with a CPU support warning. Allen's position: yes, the warning is there, and this is his lab and it is for learning. Say it that plainly. Never present the hardware as supported.
- Meraki upstream. No Juniper. Two MS425-32. Each gives one 10 GbE link to each FI: two independent cross-stack LACP groups, two links per FI. The switches are joined by two 40 Gb stack ports. (The handoff said two links per switch per FI. Changed on 2026-12-12 to match the lab network record of 2026-10-03, at Allen's direction.)
- NetApp ASA A30: Node 1 with two FC links direct to FI-A, Node 2 with two direct to FI-B. No external FC switch.
- NetApp AFF A300: each node has one 10 GbE link to each Meraki switch, with its own LACP interface group.
- DC1 and DC2: Windows Server 2025, humbledgeeks.com, AD-integrated DNS, on independent ESXi hosts outside VCF. They stay up during the teardown.
- VLANs: 12 out-of-band management, 15 NFS, 16 ESXi and ONTAP management, 17 vMotion, 18 vApps, 20 domain controllers, 22 LabBuilder (the lab automation VLAN).

## Proposed (say "I'm planning", never "I have")

- Four hosts in the management domain, four in a VI workload domain.
- A dedicated vCenter and a dedicated NSX instance for each domain.
- VMFS over Fibre Channel as principal storage in both domains. NFS v3 as supplemental storage in both.
- Two NSX Edge nodes in the workload domain, with Tier-0 and Tier-1.
- Supervisor and VKS in the workload domain.
- VCF Operations and VCF Automation.
- Identity Broker integration with Active Directory.
- BGP and NSX sizing: pending validation. Do not describe either as decided.

## The "why" behind each decision

This is the heart of the chapter. Reasons Allen has given are filled in. The rest are his to supply. They are not to be guessed.

| Decision | Allen's reason | Have it? |
|---|---|---|
| Tear down and redeploy from scratch | To go through the whole process again, starting with the underlying infrastructure (Chapter 1) | Yes |
| VCF 9.1.2 when the exams are on 9.0 | Newer release for hands-on learning, and to document the differences from the 9.0 objectives | Yes |
| Keep the existing hardware, CPU warning and all | It is a lab, and it is for learning. The chapter should say plainly that VCF warns about the CPUs and that this is not a reference architecture. | Yes |
| VMFS over FC as principal storage | Reuse the existing storage | Yes |
| NFS v3 as supplemental storage | Reuse the existing storage and demonstrate both block and file protocols | Yes |
| AD and DNS outside VCF | They have to survive the teardown | Yes |
| Two domains with four hosts each | To resemble an enterprise VCF deployment within the limits of the hardware: independent lifecycle, resource isolation, the responsibilities of each domain; four hosts for maintenance operations, HA, DRS and host failures | Yes (2026-12-12) |
| A separate NSX instance per domain (the previous build shared one) | More hands-on NSX than the minimum: independent configuration, lifecycle, troubleshooting, isolation, and more to demonstrate | Yes (2026-12-12) |
| Two Edge nodes, in the workload domain | A redundant Edge architecture; the workload domain is where workloads, Supervisor and VKS go. Final placement and sizing validated in the design phase. | Yes (2026-12-12) |
| BGP this time (the previous build used static routes) | To explore dynamic routing and how NSX integrates with the upstream network. Not committed until the Meraki infrastructure is validated. Detail in a future NSX chapter. | Yes (2026-12-12) |

## Proposed outline

1. Where we left off. One short recap of Chapter 1, and why the lab comes first.
2. Back to the lab. What the HumbleGeeks Solutions lab is, and a plain statement that it is a learning environment and not a reference design. A photo if there is one.
3. Compute. The UCS chassis, the blades, the fabric interconnects.
4. The network. Meraki, how it connects to the fabric interconnects and why the links are spread across both switches. The topology drawing goes here.
5. Storage. Two arrays, two protocols, and why both are staying.
6. What stays outside VCF. The domain controllers and DNS, and why they are kept separate.
7. Why tear it all down. What the previous build looked like and why it is not being reused.
8. The plan. VCF 9.1.2, two domains, and the main decisions with the reasoning behind each. The logical drawing goes here.
9. What I still have to work out. BGP, NSX sizing, the things that are honestly not decided yet.
10. Certification corner. Which exam guide areas this planning work touches, and the 9.0 versus 9.1.2 point.
11. Study group topic and what's next.

## Lessons from the previous build (candidates)

Allen gave his general lessons on 2026-12-12 and asked for specific ones to come from his Zero to VCAP articles, with nothing invented. The first two rows and the static routing point are in the draft. The rest are available if he wants them.

| What happened last time | Published in |
|---|---|
| The upstream gateway could not route above an MTU of 1500, so the NSX TEP gateways had to move to the switch stack | Workload domain post |
| A second TEP VLAN was built for the edges and never used, because the deployment wizard put the edge TEP on the host TEP VLAN | Workload domain post |
| The highly available deployment option was too large for the lab, so the deployment dropped to the simple model | Deployment post |
| 264 physical cores against a 256 core subscription, fixed by trimming cores in the UCS BIOS | Licensing post |
| Hosts needed their certificates regenerated after being renamed | Deployment post |
| The NSX host switch had to stay in Standard mode because of an ENS realization error | VLAN 18 post |
| A stray VM and duplicate DHCP addresses on the TEP network broke north-south traffic | Working notes in the old repository. Not confirmed as published. |
| The 9.1 lifecycle upgrade needed additional management IP addresses | Lifecycle upgrade draft |

## Drawings

| File | State |
|---|---|
| `_inbox/btb-ch02-logical-architecture.png` | Allen's original. Proposed design. Still lists the MS350-24X and prints example subnets. |
| `_inbox/btb-ch02-physical-network-topology.png` | Allen's original. Untouched. |
| `_inbox/btb-ch02-physical-network-topology-corrected.png` | Copy with the duplicate Po 101 callout removed and the Node 2 note replaced. |
| `_inbox/btb-meraki-fi-detail.png` | Reference only, not a required blog figure. |
| [`lab/diagrams/`](../../lab/diagrams/) | Editable Draw.io versions, with exports. No IDs, subnets or port numbers. |

Nothing has been moved into `images/`. Before any drawing ships: verify cable endpoints, speeds, IDs and subnet labels, and decide which version to use.

## Still needed from Allen for this chapter

Blocking approval (all closed, approved 2026-12-12):

1. Final approval of the article and the LinkedIn post (preview of 2026-12-12). No Discord post (Allen, 2026-12-12). Target at the time: Tuesday, 2026-12-22. Allen then moved it to Tuesday, 2026-12-15.
2. Done 2026-12-12: UCS Manager matches the inventory.
3. Done 2026-12-12: the VLAN table is approved and VLAN 22 is described as lab automation.
4. Done 2026-12-12: the hero image is in `hero/btb-ch02-hero.png` and Allen approved it as it is. The checkmarks on it stand for the planning and design checklist. He sets it as the featured image in WordPress himself.

Would make the chapter better:

5. No rack photo. Allen decided against one on 2026-12-12.
6. No further images or screenshots for this chapter (Allen, 2026-12-12).
7. Whether the Meraki MX belongs in the network section. It is not on the drawings.

## Sources checked

| Claim in the article | Source |
|---|---|
| VCF 9.1.2 is generally available (November 24, 2026) | [Broadcom announcement](https://blogs.vmware.com/cloud-foundation/2026/11/24/announcing-general-availability-of-vmware-cloud-foundation-9-1-2/) |
| The three exams are written against VCF 9.0 | Exam guides, see `certifications/roadmap.md` |
| Shared NSX, the Supervisor wall, the unused edge TEP VLAN, static routing because of the MX | [When vSphere Supervisor Hit a Wall](https://humbledgeeks.com/zero-to-vcap-when-vsphere-supervisor-hit-a-wall-building-an-nsx-edge-spine-in-vcf-91/), opened 2026-12-12 |
| One B200 M5 in slot 1 and seven B200 M4 | [FlexPod post](https://humbledgeeks.com/automating-a-cisco-ucs-flexpod-with-netapp-asa-a30-on-broadcom-vcf/), opened 2026-12-12 |
