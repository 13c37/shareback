# contributing

userscript that gives sites the browser's own `navigator.share` back when windscribe's extension has emptied it; what it does, install and changelog in [README.md](README.md).

## git and prs

- work on a branch, open a pr, squash-merge it once ci is green (title = pr title), then delete the branch.
- lasting decisions go into this file or `docs/` in the same pr that makes them.

## writing style: lowercase only

everything written in this repo is lowercase: commit messages, pr titles and bodies, issue and review comments, readmes and other docs, headings.
- this includes names and acronyms: github, ci, pr.
- keep the original case only where changing it would break something: code, identifiers, file names and paths, commands, env vars, urls, and anything inside `backticks` or code blocks.
- commits: conventional commits, lowercase subject, e.g. `fix(scope): short imperative summary`.

## repo-specific rules

- **scope**: this one function, nothing else. it runs on every site, so no grants, no settings, no requests.
- **own script, not part of xtweaks**: windscribe breaks sharing on every site, xtweaks only runs on x.
- **tests**: `python tests/suite.py` before every push (setup in the file's header). it holds a copy of windscribe's content script; when windscribe changes theirs, change the copy first.
- **live check**: the suite uses a stand-in for the browser's share function. check changes in a real browser with windscribe installed: `String(navigator.share)` must contain `[native code]`.
- **releases**: a user-facing change bumps `@version` and adds a `### <version>` entry under `## changelog` in the readme, in the same commit. a merge to `main` is a release: `.github/workflows/release.yml` makes the tag and the github release, never by hand.
- **greasy fork**: published as [script 614060](https://greasyfork.org/en/scripts/614060-shareback). the page's additional info is [GREASYFORK.md](GREASYFORK.md); update it when user-facing text changes. script and text sync from the raw files on `main`.
- **actions** are pinned to a commit sha with the version as a comment.
