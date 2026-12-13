# Chapter 3 working notes

Not published. This file is in a public repository, so no passwords, keys or customer details here either.

Target date: Tuesday, December 22, 2026. Final review: Monday, December 21.
Working title: the certification roadmap, three exams and how I plan to study for them. The published title is Allen's to pick.
Status: outline and verified facts only. No article prose yet.

## What this chapter is for

Allen, 2026-12-12: the roadmap comes before the teardown, so that readers understand what he is working toward before the technical deployment starts.

It is not a hands-on chapter, so there is no screenshot list.

## Proposed outline

1. Where we left off: the lab and the plan from Chapter 2.
2. The three exams, side by side: name, code, format, what each one tests.
3. Why this order: Administrator, then Operations, then VKS.
4. What I already hold and how it helps (VCAP-VCF Storage).
5. How the lab maps to the objectives: what the build covers hands-on and what it does not.
6. The gap: vSAN in the Administrator exam, and what I am doing about it.
7. The version question: exams on VCF 9.0, lab on VCF 9.1.2.
8. How I plan to study: training, documentation, the lab, the study group.
9. The timeline to May 1, 2027.
10. Certification Corner, Let's Learn Together, What's Next (the teardown).

## Verified facts the article can use

All read from Broadcom's own pages and the three exam guides (each dated November 2026) on 2026-12-12. Recheck on the day before the push.

| Fact | Source |
|---|---|
| Exam names and codes: 3V0-11.26, 3V0-22.25, 3V0-24.25 | `certifications/roadmap.md` |
| 60 items, 135 minutes, passing score 300, proctored through Pearson VUE | Each exam guide |
| Administrator: only Section 4 is tested, 60 objectives | Exam guide, list in `certifications/vcap-vcf-administrator.md` |
| Operations: only Section 4 is tested, 16 objectives | Exam guide, list in `certifications/vcap-vcf-operations.md` |
| VKS: all five sections are tested, 33 objectives | Exam guide, list in `certifications/vcap-vcf-vks.md` |
| Recommended courses for each exam | Each exam guide |
| Content is "based on VCF 9" | Each exam guide |
| 7 day wait after a failed attempt | Retake policy, linked in the roadmap |

## Certification objectives this chapter covers

The chapter is about all three exam guides as a whole. It does not teach an objective.

What the mapping found (the assistant's assessment against the proposed design, not reviewed by Allen yet):

| Exam | Hands-on in the proposed lab | Partly | Not, or study only |
|---|---|---|---|
| VCAP-VCF Administrator (60) | 46 | 5 | 9: eight vSAN objectives and NSX Federation |
| VCAP-VCF VKS (33) | 19 | 9 | 5 concept and design objectives |
| VCAP-VCF Operations (16) | Not mapped per objective yet | | |

## Questions for Allen

1. The published title for Chapter 3.
2. Why this order of exams, in your words.
3. How you plan to study: which courses you have access to, how many hours a week, anything that worked for VCAP Storage that you will repeat.
4. vSAN: eight Administrator objectives are vSAN and the proposed lab has none. Study only, a nested vSAN cluster, or something else?
5. The exam windows in `certifications/roadmap.md`: approve, change, or keep them out of the article.
6. Whether the article says anything about VCAP-VCF Storage and the credential you call "VCF Administrator Implementation" (its official name is still unconfirmed).
7. Whether a table of all 60 Administrator objectives belongs in the article, or a link to the exam guide and to the repository is enough. Suggestion: link, not table.

## Sources checked

| Claim in the article | Source |
|---|---|

## Suggestions for Allen (yes or no on each)

## Open questions

- Per-objective mapping for the Operations exam is still to do. The guide lists detailed tasks under each objective.
- No difference between VCF 9.0 and 9.1.2 has been recorded with a source yet.
