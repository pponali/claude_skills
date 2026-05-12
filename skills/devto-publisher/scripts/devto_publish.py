#!/usr/bin/env python3
"""
dev.to draft publisher — uploads a markdown body as a draft article via the Forem v1 API.
Usage:
    python devto_publish.py \
        --title "Your Post Title" \
        --tags "git,devops,productivity,tutorial" \
        --description "Short meta description" \
        --body-file path/to/body.md

    # To publish an existing draft:
    python devto_publish.py --publish --article-id 12345
"""
import argparse
import json
import os
import sys
import urllib.request
import urllib.error


API_BASE = "https://dev.to/api"


def get_api_key():
    key = os.environ.get("DEVTO_API_KEY", "").strip()
    if not key:
        print("ERROR: DEVTO_API_KEY environment variable is not set.", file=sys.stderr)
        print("Get your key at https://dev.to/settings/extensions", file=sys.stderr)
        sys.exit(1)
    return key


def post_article(title, tags, description, body, published=False, article_id=None):
    key = get_api_key()
    headers = {
        "api-key": key,
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    tag_list = [t.strip() for t in tags.split(",") if t.strip()]

    payload = {
        "article": {
            "title": title,
            "published": published,
            "body_markdown": body,
            "tags": tag_list,
            "description": description,
        }
    }

    data = json.dumps(payload).encode("utf-8")

    if article_id:
        url = f"{API_BASE}/articles/{article_id}"
        req = urllib.request.Request(url, data=data, headers=headers, method="PUT")
    else:
        url = f"{API_BASE}/articles"
        req = urllib.request.Request(url, data=data, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req) as resp:
            result = json.loads(resp.read().decode("utf-8"))
            return result
    except urllib.error.HTTPError as e:
        body_err = e.read().decode("utf-8")
        print(f"HTTP {e.code}: {e.reason}", file=sys.stderr)
        print(body_err, file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Publish or draft a dev.to article")
    parser.add_argument("--title", help="Article title")
    parser.add_argument("--tags", default="git,devops,productivity,tutorial", help="Comma-separated tags")
    parser.add_argument("--description", default="", help="Short meta description")
    parser.add_argument("--body-file", help="Path to markdown body file")
    parser.add_argument("--publish", action="store_true", help="Publish live (default: draft)")
    parser.add_argument("--article-id", type=int, help="Article ID to update/publish")
    args = parser.parse_args()

    # Publish existing draft
    if args.publish and args.article_id:
        result = post_article(
            title=args.title or "",
            tags=args.tags,
            description=args.description,
            body="",
            published=True,
            article_id=args.article_id,
        )
        print(f"✅ Published! URL: {result.get('url')}")
        return

    if not args.title:
        print("ERROR: --title is required", file=sys.stderr)
        sys.exit(1)
    if not args.body_file:
        print("ERROR: --body-file is required", file=sys.stderr)
        sys.exit(1)

    with open(args.body_file, "r", encoding="utf-8") as f:
        body = f.read()

    result = post_article(
        title=args.title,
        tags=args.tags,
        description=args.description,
        body=body,
        published=args.publish,
        article_id=args.article_id,
    )

    article_id = result.get("id")
    url = result.get("url") or f"https://dev.to/dashboard (article id: {article_id})"
    status = "published" if result.get("published") else "draft"
    print(f"✅ Article saved as {status}.")
    print(f"   ID  : {article_id}")
    print(f"   URL : {url}")


if __name__ == "__main__":
    main()
