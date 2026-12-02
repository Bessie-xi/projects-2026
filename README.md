# SD5913 · 2026 Student Projects

A public, static showcase for Programming for Artists and Designers at PolyU School of Design. Every public team repo on the starter list has a card. This repo links out to projects; it does not build or run them and has no connection to the student registry database.

## For each team: make one pull request

1. Find your team's file in `projects/`. The file name is based on your team's GitHub repo.
2. If you have Write access, create a branch in this repo from `main`, such as `elemental-journey/showcase`. Without Write access, use the same steps in a fork. Use GitHub’s pencil button to edit the YAML on that branch, not `main`. Keep `repo:` as it is. Add an optional thumbnail in `assets/` on the same branch. Ask a teammate to check the demo URL while signed out.
3. Open one PR into `sd5913/projects-2026:main` with your YAML and optional image. Leave the PR for the instructor to review and merge. If you make no edits, your existing Source card will still be shown.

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

This package is for the public `sd5913/projects-2026` repository. Start it with a README so there is a `main` branch, then stage the showcase files in a setup PR. In **Settings → Pages → Build and deployment → Source**, choose **GitHub Actions**. Keep `main` protected using the gatekeeper settings below. Merging the setup PR runs the standard Pages deployment with no Cloudflare credentials; future content merges work the same way. If the first run precedes enabling Pages, use **Actions → Check and publish showcase → Run workflow** on `main`.

Confirm the first public deployment at `https://sd5913.github.io/projects-2026/` before merging the separate student registry link. Review team PRs for the right manifest and image only, permissions for the art and credits, and visitor-safe links. The preview is a PR artifact, not a production deployment.

### Direct student branches and a protected `main`

1. Before granting Write, protect only `main`: require pull requests, require the **Validate cards and build** check from GitHub Actions, and restrict who can push or merge to the instructor (`@venetanji`). Leave force push and deletion disabled. Enable **Do not allow bypassing the above settings** to keep the pull-request and CI gates in effect for admins too. Check that the `github-pages` environment allows deployments from `main` only.
2. Grant **Write** to the course student team on **this repository only**. Do not change organization base permissions. Check a student account can create a topic branch but cannot push or merge to `main`.
3. `.github/CODEOWNERS` requests the instructor’s review. With only one gatekeeper, don’t make his own approval a required review on every PR: GitHub doesn’t let authors approve their own PRs. The push restriction is what gives him the gate. If required approvals are desired as well, designate a backup reviewer first.

## Local checks and preview

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python build.py
python -m http.server 8000 --directory _site
```

Open http://localhost:8000. Build output is ignored; the publishing workflow creates it afresh.
