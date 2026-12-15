#!/usr/bin/env python3
"""
publish.py: Beyond the Badge blog publisher.

Takes a post folder (posts/chNN-slug/) and turns its post.md into a WordPress
DRAFT on HumbledGeeks.com. It never publishes: Allen reviews the draft in the
editor, sets the featured image and clicks Publish himself.

    python scripts/publish.py --check                       auth check only
    python scripts/publish.py posts/ch01-challenge-accepted  dry run (default):
                                                             writes _preview.html,
                                                             no network writes
    python scripts/publish.py posts/ch01-challenge-accepted --push
                                                             upload images, then
                                                             create or update the
                                                             WordPress draft

Ported from zero-to-vcap/scripts/publish.py plus its build and post-process
scripts, with the known problems fixed:
  - title, slug, excerpt, tags and categories come from the post's front matter
    (no keyword-matched tags, no hardcoded series)
  - front matter and HTML comments never reach the post body
  - image and code blocks are emitted in the form the block editor expects
  - an update never sends status, slug or featured_media, so re-pushing a live
    post cannot un-publish it or clear its featured image
  - images upload under a content-hash filename, so a changed image gets a new
    URL instead of a stale Cloudflare copy
"""

import argparse
import base64
import hashlib
import html
import json
import os
import re
import sys
from pathlib import Path

import markdown
import requests
import yaml
from dotenv import load_dotenv

REPO = Path(__file__).resolve().parent.parent
USER_AGENT = "beyond-the-badge-publisher/1.0"
EXCERPT_MAX = 155
CTYPE = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".gif": "image/gif"}
# Matches ![alt](images/x.jpg), ![alt](images/x.jpg "Caption") and the link target in
# [![alt](images/x.jpg "Caption")](images/x-full.jpg): a web copy that opens the full-size file.
IMG_REF = re.compile(r"\]\((images/[A-Za-z0-9._/-]+\.(?:jpe?g|png|gif))(?:\s+\"[^\"]*\")?\)")


# ---------------------------------------------------------------------------
# Source parsing
# ---------------------------------------------------------------------------

def read_post(post_dir):
    """Return (front matter dict, markdown body) for posts/<dir>/post.md."""
    raw = (post_dir / "post.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", raw, flags=re.DOTALL)
    if not m:
        sys.exit("[error] post.md has no front matter block")
    meta = yaml.safe_load(m.group(1)) or {}
    body = raw[m.end():]
    body = re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL)        # notes never ship
    body = re.sub(r"^#\s+.+\n?", "", body, count=1, flags=re.MULTILINE)  # title lives in front matter
    for key in ("title", "slug", "description", "tags", "categories"):
        if not meta.get(key):
            sys.exit(f"[error] front matter is missing '{key}'")
    return meta, body.strip()


def wp_title(title):
    """Join "Chapter" to its number with a non-breaking space, so a long title
    never wraps as "... | Chapter" / "1: ..." in the editor or on the site."""
    return re.sub(r"\bChapter (\d+)", "Chapter \\1", title)


# ---------------------------------------------------------------------------
# Markdown -> Gutenberg blocks
# ---------------------------------------------------------------------------

BLOCK = re.compile(
    r"(<table>.*?</table>)"
    r"|(<blockquote>.*?</blockquote>)"
    r"|(<pre[^>]*>.*?</pre>)"
    r"|(<ul>.*?</ul>)"
    r"|(<ol>.*?</ol>)"
    r"|(<h[234][^>]*>.*?</h[234]>)"
    r"|(<hr\s*/?>)"
    r"|(<p>.*?</p>)",
    re.DOTALL,
)


def _list_items(list_html):
    items = re.findall(r"<li>(.*?)</li>", list_html, re.DOTALL)
    # Same spacing the block editor writes when it saves, so a later comparison is exact.
    return "\n\n".join(f"<!-- wp:list-item -->\n<li>{i.strip()}</li>\n<!-- /wp:list-item -->" for i in items)


