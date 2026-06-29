# Git — Senior SDET Interview Q&A

## Questions
1. merge vs rebase?
2. fetch vs pull?
3. Resolve merge conflicts?
4. Branching strategy (GitFlow/trunk)?
5. revert vs reset vs checkout?
6. cherry-pick use?
7. stash?
8. squash commits?
9. tags & releases?
10. .gitignore?
11. PR review best practices?
12. Hooks (pre-commit)?
13. Undo last commit (pushed vs not)?
14. Detached HEAD?
15. Mono vs multi repo for tests?

## Answers
**1. merge vs rebase:** merge keeps history + merge commit; rebase replays commits linear. Rebase local, merge shared.

**2. fetch vs pull:** fetch downloads; pull = fetch + merge.

**3. Conflicts:** open files, fix markers, add, continue/commit.

**4. Branching:** trunk-based + short feature branches + PRs is modern; GitFlow heavier.

**5. revert/reset/checkout:** revert new undo commit (safe shared); reset moves HEAD (local); checkout switches/restore.

**6. cherry-pick:** apply one commit to another branch — hotfix.

**7. stash:** shelve WIP, switch tasks, pop later.

**8. squash:** combine commits into one clean commit on merge.

**9. tags:** mark releases v1.2.0; annotated tags.

**10. gitignore:** exclude venv, node_modules, reports, secrets.

**11. PR:** small, tests, description, reviewers, CI green, no secrets.

**12. Hooks:** pre-commit lint/format/test before commit.

**13. Undo:** not pushed reset --soft; pushed = revert.

**14. Detached HEAD:** on commit not branch; create branch to keep work.

**15. Mono vs multi:** mono = shared CI/easy refactor; multi = isolation. Tests often in app repo.
