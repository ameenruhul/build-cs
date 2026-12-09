# Maintainer launch checklist

The repository name BuildCS is provisional; change it if desired. No GitHub organization, account, live repository, event or external service is created by this archive.

1. Create an empty public repository (for example `buildcs`); do not initialize conflicting files if uploading this archive.
2. Extract the ZIP and upload the contents, including hidden `.github/` and `.gitignore` files. Git CLI is easiest (see below).
3. Set description: Learn computer science by building ambitious open-source engineering systems.
4. Enable Issues and optionally GitHub Discussions; create categories for introductions, technical questions, progress and office hours. Confirm Actions can run.
5. Add a maintainer contact route suitable for confidential conduct reports. Review MIT licensing and the copyright notice. Choose a repository name after checking availability if necessary.
6. Announce the initiative, share the README, and invite students to fork. Start with a manageable number of volunteer mentoring sessions rather than promising supervision for every participant.
7. Review showcase PRs for meaningful learning evidence, not polished marketing. Invite volunteer reviewers only with their agreement.

## Upload with Git

```bash
cd buildcs
git init -b main
git add .
git commit -m "Launch BuildCS: 40 open-source engineering challenges"
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git push -u origin main
```

Replace the placeholders with your new repository. Authenticate using your own GitHub-approved method; never store access tokens in files. If the remote already contains commits, integrate those changes instead of force-pushing.

## Suggested initial announcement

We study compilers, operating systems, databases and networking in university, but rarely get to build these systems ourselves. BuildCS is an open-source initiative for undergraduate engineering students to learn computer science by building ambitious real-world systems. Pick one of 40 engineering challenges, fork the repository, build at your own pace with AI assistance if you wish, document what you learn, and share your progress. Optional technical discussions and mentoring sessions will be announced on GitHub. No application, fee or certificate required.
