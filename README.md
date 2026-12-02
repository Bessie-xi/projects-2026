# SD5913 · 2026 Student Projects

**[View the live showcase →](https://sd5913.github.io/projects-2026/)**

Explore student projects from Programming for Artists and Designers at PolyU School of Design. Each team already has a card. This repo publishes the showcase; teams host their own demos and downloads.

## Update your team's card

Submit **one pull request per team** with your project's info and an optional thumbnail. You can do it all in GitHub, without a local setup.

### 1. Create a branch

In this repo, open the branch menu, start from `main`, and create a branch such as `elemental-journey/showcase`. If GitHub won't let you create a branch here, click **Fork** and create the branch in your fork instead.

### 2. Edit your YAML and add an image

On your branch, find your team's `.yml` file in [`projects/`](projects/) and click the pencil icon. Keep `repo` unchanged. Update your title and add a short description that tells visitors what they can do. Commit to your branch.

For a thumbnail, stay on the same branch and open [`assets/`](assets/). Choose **Add file → Upload files**, upload a JPG, PNG, WebP or AVIF under 2 MB, and commit it. Use a unique lowercase filename based on your project. Put the exact path in `image` and describe what's visible in `image_alt`. Only upload artwork you have permission to share.

```yaml
repo: sd5913/No-Idea-project
title: Elemental Journey
description: Reshape a puzzle world using four elements.
image: assets/elemental-journey.webp
image_alt: A tiny explorer on a jungle pathway.
action: play
link: https://sd5913.github.io/No-Idea-project/
```

- **Demo:** Use `play`, `watch` or `download` with a public HTTPS link. Ask a teammate to open it while signed out. If it needs an account, camera or second player, say so in the description.
- **No demo or image yet?** Leave out both `action` and `link` for a Source-only card. Leave out both `image` and `image_alt` to use the default artwork.
- **Credits:** The optional `credits` field is public. Agree on the credit line with your team. Don't include student IDs, private links or credentials.

### 3. Open your pull request

1. Open [**Pull requests**](https://github.com/sd5913/projects-2026/pulls) → **New pull request**. Set the base to `sd5913/projects-2026:main` and compare it with your branch. For a fork, click **compare across forks** and select your fork and branch.
2. Use a title like **Update showcase card: Elemental Journey**. In **Files changed**, make sure the PR contains only your team's YAML and optional thumbnail. Mention the demo link and anything the reviewer needs to test it.
3. Wait for **Validate cards and build**. You can download the `showcase-preview` artifact from the workflow run. If you need to fix anything, commit to the same branch; the PR updates automatically. Leave the merge to the instructor. Your changes go live after the merge and Pages deployment.

## For the instructor

Review that each PR touches only that team's YAML and thumbnail, that the team can share its art and credits, and that any demo link works for visitors. A PR preview is a downloadable artifact, not a public deployment.

### Repository access and publishing

1. Before granting Write, protect `main`: require pull requests and the **Validate cards and build** check, restrict who can push or merge to `@venetanji`, leave force pushes and deletions disabled, and enable **Do not allow bypassing the above settings**.
2. Grant the `2026-cohort` team **Write** on this repository only. Don't change organization-wide permissions. Check that a student can push a topic branch but can't push or merge to `main`.
3. `.github/CODEOWNERS` requests the instructor's review. The push restriction enforces who can merge. If you also require approvals, designate a backup reviewer: GitHub doesn't let PR authors approve their own PRs.

In **Settings → Pages**, use **GitHub Actions** as the source and limit the `github-pages` environment to `main`. If a deployment needs to be rerun, use **Actions → Check and publish showcase → Run workflow** on `main`.

## Local checks and preview

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python build.py
python -m http.server 8000 --directory _site
```

Open http://localhost:8000. Build output is ignored; the publishing workflow creates it afresh.
