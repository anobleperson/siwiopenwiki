#!/usr/bin/env python3
"""
Pull the Canoe123 Azure DevOps wiki export into docs/ and regenerate the
mkdocs nav to match its structure.

Source of truth is the OneDrive-synced wiki export (Azure DevOps wiki
format: a root page + a same-named sibling folder holding subpages, plus
a shared .attachments folder). This script:

  1. Copies wiki/.attachments -> docs/attachments (drops the leading dot;
     mkdocs/CI tooling can be inconsistent about honoring dotfiles).
  2. Copies wiki/<Root-Page>/ -> docs/wiki/ (drops the unwieldy top-level
     folder name; relative link depth is unaffected since it's still one
     directory level).
  3. Copies wiki/<Root-Page>.md -> docs/index.md.
  4. Rewrites in-page relative links so they still resolve after the
     renames above (.attachments/ -> attachments/, and the root-page
     folder name -> wiki/).
  5. Verifies every relative markdown/image link resolves to a real file
     and reports anything broken instead of silently shipping a dead link.
  6. Regenerates the `nav:` block in mkdocs.yml from docs/index.md's own
     nested bullet list, so the site's sidebar always matches the order
     the wiki's authors curated (Tutorials / How-To / Reference / ...).

Usage:
    ./scripts/sync_wiki.py
    ./scripts/sync_wiki.py --source "/path/to/other/wiki/export"
"""
import argparse
import os
import re
import shutil
import sys
import urllib.parse

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_SOURCE = (
    "/Users/ash/Library/CloudStorage/OneDrive-Personal/Documents/From MacBook/"
    "2025/Slalom/Timing/Siwidata/SourceCode/Canoe123Source_2/Canoe123/docs/wiki"
)
DOCS_DIR = os.path.join(REPO_ROOT, "docs")
MKDOCS_YML = os.path.join(REPO_ROOT, "mkdocs.yml")
NAV_BEGIN = "# --- BEGIN GENERATED NAV (scripts/sync_wiki.py) ---"
NAV_END = "# --- END GENERATED NAV ---"


def find_root_page(source):
    """Azure DevOps wiki exports have exactly one top-level '<Name>.md' file
    with a sibling '<Name>/' folder holding the rest of the pages."""
    candidates = [
        f for f in os.listdir(source)
        if f.endswith(".md") and os.path.isdir(os.path.join(source, f[:-3]))
    ]
    if len(candidates) != 1:
        sys.exit(
            f"Expected exactly one root wiki page + matching folder in {source}, "
            f"found: {candidates}"
        )
    return candidates[0][:-3]  # strip .md


def copy_content(source):
    # Only clear the paths we manage. docs/ can also hold hand-maintained
    # assets (e.g. stylesheets/) that must survive a re-sync.
    for managed in ("wiki", "attachments", "index.md"):
        managed_path = os.path.join(DOCS_DIR, managed)
        if os.path.isdir(managed_path):
            shutil.rmtree(managed_path)
        elif os.path.exists(managed_path):
            os.remove(managed_path)
    os.makedirs(DOCS_DIR, exist_ok=True)

    attachments_src = os.path.join(source, ".attachments")
    if os.path.isdir(attachments_src):
        shutil.copytree(attachments_src, os.path.join(DOCS_DIR, "attachments"))

    root_name = find_root_page(source)
    shutil.copytree(os.path.join(source, root_name), os.path.join(DOCS_DIR, "wiki"))
    shutil.copy(os.path.join(source, f"{root_name}.md"), os.path.join(DOCS_DIR, "index.md"))
    return root_name


def rewrite_links(root_name):
    for dirpath, _dirs, files in os.walk(DOCS_DIR):
        for fname in files:
            if not fname.endswith(".md"):
                continue
            path = os.path.join(dirpath, fname)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            new_text = text.replace(".attachments/", "attachments/")
            new_text = new_text.replace(f"{root_name}/", "wiki/")
            if new_text != text:
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(new_text)