def to_blocks(body_html, media_ids):
    """Convert python-markdown HTML to block markup. media_ids maps image URL -> media id."""
    blocks = []
    for m in BLOCK.finditer(body_html):
        el = m.group(0)
        if el.startswith("<table>"):
            blocks.append(f'<!-- wp:table -->\n<figure class="wp-block-table">{el}</figure>\n<!-- /wp:table -->')
        elif el.startswith("<blockquote>"):
            inner = el[len("<blockquote>"):-len("</blockquote>")].strip()
            blocks.append(f'<!-- wp:quote -->\n<blockquote class="wp-block-quote">{inner}</blockquote>\n<!-- /wp:quote -->')
        elif el.startswith("<pre"):
            # core/code has no language attribute; the theme's Prism script handles highlighting.
            code = re.search(r"<code[^>]*>(.*?)</code>", el, re.DOTALL)
            inner = code.group(1) if code else html.escape(el)
            blocks.append(f'<!-- wp:code -->\n<pre class="wp-block-code"><code>{inner}</code></pre>\n<!-- /wp:code -->')
        elif el.startswith("<ul>"):
            blocks.append(f'<!-- wp:list -->\n<ul class="wp-block-list">{_list_items(el)}</ul>\n<!-- /wp:list -->')
        elif el.startswith("<ol>"):
            blocks.append(f'<!-- wp:list {{"ordered":true}} -->\n<ol class="wp-block-list">{_list_items(el)}</ol>\n<!-- /wp:list -->')
        elif el.startswith("<hr"):
            blocks.append('<!-- wp:separator -->\n<hr class="wp-block-separator has-alpha-channel-opacity"/>\n<!-- /wp:separator -->')
        elif el.startswith("<h"):
            level = int(el[2])
            inner = re.search(r"<h\d[^>]*>(.*?)</h\d>", el, re.DOTALL).group(1)
            attrs = "" if level == 2 else f' {{"level":{level}}}'
            blocks.append(f'<!-- wp:heading{attrs} -->\n<h{level} class="wp-block-heading">{inner}</h{level}>\n<!-- /wp:heading -->')
        else:
            img = re.match(r'^<p>\s*(?:<a href="([^"]+)">)?\s*<img ([^>]+?)/?>\s*(?:</a>)?\s*</p>$', el, re.DOTALL)
            if img:
                link = img.group(1)                      # set when the image opens a full-size file
                src = re.search(r'src="([^"]+)"', img.group(2))
                alt = re.search(r'alt="([^"]*)"', img.group(2))
                cap = re.search(r'title="([^"]*)"', img.group(2))   # the Markdown image title is the caption
                src = src.group(1) if src else ""
                alt = alt.group(1) if alt else ""
                mid = media_ids.get(src)
                tag = f'<img src="{src}" alt="{alt}"' + (f' class="wp-image-{mid}"' if mid else "") + "/>"
                if link:
                    tag = f'<a href="{link}">{tag}</a>'
                if cap and cap.group(1):
                    tag += f'<figcaption class="wp-element-caption">{cap.group(1)}</figcaption>'
                attrs = (f'"id":{mid},' if mid else "") + f'"sizeSlug":"large","linkDestination":"{"custom" if link else "none"}"'
                blocks.append(
                    f'<!-- wp:image {{{attrs}}} -->\n'
                    f'<figure class="wp-block-image size-large">{tag}</figure>\n'
                    f'<!-- /wp:image -->'
                )
            else:
                blocks.append(f"<!-- wp:paragraph -->\n{el}\n<!-- /wp:paragraph -->")

    # Anything the pattern did not consume would be dropped silently. Say so instead.
    leftover = BLOCK.sub("", body_html).strip()
    if leftover:
        print(f"[warn] content not converted to a block and NOT included: {leftover[:200]!r}")
    return "\n\n".join(blocks)


