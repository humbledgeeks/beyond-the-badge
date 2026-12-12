# Chapter 1 working notes

Not published.

## Source

Allen wrote the article and the LinkedIn announcement himself (supplied 2026-12-12). Both were formatted, not rewritten.

## What was changed from Allen's draft

Formatting only:

- Section titles became H2 headings.
- Bullet characters became Markdown lists.
- The "Author" and "Series" lines moved into the front matter.
- Two links were added on words that were already there: "Zero to VCAP" (first mention) links to the series category, and "becoming a Broadcom Knight" links to the Knight post.
- The three sign-off lines were kept as one block. Allen removed the sign-off from the post in WordPress before publishing (2026-12-12), and `post.md` was updated to match.
- 2026-12-12, at Allen's request: "Broadcom Knight" in "Being awarded the Broadcom Knight..." links to his Broadcom Knights directory profile (https://expert.broadcom.com/knights/1055).

No wording of Allen's was changed in either file. One sentence was added to the article at his request (suggestion 2 below).

## Metadata chosen

- Slug: `beyond-the-badge-chapter-1-challenge-accepted`
- SEO description (125 characters, both sentences are Allen's): "Three VCAPs. One Deadline. Challenge Accepted!! My goal is to complete three additional VCAP certifications by May 1st, 2027."
- Categories: Beyond the Badge (new), Certifications (existing)
- Tags: Beyond the Badge, Broadcom Knight, VMware Cloud Foundation, VCF, VCAP, VKS, Certification, Study Group
- Hero: featured image only, not repeated in the body. Same as the Zero to VCAP posts.

## Suggestions for Allen (yes or no on each, nothing applied)

1. **Link "reach out to me on LinkedIn"** to your LinkedIn profile. Needs your profile URL.
2. **GitHub repository line.** APPLIED 2026-12-12 at Allen's request, as its own paragraph after "I'll be sharing actual configurations...". Original suggestion: Add one sentence near the end of "What Will This Series Cover?", for example: "I'll also be keeping my notes, the certification roadmap and the study group material in a public GitHub repository." with a link. Only once the repository exists.
3. **Blog link on the LinkedIn announcement.** Either a last line before the hashtags ("Read Chapter 1 on HumbledGeeks.com" plus the URL) or the URL as the first comment. Many people put the link in the first comment because they find posts without an outside link get more reach. Your call.
4. **Zero to VCAP category.** Chapter 1 is filed under "Beyond the Badge" and "Certifications" only. Say so if you also want it under "Zero to VCAP" so followers of the old series see it.

## Things checked

- No em or en dashes in either file.
- `linkedin.txt` is plain text with no Markdown.
- Official exam names for the three certifications are in `certifications/roadmap.md`. Allen's short names ("VCAP VCF Administrator", "VCAP VCF Operations", "VCAP VKS") match how Broadcom abbreviates them, apart from hyphens, and were left as written.
- "VCF Administrator Implementation credentials": no Broadcom page uses that exact name. Left as written. See the open question in the roadmap.

## Publishing checklist

- [ ] Allen approves the article and the LinkedIn text.
- [ ] Hero decisions made, original export in `hero/btb-ch01-hero.png`.
- [x] WordPress draft created 2026-12-12: post 2738. Re-running the push updates it in place.
- [ ] Allen reviews the draft in WordPress, sets the featured image, publishes.
- [x] Allen posted the LinkedIn announcement 2026-12-12: https://www.linkedin.com/feed/update/urn:li:activity:7537605228473327617/
- [ ] Calendar and tracker updated with the live URL and dates.
