# rietx-review

Review pages for [rietx](https://github.com/yue-here/rietx). When a change to rietx raises a
visual question, its before and after pictures go here, one folder per work package. rietx
itself takes no screenshots.

A page is `NNNN/README.md` beside its PNGs, where `NNNN` is the work package's number. GitHub
draws the pictures inline. A reader gets one link pinned to a commit:

    https://github.com/yue-here/rietx-review/blob/<sha>/NNNN/README.md

The page's shape and the commands that add one are in rietx's
[docs/wp/TEMPLATE-screenshots.md](https://github.com/yue-here/rietx/blob/main/docs/wp/TEMPLATE-screenshots.md).
`python3 check.py` fails on a page that opens with the wrong heading, leaves out a picture in
its folder, or embeds one that is not there. It runs on every push.

This repository is public. Use only synthetic or public data in a picture. Only the maintainer
has write access, so a contributor opens a pull request here, or attaches the pictures to the
rietx pull request.

Review pages from before 17 December 2026 are in rietx under `docs/wp/`, with their pictures
at commit
[`e642fc5b2`](https://github.com/yue-here/rietx/tree/e642fc5b2d017fb11ed651e361d1af78e08c3506/docs/wp).
