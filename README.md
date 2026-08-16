# Canoe123 Documentation Site

Public [mkdocs-material](https://squidfunk.github.io/mkdocs-material/) site for the Canoe123 wiki,
deployed to GitHub Pages at https://anobleperson.github.io/siwiopenwiki/.

## How content gets here

The wiki content is **authored elsewhere** — in the Azure DevOps wiki export that lives in the
Canoe123 source tree (OneDrive-synced). This repo doesn't edit content directly; it mirrors it.

To pull in the latest content after editing the source wiki:

```bash
source .venv/bin/activate   # or: .venv/bin/python scripts/sync_wiki.py
scripts/sync_wiki.py
```

This copies the wiki export into `docs/`, fixes up relative links for the new folder layout,
reports any links that don't resolve to a real file, and regenerates the `nav:` block in
`mkdocs.yml` to match the wiki's own Tutorials / How-To Guides / Reference / Explanation
structure. Review the diff (`git status` / `git diff`), then commit.

By default it reads from the wiki export at:

```
.../Canoe123Source_2/Canoe123/docs/wiki
```

Pass `--source /path/to/other/export` to point at a different copy.

## Local preview

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve
```

Then open http://127.0.0.1:8000/.

## Deployment

Pushing to `main` triggers `.github/workflows/deploy.yml`, which runs `mkdocs gh-deploy` to build
the site and publish it to the `gh-pages` branch. In the repo's Settings → Pages, set the source to
"Deploy from a branch" → `gh-pages` (the workflow creates this branch on first run).

## Known content issue

`wiki/Canoe123-User-Interface/Config/Timing_Scoring-hardware.md` links to
`otherInstructions/Siwi Vic Instructions/...`, a document that was never included in this wiki
export. That link is dead until the target is either added to the export or the link is removed
at the source.
