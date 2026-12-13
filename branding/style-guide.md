# Beyond the Badge visual style

The look of the series comes from the two hero images Allen created for the launch. This guide describes them so every weekly hero feels like part of the same set.

## The two master images

| Name | Scene | Best used for |
|---|---|---|
| The Path | A knight in a crimson cloak looks out over a mountain trail at sunrise. Three banners along the trail carry the three certifications. | Series launch, milestone posts, certification results |
| The Desk | A knight's helmet on a stack of three certification books, a notepad checklist, a laptop and a HumbleGeeks Solutions mug in a dark data center setting. | Study, planning and lab posts |

Master files live in this folder once Allen drops the original exports here:

- `branding/btb-hero-path.png`
- `branding/btb-hero-desk.png`

## Elements every hero shares

- Series title "Beyond the Badge" in large bold white type, with "A Knight's Journey" beneath it.
- The tagline "Three VCAPs. One Deadline. Challenge Accepted!!" with a red brush underline.
- The target date, May 1, 2027, with a calendar icon.
- An icon strip along the bottom (Learn, Build, Lab, Study Group).
- Knight imagery: armor, helmet, cloak, banners.

## Palette

| Role | Color |
|---|---|
| Background | Deep navy to near black |
| Accent | Crimson red |
| Metal | Brushed steel grey |
| Text | White |
| Warm highlight | Sunrise gold, used sparingly |

## Weekly heroes

Each chapter keeps the shared elements and changes one thing: the scene reflects that week's technical theme. Examples: a rack and cabling for a hardware chapter, a map table for a design chapter, a forge for a deployment chapter.

Each chapter's `hero/concept.md` records the concept and the prompt used, so the style can be reproduced.

Prompt skeleton:

```
Wide 16:9 blog hero image in the "Beyond the Badge: A Knight's Journey" series style.
Deep navy and crimson palette, cinematic lighting, a knight in steel armor with a crimson cloak.
Scene: <this week's technical theme>.
Leave clear space on the right for the series title and chapter title.
No vendor logos. No trademark symbols.
```

Title, tagline, chapter number and date are added as text afterwards so they are always spelled correctly.

## Rules

- This is a personal certification and learning journey. A hero must never look like an official Broadcom or VMware announcement.
- Never show a result that has not happened yet (for example, a certification ticked as complete).
- No customer names, no employer branding.
- Export at 1600 pixels wide or larger, PNG, without the mouse pointer in the frame.

## Open decisions for Allen

On 2026-12-12 Allen sent a recommendation for each of these and marked them as recommendations, not approved decisions. They are recorded here and nothing is treated as decided. The two launch images were supplied again as branding references and are kept in `branding/_inbox/`, which is not committed.

| Point | Recommendation on the table | Approved? |
|---|---|---|
| Broadcom logo and wording | A plain Knight crest, without the Broadcom logo | No |
| Checkmarks on The Desk | Remove the premature completion checkmarks | No |
| Which image where | The Path for milestone chapters, The Desk for lab and study chapters | No |

1. **Broadcom logo and "BROADCOM® KNIGHT" wording.** Both launch images include the Broadcom logo and registered mark. That may fall under Broadcom's brand rules, and it works against the "not an official announcement" goal. Options: keep as is, or regenerate with a plain "Knight" crest and no logo.
2. **Checkmarks on The Desk.** The laptop shows all three certifications ticked and the notepad shows "Redeploy VCF Lab" checked. Neither has happened yet.
3. **Which image leads Chapter 1.** Suggestion: The Path for the Chapter 1 blog and LinkedIn announcement, The Desk for study and lab chapters.
