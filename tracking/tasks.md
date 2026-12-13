# Outstanding tasks

Last updated: 2026-12-12

## Next two weeks (December 12 to 26, 2026)

Rhythm: publish on Tuesday, final review on Monday, stay one or two chapters ahead. In priority order.

| When | Who | What |
|---|---|---|
| Mon Dec 14 | Allen | Last look at the Chapter 2 draft in WordPress, set the featured image |
| Tue Dec 15 | Allen | Publish Chapter 2, post to LinkedIn |
| By Wed Dec 16 | Assistant | Pre-teardown capture list: what to document, export, back up and screenshot. Chapter 3 first draft with marked gaps, LinkedIn post, Discord announcement, study group topic |
| Dec 16 to 20 | Allen | Answer the Chapter 3 questions (`posts/ch03-certification-roadmap/notes.md`). Decide on vSAN. Capture and export from the existing environment. Chapter 3 hero |
| By Fri Dec 18 | Assistant | Chapter 3 second draft and preview. Teardown and redeployment plan in `lab/`. Chapter 4 outline and screenshot checklist. Operations exam mapped per objective |
| Mon Dec 21 | Allen | Final review and approval of Chapter 3. Assistant pushes the WordPress draft |
| Tue Dec 22 | Allen | Publish Chapter 3 |
| Dec 22 to 26 | Allen | Tear down the existing VCF environment, once everything on the capture list is done. Notes and screenshots as he goes |
| By Sat Dec 26 | Assistant | Chapter 4 draft from Allen's notes. Chapter 5 (management domain) screenshot checklist and prerequisite list, including VCF 9.1.2 requirements against the hardware |
| Mon Dec 28, Tue Dec 29 | Allen | Review, then publish Chapter 4 |

Needed from Allen before the management domain can be deployed (Chapter 5, January 5): which blades go to each domain, hostnames and the IP plan, the NTP source, the boot method, NSX and Edge sizing, and the BGP check against the Meraki infrastructure. These are listed under "Design and inventory" below.

## Waiting on Allen

A printable version of this list, with the answers already received, is in `tracking/what-i-need-from-allen.pdf` (as of 2026-12-12, third edition). That file is local only and is not in the repository.

### Chapter 2: Back to the Lab: Building the Foundation (Tuesday, December 15)

Second draft 2026-12-12 (`post.md`, `linkedin.txt`), with Allen's reasoning, lessons and two of his drawings. Blocking approval and the WordPress push:

- [x] Chapter 2 article and LinkedIn post approved by Allen, 2026-12-12. WordPress draft created (post 2747).
- [x] Link counts: Allen decided on 2026-12-12 to match the October 3 record. Article and topology drawing corrected (one 10 GbE link from each MS425-32 to each FI, 2 x 40 Gb stack between the switches).
- [x] Corrected article and drawing pushed to WordPress draft 2747, 2026-12-12, with Allen's OK.
- [ ] In WordPress: set the hero as the featured image, look the draft over in the editor, publish on Tuesday, December 15, 2026 (moved up from December 22 by Allen).
- [ ] After it is live: post `linkedin.txt` with the hero image, and confirm the link in it matches the live address.
- [x] UCS Manager check, 2026-12-12: it matches. Slot 1 is the B200 M5; 512 GB in slots 1, 4, 5 and 6; 384 GB in slots 2, 3, 7 and 8.
- [x] VLAN table (IDs and purposes): approved for publication, 2026-12-12. Subnets, hostnames and IP addresses stay out until you say.
- [x] VLAN 22, 2026-12-12: "LabBuilder is my lab automation VLAN." The article table says "LabBuilder (lab automation)".
- [x] Chapter 2 hero image approved by Allen as it is, 2026-12-12. The checkmarks stand for the planning and design checklist. The file in `hero/` is the pasted copy until his final export replaces it.

Design and inventory:

- [ ] ASA A30: the result of the path availability and failover check.
- [ ] FI uplinks: two 10 GbE per FI (October 3 record, now in the article and drawing) against "40 Gb aggregates" (published post). To look at in the Meraki dashboard during the teardown review, with the LACP configuration.
- [x] How the two MS425-32 switches are joined: two 40 Gb stack ports, per the October 3 record (Allen, 2026-12-12).
- [ ] The Meraki MX: still the gateway, and should it be on the drawings?
- [ ] MS350-48 switches: confirm both are still in the lab.
- [ ] VLANs 13, 14 and 32: purpose in the new build. 
- [ ] Exact CPU models in the blades.
- [ ] Boot method for the blades (local or SAN).
- [ ] Which four blades go to each domain.
- [ ] BGP validation against the Meraki infrastructure, and NSX and Edge sizing.
- [ ] NTP source.
- [ ] Hostnames and IP plan for the new domains.

Material (everything goes into `posts/ch02-lab-foundation/_inbox/`):

- [x] Rack photo: not wanted (Allen, 2026-12-12). Marker removed from the draft.
- [x] Chapter 2 imagery, 2026-12-12: hero, physical topology and logical architecture only. No configuration screenshots in this chapter.
- [x] Drawings, 2026-12-12: keep "DC3" and keep the illustrative port-channel IDs.
- [x] Logical drawing, 2026-12-12: internet provider's name removed from the publication copy.

### Chapter 3: the certification roadmap (Tuesday, December 22)

Outline, verified facts and the questions are in `posts/ch03-certification-roadmap/notes.md`.

- [ ] The published title.
- [ ] Why this order of exams, in your words.
- [ ] How you plan to study: courses you have access to, hours a week, what worked for VCAP Storage.
- [ ] vSAN: eight of the 60 Administrator objectives are vSAN and the proposed lab has none. Study only, a nested vSAN cluster, or something else? Options in `certifications/roadmap.md`.
- [ ] Exam windows: approve, change, or keep them out of the article.
- [ ] Chapter 3 hero. Concept: The Path.