def render(body_md, media_ids):
    md = markdown.Markdown(extensions=["tables", "fenced_code"])
    body_html = md.convert(body_md)
    return body_html, to_blocks(body_html, media_ids)


# ---------------------------------------------------------------------------
# WordPress
# ---------------------------------------------------------------------------

def wp_session():
    load_dotenv(REPO / ".env")
    url = os.getenv("WORDPRESS_URL", "").rstrip("/")
    user = os.getenv("WORDPRESS_USERNAME", "")
    app = os.getenv("WORDPRESS_APP_PASSWORD", "")
    if not (url and user and app):
        sys.exit("[error] WORDPRESS_URL / WORDPRESS_USERNAME / WORDPRESS_APP_PASSWORD missing. Copy .env.example to .env.")
    s = requests.Session()
    s.headers.update({
        "Authorization": "Basic " + base64.b64encode(f"{user}:{app}".encode()).decode(),
        "User-Agent": USER_AGENT,
    })
    return s, f"{url}/wp-json/wp/v2"


def check():
    s, api = wp_session()
    r = s.get(f"{api}/users/me", params={"context": "edit"}, timeout=30)
    print(f"GET users/me: {r.status_code}")
    if not r.ok:
        sys.exit(1)
    caps = r.json().get("capabilities", {})
    print(f"  edit_posts: {caps.get('edit_posts')} | upload_files: {caps.get('upload_files')}")


def resolve_terms(s, api, kind, names):
    """Names -> ids for 'tags' or 'categories', creating any that do not exist.
    Categories match top-level names only (the site has duplicate child names)."""
    ids = []
    for name in names:
        r = s.get(f"{api}/{kind}", params={"search": name, "per_page": 100}, timeout=30)
        r.raise_for_status()
        hits = [t for t in r.json() if html.unescape(t["name"]).lower() == name.lower()]
        if kind == "categories":
            hits = [t for t in hits if t.get("parent", 0) == 0]
        if hits:
            ids.append(hits[0]["id"])
            continue
        c = s.post(f"{api}/{kind}", json={"name": name}, timeout=30)
        c.raise_for_status()
        ids.append(c.json()["id"])
        print(f"  created {kind[:-1] if kind == 'tags' else 'category'}: {name}")
    return ids


def upload_images(s, api, post_dir, body_md):
    """Upload each referenced images/<file> once per content hash. Returns (body, {url: id})."""
    cache_path = post_dir / ".wp-media-map.json"
    cache = json.loads(cache_path.read_text()) if cache_path.exists() else {}
    media_ids = {}
    for rel in dict.fromkeys(IMG_REF.findall(body_md)):
        p = post_dir / rel
        if not p.exists():
            sys.exit(f"[error] image not found: {p}")
        data = p.read_bytes()
        digest = hashlib.sha256(data).hexdigest()[:8]
        key = f"{rel}@{digest}"
        if key not in cache:
            name = f"{p.stem}-{digest}{p.suffix.lower()}"
            r = s.post(
                f"{api}/media",
                headers={"Content-Disposition": f'attachment; filename="{name}"',
                         "Content-Type": CTYPE[p.suffix.lower()]},
                data=data, timeout=600,
            )
            r.raise_for_status()
            j = r.json()
            cache[key] = {"id": j["id"], "url": j["source_url"]}
            # WordPress scales anything wider than 2560 pixels and keeps the upload beside it.
            # Remember the untouched file, so a click-through opens the real full size.
            original = (j.get("media_details") or {}).get("original_image")
            if original:
                cache[key]["full"] = j["source_url"].rsplit("/", 1)[0] + "/" + original
            cache_path.write_text(json.dumps(cache, indent=2))
            print(f"  uploaded {name}")
        body_md = body_md.replace(f")]({rel})", f")]({cache[key].get('full', cache[key]['url'])})")   # click-through target
        body_md = re.sub(r"\]\(" + re.escape(rel) + r"(?=[\s)])", lambda m: "](" + cache[key]["url"], body_md)
        media_ids[cache[key]["url"]] = cache[key]["id"]
    return body_md, media_ids


