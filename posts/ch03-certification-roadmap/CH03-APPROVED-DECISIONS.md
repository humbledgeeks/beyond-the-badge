# Chapter 3: approved decisions

Allen's final direction for Chapter 3, The Roadmap to Three VCAPs, given on 2026-12-17. Keep this file for every later revision of the chapter, and reuse the methodology in later chapters. Where Allen supplied wording, the article uses it as he wrote it.

## 1. Why this order

Administrator first, then Operations, then VKS. His words, used in the article as written:

> Having already earned both my VCP VCF Administrator and VCP VCF Architect certifications, I have a solid understanding of the VMware Cloud Foundation platform. I've also had the opportunity to deploy both VMware vSphere Foundation and VMware Cloud Foundation several times, not only in my own lab but also in customer environments.
>
> I decided to start with the VCAP VCF Administrator certification because it covers a broad range of technologies across the entire VCF platform. This allows me to build upon my existing knowledge while developing a deeper understanding of each component.
>
> From there, I'll focus on VCF Operations and vSphere Kubernetes Service. With the overlap between the three exams, I can build upon what I've already learned rather than approaching each certification independently.
>
> For me, this journey is about expanding my existing knowledge, strengthening my technical expertise and becoming a more well-rounded VMware Cloud Foundation professional.

## 2. Exam-to-lab mapping

- Keep the existing preliminary mapping (46 of 60, 19 of 33, 9 of 16) with no further assessment.
- Label it as preliminary estimates, not official exam weighting or validated exam readiness.
- The mapping covers the dedicated VCF environment he is planning to deploy, not everything in his Solutions Lab.
- The dedicated VCF environment uses NetApp storage, Fibre Channel and NFS.
- His existing vSAN environment runs production workloads and is not torn down or redeployed for this journey.
- vSAN objectives that need hands-on practice are covered with nested vSAN labs in his Lab Builder environment.
- VCAP Storage (earned during Zero to VCAP) lets him spend more of the physical VCF lab on Operations, Automation, NSX and VKS.
- Do not reassess vSAN or change the lab architecture.

His sentences on these points are in the article as he wrote them. The sentence that labels the numbers as preliminary ("The numbers below are my preliminary estimates. They are not official exam weighting, and they don't mean I'm ready for the exam.") is the assistant's wording of his instruction.

## 3. The Six-Step Learning Cycle

The graphic is correct. This is the final methodology, to be reused in later chapters with this wording:

1. Review the official exam objectives.
2. Complete the recommended Broadcom training videos.
3. Reinforce the training through technical documentation.
4. Apply the knowledge through hands-on lab exercises.
5. Document and share experiences through the blog and Discord.
6. Assess knowledge, identify gaps and revisit weaker areas before taking the exam.

## Other approved content

- **Lessons From Zero to VCAP:** his three paragraphs, now a section of their own before "How I Plan to Study".
- **Official training and commitment:** access to the official Broadcom training videos and recommended learning paths through his Broadcom partner entitlement; more than 20 hours per week, workday professional development plus personal time after hours. His paragraphs are in the article as written. This replaces the earlier "instructor-led" wording.
- **Timeline, approved for public sharing:** January 15, 2027 VCAP VCF Administrator; February 15, 2027 VCAP VCF Operations; March 15, 2027 VCAP VKS; May 1, 2027 final deadline. Target dates, not scheduled exams.
- **Discord:** informal and open to everyone. No scheduled classes, formal training sessions or commitment to teaching participants; his priority is his own certification journey while encouraging community collaboration. The channel is the existing VCP-VCF-StudyGroup.
- **LinkedIn:** the website is written humbledgeeks.com.

## Images

All six Chapter 3 graphics and their placement are approved. Same standard as Chapter 2: the supplied 3840 x 2160 PNGs, uploaded to the WordPress Media Library, shown at full content width with the aspect ratio kept, clickable to the full-resolution file, with alt text and captions. The supplied files stay unchanged in `originals/`.

| Supplied file | Published copy | Change on the published copy |
|---|---|---|
| `01-hero-4k.png` | `hero/btb-ch03-hero.png` (featured image) | Four signpost ticks removed (approved handoff: no completion marks) |
| `02-three-certifications-4k.png` | `images/btb-ch03-01-three-certifications.png` | None |
| `03-study-desk-4k.png` | `images/btb-ch03-02-study-desk.png` | Two notepad ticks removed |
| `04-learning-cycle-4k.png` | `images/btb-ch03-03-learning-cycle.png` | None |
| `05-certification-roadmap-4k.png` | `images/btb-ch03-04-certification-roadmap.png` | None |
| `06-roundtable-4k.png` | `images/btb-ch03-05-roundtable.png` | Three laptop logos removed |

The 1600 pixel JPEG web copies used in the second draft were replaced by these PNGs on 2026-12-17. `hero/btb-ch03-hero.jpg` (1672 x 941) stays as the LinkedIn image.

**Broadcom screenshots (exam overview, Implement learning path, Administrator playlist): not included.** Allen asked for them provided they are suitable for public sharing. The learning path and the playlist are pages inside his Learning@Broadcom account, which this project treats as licensed course material (see `certifications/training.md`), so they are left out. The exam overview is a public page, but the screenshot of it is not in the repository; if Allen wants it, he supplies it and it goes in after a check. Waiting on Allen.

## Verified against official Broadcom sources (2026-12-17)

| Fact in the article | Result | Source |
|---|---|---|
| Exam names and codes 3V0-11.26, 3V0-22.25, 3V0-24.25 | Confirmed, as the exam guides name them | The three exam guides, dated November 2026, and the three certification pages |
| 60 items, 135 minutes, passing score 300 (scaled), Pearson VUE | Confirmed | Exam guides and certification pages |
| Content based on VCF 9 (9.0) | Confirmed | Exam guides ("based on VCF 9"); certification pages name 9.0 |
| Administrator: 60 objectives, all in Section 4 | Confirmed | Administrator exam guide |
| Operations: 16 objectives, all in Section 4 | Confirmed | Operations exam guide |
| VKS: 33 objectives across all five sections | Confirmed (3, 6, 5, 14, 5) | VKS exam guide |
| Recommended courses | Confirmed | Exam guides and certification pages |
| Seven calendar day wait after a failed proctored attempt | Confirmed | Exam Retake Policy, last updated April 2024 |

Small naming differences on Broadcom's own certification pages (for example "Administrator Operation 9.0" for 3V0-22.25) are Broadcom's; the article follows the exam guides.

## Publication

Target Tuesday, December 22, 2026; final review Monday, December 21. WordPress holds it as a draft. Not published or scheduled without Allen's final approval.