### Teardown (Chapter 4, Tuesday, December 29)

- [ ] Read `lab/teardown-plan.md`: the capture list and the 28 screenshots.
- [ ] When you intend to start the teardown.
- [ ] What is running today: the records suggest the management domain was redeployed in October and the workload domain has been down since. Confirm.
- [ ] Anything running on the eight blades or the VCF datastores that has to survive. The records show two utility virtual machines placed on the workload domain in August. Confirm where they are, and that the domain controllers never moved.

### Chapter 1 follow ups (live since December 12)

All five are still pending Allen's confirmation. Nothing on the live post changes without it.

- [ ] Confirm the LinkedIn profile URL (https://www.linkedin.com/in/humbledgeeks/, from the Knights profile) and whether "reach out to me on LinkedIn" should link to it.
- [ ] Decide whether Chapter 1 is also filed under the "Zero to VCAP" category.
- [ ] Two empty blocks on the live page: delete them in the editor, or ask for them to be cleared.
- [ ] Original hero export into `posts/ch01-challenge-accepted/hero/` as `btb-ch01-hero.png`.
- [ ] README sign-off lines: keep or remove.

### Project

- [ ] Hero images: approve or change the three recommendations in `branding/style-guide.md`.
- [x] Publishing day, 2026-12-12: Tuesday, with Monday for final review and approval.
- [x] Calendar, 2026-12-12: Chapter 2 moved up to December 15, and Chapters 3 to 20 moved one week earlier (Chapter 3 on December 22, Chapter 20 on April 20).
- [ ] Calendar: the closing chapter (April 20) now comes before the proposed VKS exam window (week of April 19) and its retake buffer. Keep it there, or use the free April 27 week for it? The proposed exam windows were not moved.
- [ ] Study group: day, time and time zone, platform, whether sessions are recorded, date of the first session, sign-up workflow, and how people join the Discord channel.
- [ ] Tell me who comments or messages about the study group, so interest can be tracked (names stay in the private file).
- [ ] Approve or change the proposed exam windows in `certifications/roadmap.md`.
- [ ] Confirm which credential "VCF Administrator Implementation" is on your transcript.

## Assistant

- [x] Chapter 2: review applied, images placed, WordPress draft pushed 2026-12-12 (post 2747).
- [ ] Chapter 2: once Allen has published, record the live date and address in the calendar and tracker.
- [ ] Check VCF 9.1.2 deployment requirements against the lab hardware (memory and storage). CPU support is settled: the warning is accepted for a lab.
- [x] 2026-12-12: Administrator (60) and VKS (33) objective titles copied from the exam guides, each mapped to the proposed lab. Finding: eight Administrator objectives are vSAN.
- [ ] Map the Operations exam per objective, including the detailed tasks the guide lists under each one.
- [ ] Research recommended training and study resources beyond the course names in the exam guides (official documentation paths, Hands-on Labs).
- [x] 2026-12-12: Teardown and redeployment plan, capture list and screenshot list drafted in `lab/teardown-plan.md`, from a review of the Zero to VCAP documentation and the lab records. Not checked against the live systems.
- [ ] Write the teardown method itself from the official documentation, once Allen confirms what is running today.
- [ ] Verify and add the official VCF design and planning documentation links for the Chapter 2 study group topic.
- [ ] Recheck exam codes on Broadcom's pages on the day anything is published.
- [ ] Move subnets, addresses and hostnames from `lab/_private/` into the public lab documents once Allen approves them.
- [ ] Draft Chapter 3 (certification roadmap article). Folder, outline, facts and questions created 2026-12-12.
- [ ] Chapter 4 (teardown): give Allen the list of screenshots to capture before he starts tearing the environment down. Standing rule from 2026-12-12: a screenshot list before every technical chapter.

## Done

- [x] 2026-12-12: Workspace, publisher, templates, calendar, tracker and study group framework.
- [x] 2026-12-12: Chapter 1 and LinkedIn announcement formatted from Allen's drafts.
- [x] 2026-12-12: Chapter 1 pushed to WordPress as draft 2738 (new category "Beyond the Badge", three new tags).
- [x] 2026-12-12: Chapter 1 published by Allen (post 2738), featured image set.
- [x] 2026-12-12: Chapter 1 LinkedIn announcement posted by Allen.
- [x] 2026-12-12: Public GitHub repository created and first commit pushed.
- [x] 2026-12-12: Certification names, exam codes and retake policy verified against Broadcom.
- [x] 2026-12-12: Lab handoff received. Target VCF version (9.1.2), Chapter 2 title, hardware, physical connectivity, proposed design and supporting infrastructure recorded in `lab/`.
- [x] 2026-12-12: Allen answered the design reasons (two domains, NSX per domain, Edge nodes, BGP) and the lessons, chose his styled drawings, and confirmed Chapter 3 is the certification roadmap, followed by the teardown.
- [x] 2026-12-12: Inventory reconciled against the records: the supplied drawings were the outlier. Publication copies of two drawings corrected and placed in the Chapter 2 `images/` folder.
- [x] 2026-12-12: Chapter 2 first draft written (article and LinkedIn post), with marked gaps. In review with Allen.
- [x] 2026-12-12: Allen confirmed: seven B200 M4 and one B200 M5; four blades with 512 GB and four with 384 GB (3,584 GB); NFS on VLAN 15; VCF deploys with a CPU support warning, accepted for a learning lab.
- [x] 2026-12-12: zero-to-vcap repository reviewed for infrastructure facts. Editable Draw.io drawings created. Supplied topology drawing corrected (duplicate callout, Node 2 note).