def push(post_dir, meta, body_md):
    s, api = wp_session()
    body_md, media_ids = upload_images(s, api, post_dir, body_md)
    _, blocks = render(body_md, media_ids)
    payload = {
        "title": wp_title(meta["title"]),
        "content": blocks,
        "excerpt": meta["description"],
        "tags": resolve_terms(s, api, "tags", meta["tags"]),
        "categories": resolve_terms(s, api, "categories", meta["categories"]),
    }
    wp_id = meta.get("wp_id")
    if wp_id:
        # Update: status, slug and featured_media are deliberately left alone.
        r = s.post(f"{api}/posts/{wp_id}", json=payload, timeout=60)
    else:
        payload.update({"status": "draft", "slug": meta["slug"]})
        r = s.post(f"{api}/posts", json=payload, timeout=60)
    r.raise_for_status()
    j = r.json()
    if not wp_id:
        src = post_dir / "post.md"
        src.write_text(re.sub(r"^wp_id:.*$", f"wp_id: {j['id']}", src.read_text(encoding="utf-8"),
                              count=1, flags=re.MULTILINE), encoding="utf-8")
    print(f"\n{'Updated' if wp_id else 'Created'} post {j['id']} (status: {j['status']})")
    print(f"  {j['link']}")
    print("  Next: review in the WordPress editor, set the featured image, publish when ready.")


# ---------------------------------------------------------------------------
# Dry run
# ---------------------------------------------------------------------------

def dry_run(post_dir, meta, body_md):
    body_html, blocks = render(body_md, {})
    missing = [rel for rel in dict.fromkeys(IMG_REF.findall(body_md)) if not (post_dir / rel).exists()]
    preview = post_dir / "_preview.html"
    preview.write_text(
        "<!doctype html><meta charset='utf-8'>"
        f"<title>{html.escape(meta['title'])}</title>"
        "<body style='max-width:760px;margin:2rem auto;font:17px/1.6 Georgia,serif'>"
        f"<h1>{html.escape(meta['title'])}</h1>{body_html}</body>",
        encoding="utf-8",
    )
    print(f"Title      : {meta['title']}")
    print(f"Slug       : {meta['slug']}")
    print(f"Excerpt    : {len(meta['description'])} chars" + ("  [warn] over 155" if len(meta["description"]) > EXCERPT_MAX else ""))
    print(f"Categories : {', '.join(meta['categories'])}")
    print(f"Tags ({len(meta['tags'])})   : {', '.join(meta['tags'])}")
    print(f"Blocks     : {blocks.count('<!-- wp:') - blocks.count('<!-- wp:list-item')}")
    print(f"Images     : {len(IMG_REF.findall(body_md))} referenced" + (f"  [warn] missing: {missing}" if missing else ""))
    print(f"WP id      : {meta.get('wp_id') or 'none yet (a push would create a new draft)'}")
    print(f"Preview    : {preview}")
    print("Dry run only. Nothing was sent to WordPress.")


def main():
    ap = argparse.ArgumentParser(description="Beyond the Badge blog publisher (drafts only).")
    ap.add_argument("post_dir", nargs="?", help="post folder, e.g. posts/ch01-challenge-accepted")
    ap.add_argument("--check", action="store_true", help="verify WordPress credentials and exit")
    ap.add_argument("--push", action="store_true", help="upload images and create or update the WordPress draft")
    args = ap.parse_args()

    if args.check:
        return check()
    if not args.post_dir:
        ap.error("post_dir is required unless --check is used")
    post_dir = Path(args.post_dir).resolve()
    meta, body_md = read_post(post_dir)
    if args.push:
        push(post_dir, meta, body_md)
    else:
        dry_run(post_dir, meta, body_md)


if __name__ == "__main__":
    main()
