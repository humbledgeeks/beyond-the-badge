# Chapter 2 — Claude handoff

Allen approves the illustrated PDF as the visual direction. Update the existing WordPress draft, not a new post. Do not publish until Allen explicitly approves publication.

## Placement

| Section | Asset basename |
|---|---|
| Featured image / opening | `01-hero` |
| The HumbleGeeks Solutions Lab | `02-knights-forge` |
| Compute | `03-compute-foundation` |
| Networking | `04-connecting-the-kingdom` |
| Networking (existing technical diagram) | `05-physical-network-topology` |
| Storage | `06-storage-foundation` |
| What Stays Outside VCF | `07-protecting-the-foundation` |
| The Plan | `08-blueprint` |
| The Plan (existing proposed logical diagram) | `09-logical-architecture` |
| Lessons From the Previous Deployment | `10-lessons-from-the-journey` |
| What I Haven’t Decided Yet | `11-road-ahead` |
| Let’s Learn Together | `12-knights-roundtable` |

## Implementation

- Use preview/CH2_with_section_images.pdf as the layout reference. The original preview and Markdown are included for comparison. Preserve the current WordPress article text, links, VLAN table, publishing details and LinkedIn announcement. Do not replace the live draft with PDF-extracted text.
- Keep the existing featured hero and technical diagrams if the repository originals are available; the packaged copies are extracted from the approved visual preview. Retain clickable full-resolution technical diagrams and editable diagram sources.
- Place the eight decorative banners and Roundtable image at the corresponding sections, following the illustrated preview. Do not add the Chapter 3 Study Desk.
- Use images/web for inline decorative images, with responsive sizing and descriptive alt text. Preserve original aspect ratios and avoid cropping titles. For technical diagrams prefer existing full-resolution source PNGs and verify label readability.
- Store originals and high-resolution copies in the repository; use shared assets for the Roundtable in future chapters. High-resolution copies are Lanczos-resampled to 3840 pixels wide, not native 4K artwork. The eight banners originate from cropped composite artwork; do not represent them as native high-resolution renders.
- Artwork is conceptual, not equipment photography or authoritative network topology. Preserve HumbledGeeks spelling on artwork and existing site branding in article text.
- Verify image placement, mobile rendering, links, technical accuracy and exam-version statements. Flag discrepancies rather than silently changing approved specifications.
- Return a fresh preview PDF and WordPress draft preview link for Allen’s review. Keep the planned publication date in the existing workflow; do not publish or schedule without explicit approval.
