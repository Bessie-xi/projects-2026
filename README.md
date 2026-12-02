# SD5913 · 2026 Student Projects

A public, static showcase for Programming for Artists and Designers at PolyU School of Design. Every public team repo on the starter list has a card. This repo links out to projects; it does not build or run them and has no connection to the student registry database.

## For each team: make one pull request

1. Find your team's file in `projects/`. The file name is based on your team's GitHub repo.
2. Use GitHub's pencil button to edit it; offer your edits as a pull request from a fork. Keep the repo field as it is. If you add an image, put it in `assets/` on the same branch (you can include it in the same PR). Ask a teammate to check the URL signed out.
3. Leave the PR for the instructor to merge. If you make no edits, your existing Source card will still be shown.

Example:

```yaml
repo: sd5913/No-Idea-project
title: Elemental Journey
description: Reshape a puzzle world using four elements.
image: assets/elemental-journey.webp
image_alt: A tiny explorer on a jungle pathway.
action: play
link: https://sd5913.github.io/No-Idea-project/
credits: Team name or preferred public credits
```

- Only `repo` and `title` are required. Use `play`, `watch`, or `download` with a public HTTPS link. Omit both `action` and `link` for a Source-only card. Source is always included.
- A thumbnail is optional. Use your own image or one you can share, in JPG, PNG, WebP or AVIF, under 2 MB. Give it useful alt text. Leave out `image` and `image_alt` if using the default art.
- Confirm any public team credits with teammates. Don't include student IDs, private links or credentials. If a demo needs an account, camera or a second player, put that in the description or use a walkthrough instead.
- You don't need to set up GitHub Actions. This repo checks your card and builds a downloadable preview on the PR.

## For the instructor

This package is for the public `sd5913/projects-2026` repository. Start it with a README so there is a `main` branch, then stage the showcase files in a setup PR. In **Settings → Pages → Build and deployment → Source**, choose **GitHub Actions**. Protect the default branch with review if desired. Merging the setup PR runs the standard Pages deployment with no Cloudflare credentials; future content merges work the same way. If the first run precedes enabling Pages, use **Actions → Check and publish showcase → Run workflow** on `main`.

Confirm the first public deployment at `https://sd5913.github.io/projects-2026/` before merging the separate student registry link. Review team PRs for the right manifest and image only, permissions for the art and credits, and visitor-safe links. The preview is a PR artifact, not a production deployment.

## Local checks and preview

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python build.py
python -m http.server 8000 --directory _site
```

Open http://localhost:8000. Build output is ignored; the publishing workflow creates it afresh.
