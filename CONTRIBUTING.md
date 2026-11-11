# Working on Atlas together

## First-time setup (your friend)
1. Accept the GitHub collaborator invite, then: `git clone <repo-url>` and `cd atlas`
2. `npm install` then `npx prisma generate`
3. Create `.env` and `.env.local` (copy `.env.example`). Real keys are NOT in git; get them privately from Affan.
4. `npm run dev`

## Daily workflow (both of you)
- Start: `git pull --rebase`
- Work on a branch for anything big: `git checkout -b my-feature`
- Save: `git add -A && git commit -m "what changed"`
- Share: `git pull --rebase && git push`
- Two people editing the same file: git merges automatically; if it reports a conflict, open the file, keep both sides' changes, then `git add` the file and `git rebase --continue`.

## Rules
- Never commit `.env*`, `.vercel`, or `.neon` (already in .gitignore).
- Pull before you start and before you push, so you never overwrite each other.
- Production deploys (`ship-new.bat`) should be done by one person at a time, from an up-to-date `main`.
