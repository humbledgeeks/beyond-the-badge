#!/usr/bin/env python3
"""
check_images.py: OCR safety scan before anything is uploaded.

Uploading an image to WordPress makes it publicly reachable immediately, even
while the post is still a draft, and this repository is public. Run this on a
post folder before pushing or committing its images/:

    python scripts/check_images.py posts/ch02-lab-foundation

It reads every file in images/ with tesseract and flags text that looks like a
credential, license or activation key, or an account identifier. Lab hostnames
and IP addresses are allowed by project policy and are not flagged.

A clean result is not proof. Password fields, QR codes and small text can get
past OCR, so a human look at each screenshot is still part of the workflow.

Needs: brew install tesseract, pip install pytesseract Pillow.
Scan approach ported from zero-to-vcap/vcf-vks/redact_images.py: one page
segmentation mode misses text that another finds, so modes 3, 6 and 11 are all
read and the results combined.
"""

import re
import sys
from pathlib import Path

import pytesseract
from PIL import Image

PATTERNS = {
    "password / secret wording": re.compile(r"(?i)\b(passw(or)?d|passphrase|secret|api[ _-]?key|token|private key)\b\s*[:=]\s*\S+"),
    "license or activation key": re.compile(r"\b[A-Z0-9]{5}(?:-[A-Z0-9]{5}){3,}\b"),
    "activation / entitlement wording": re.compile(r"(?i)\b(activation code|license key|site id|depot id|entitlement|tenant id|instance id)\b"),
    "bearer or session token": re.compile(r"\b(eyJ[A-Za-z0-9_-]{20,}|[A-Fa-f0-9]{40,})\b"),
}


def ocr_text(path):
    img = Image.open(path)
    return "\n".join(pytesseract.image_to_string(img, config=f"--psm {psm}") for psm in (3, 6, 11))


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python scripts/check_images.py posts/<post-folder>")
    images = sorted(p for p in (Path(sys.argv[1]) / "images").glob("*")
                    if p.suffix.lower() in (".png", ".jpg", ".jpeg"))
    if not images:
        print("No images to check.")
        return
    flagged = 0
    for p in images:
        text = ocr_text(p)
        hits = {}
        for label, rx in PATTERNS.items():
            found = sorted({m.group(0)[:60] for m in rx.finditer(text)})
            if found:
                hits[label] = found
        if hits:
            flagged += 1
            print(f"FLAG  {p.name}")
            for label, found in hits.items():
                print(f"        {label}: {found}")
        else:
            print(f"ok    {p.name}")
    print(f"\n{len(images)} checked, {flagged} flagged. Look at every flagged image before it goes anywhere.")
    sys.exit(1 if flagged else 0)


if __name__ == "__main__":
    main()
