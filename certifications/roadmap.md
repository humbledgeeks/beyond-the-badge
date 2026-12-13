# Certification roadmap

Goal: three additional VCAP certifications by **May 1, 2027**.

Everything in the "Verified" tables below was read on a Broadcom page or official exam guide on 2026-12-12. Recheck before booking, because Broadcom updates these pages.

## The three exams

| Order | Certification | Exam | Code | Status |
|---|---|---|---|---|
| 1 | VCAP-VCF Administrator | Advanced VMware Cloud Foundation 9 Administrator | 3V0-11.26 | Planned |
| 2 | VCAP-VCF Operations | Advanced VMware Cloud Foundation 9 Operations | 3V0-22.25 | Planned |
| 3 | VCAP-VCF VKS | Advanced VMware Cloud Foundation 9 vSphere Kubernetes Service | 3V0-24.25 | Planned |

Already held: VCAP-VCF Storage (3V0-23.25), passed June 2026.

Details for each exam: [vcap-vcf-administrator.md](vcap-vcf-administrator.md), [vcap-vcf-operations.md](vcap-vcf-operations.md), [vcap-vcf-vks.md](vcap-vcf-vks.md).

## Verified facts common to all three

| Item | Value | Source |
|---|---|---|
| Format | 60 items, 135 minutes, passing score 300 (scaled) | Each exam guide |
| Item types | Multiple choice, multiple selection, build list, matching, drag and drop, point and click, hot area | Each exam guide |
| Price | $250 USD | Each certification page |
| Delivery | Proctored, Pearson VUE | Each exam guide |
| Prerequisites | None required for VCAP exams | [Certification FAQ](https://docs.broadcom.com/doc/vmw-certification-faqs) |
| Validity | 3 years from issue | [Certification FAQ](https://docs.broadcom.com/doc/vmw-certification-faqs) |
| Retake after a fail | 7 calendar day wait after every failed attempt | [Retake policy](https://docs.broadcom.com/doc/vmw-certification-retake-policy) |
| Product version | "Based on VCF 9". The guides reference VMware Cloud Foundation 9.0. No 9.1 statement found. | Each exam guide |

Full certification list: [Broadcom VMware certification page](https://www.broadcom.com/support/education/vmware/certification).

## Proposed timeline (not approved, not booked)

Allen confirmed on 2026-12-12 that these windows are neither approved nor booked. They stay here as a proposal only.

| Exam | Proposed window | Why |
|---|---|---|
| VCAP-VCF Administrator | Week of March 1, 2027 | Its objectives span the whole platform, so it follows the full lab build |
| VCAP-VCF Operations | Week of March 29, 2027 | Four weeks of focused VCF Operations work after the Administrator exam |
| VCAP-VCF VKS | Week of April 19, 2027 | Three weeks of focused VKS work |
| Buffer | April 26 to 30, 2027 | Room for one retake, given the 7 day wait |

The buffer only covers one retake at the very end. A failed attempt earlier costs at least a week, so earlier windows are safer than later ones.

## Things worth knowing before planning the study

- **The Administrator exam is broad.** Only Section 4 (Deploy, Configure, and Operate) is tested, and it has 60 objectives covering storage, compute, VCF Automation, Supervisor and VKS, VCF Operations and NSX. Studying for it also builds the base for the other two exams.
- **The Operations exam is narrow and deep.** Only Section 4 is tested, with 16 objectives, all inside VCF Operations.
- **The VKS exam tests all five sections,** including architecture and design, and troubleshooting.
- **Version.** The exams are written against VCF 9.0. The lab will run VCF 9.1.2 (Allen, 2026-12-12), chosen for hands-on learning on the newer release. Differences between 9.0 and 9.1.2 are to be documented as they come up, so that study notes always say which version a behavior belongs to. The previous lab deployment was 9.1.1.

## Open questions

- Which credential "VCF Administrator Implementation" refers to officially. No Broadcom page uses that exact name. It may be a partner certification for the Implementation role. Allen's transcript settles it. His wording in Chapter 1 has not been changed.
- Exam dates: none booked, and the proposed windows are not approved.
- Exam codes: verified against Broadcom's pages on 2026-12-12. Allen asked for them to be verified again before anything is published, so recheck on the day.

## How the lab maps to the exams

The lab design is still a proposal. See [lab/design.md](../lab/design.md).

| Exam | What the proposed lab gives hands-on time with | Gap to cover another way |
|---|---|---|
| VCAP-VCF Administrator | Management and workload domains, VMFS over Fibre Channel, NFS, NSX, VCF Automation, Supervisor and VKS, VCF Operations | Possibly vSAN. The proposed design uses external storage only. To check against the storage objectives when the objective titles are copied in from the exam guide. |
| VCAP-VCF Operations | VCF Operations against a two domain environment | None identified yet |
| VCAP-VCF VKS | Supervisor and VKS in the workload domain, with NSX | None identified yet |

## Public wording

No Knight program requirements, rules or timelines appear in public content. Only Allen's own published wording about why he is pursuing these certifications is used.

## Study material rules

Only official exam guides, Broadcom training, product documentation and hands-on lab work. No exam dumps, no recalled questions.