def check_links():
    """Report (don't silently fix) any relative link that doesn't resolve.
    Known pre-existing issue in the source wiki: Timing_Scoring-hardware.md
    links to an 'otherInstructions/...' doc that was never part of this
    wiki export."""
    missing = []
    for dirpath, _dirs, files in os.walk(DOCS_DIR):
        if "attachments" in dirpath.split(os.sep):
            continue
        for fname in files:
            if not fname.endswith(".md"):
                continue
            path = os.path.join(dirpath, fname)
            with open(path, encoding="utf-8") as fh:
                content = fh.read()
            for m in re.finditer(r"\]\(([^)]+)\)", content):
                target = m.group(1).split("#")[0]
                if not target or target.startswith(("http://", "https://", "mailto:")):
                    continue
                target = urllib.parse.unquote(target)
                resolved = os.path.normpath(os.path.join(dirpath, target))
                if not os.path.exists(resolved):
                    missing.append((os.path.relpath(path, REPO_ROOT), target))
    return missing


class Node:
    def __init__(self, title, path=None):
        self.title = title
        self.path = path
        self.children = []


ITEM_RE = re.compile(
    r"^(?P<indent>\s*)-\s+(?:\[(?P<title>[^\]]+)\]\((?P<path>[^)]+)\)|(?P<plain>.+))\s*$"
)


def parse_nav_tree(index_md_path):
    with open(index_md_path, encoding="utf-8") as fh:
        lines = fh.readlines()

    root = Node("__root__")
    stack = [(-1, root)]
    for line in lines:
        if not line.strip().startswith("-"):
            continue
        m = ITEM_RE.match(line.rstrip("\n"))
        if not m:
            continue
        level = len(m.group("indent")) // 2
        node = (
            Node(m.group("title"), m.group("path"))
            if m.group("title")
            else Node(m.group("plain").strip())
        )
        while stack and stack[-1][0] >= level:
            stack.pop()
        stack[-1][1].children.append(node)
        stack.append((level, node))
    return root


def node_to_yaml_lines(node, indent):
    pad = "  " * indent
    if not node.children:
        yield f"{pad}- {yaml_scalar(node.title)}: {node.path}"
        return
    yield f"{pad}- {yaml_scalar(node.title)}:"
    if node.path:
        yield f"{pad}  - Overview: {node.path}"
    for child in node.children:
        yield from node_to_yaml_lines(child, indent + 1)


def yaml_scalar(s):
    if re.search(r'[:#\[\]{}?"\'|>&*!%@`]', s) or s != s.strip():
        return '"' + s.replace('"', '\\"') + '"'
    return s


def build_nav_block(index_md_path):
    root = parse_nav_tree(index_md_path)
    lines = [NAV_BEGIN, "nav:", "  - Home: index.md"]
    for child in root.children:
        lines.extend(node_to_yaml_lines(child, 1))
    lines.append(NAV_END)
    return "\n".join(lines) + "\n"


def update_mkdocs_yml(nav_block):
    with open(MKDOCS_YML, encoding="utf-8") as fh:
        text = fh.read()
    pattern = re.compile(
        re.escape(NAV_BEGIN) + r".*?" + re.escape(NAV_END) + r"\n?", re.DOTALL
    )
    if not pattern.search(text):
        sys.exit(
            f"Could not find nav markers ({NAV_BEGIN} / {NAV_END}) in mkdocs.yml. "
            "Has the file been edited manually?"
        )
    new_text = pattern.sub(nav_block, text)
    with open(MKDOCS_YML, "w", encoding="utf-8") as fh:
        fh.write(new_text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default=DEFAULT_SOURCE, help="Path to the wiki export folder")
    args = parser.parse_args()

    if not os.path.isdir(args.source):
        sys.exit(f"Source wiki folder not found: {args.source}")

    print(f"Syncing wiki content from:\n  {args.source}\ninto:\n  {DOCS_DIR}\n")
    root_name = copy_content(args.source)
    rewrite_links(root_name)

    missing = check_links()
    if missing:
        print(f"WARNING: {len(missing)} link(s) do not resolve to a file on disk:")
        for path, target in missing:
            print(f"  {path} -> {target}")
        print()

    nav_block = build_nav_block(os.path.join(DOCS_DIR, "index.md"))
    update_mkdocs_yml(nav_block)
    print("Regenerated nav in mkdocs.yml from docs/index.md.")
    print("\nDone. Review the diff, then `mkdocs serve` to preview, or `git status` to see what changed.")


if __name__ == "__main__":
    main()
