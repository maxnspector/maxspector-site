# Pre-push check

The same full check runs before EVERY push, whatever changed (Max, 2026-12-15).
Judging a change "small" and checking only that part is how 12-13 v12 shipped
with rail.js missing from every case study.

## Steps (Claude runs these)

1. On the Mac, in the repo: `bash tools/pack-check.sh`
   (compares the working tree with the last commit; `bash tools/pack-check.sh <commit>` for another one).
   Writes `_scratch/check/` (after.tar, before-changed.tar, added.txt, ref.txt). About 6 seconds.
2. Stage those four files into the cloud workspace.
3. In the cloud workspace (it has Chrome and Playwright; the Mac's shell does not):
   `npm i wrangler@4` once in a work folder, then
   `python3 tools/check.py <staged _scratch/check folder> --out <run folder> --wrangler <work folder>/node_modules/.bin/wrangler`
   About 4 minutes. Writes report.md, diff.txt (every text change), and diff-*.jpg sheets.
4. Read report.md, ALL of diff.txt and every diff sheet. Every STOP line needs a reason
   that matches what Max asked for; any FAIL means do not push.
5. Give Max the Summary line with Checked / Not checked.

## What it checks

- A. Changed files: every file that differs from the last commit, with line counts.
- B. Rebuild: `build.py alex-ai fandom-brand client-brands` gives back exactly the pages being pushed.
- C. Page rules: same scripts and styles per page as before; rail pages load rail.js;
  every /css and /js link carries its current ?v= tag; every file a page, stylesheet or script points to exists.
- D. Browser, before AND after, every page at 1440 and 390: page errors, files that fail to load,
  sideways scroll; page name pinned in every section (rail pages); menu opens and closes;
  carousel advances; carousel Open pill; pause holds the slide, Next and Previous arrows step
  one slide, play resumes; hover montage on each homepage row;
  404 status; every _redirects line returns the same status and address as before.
- E. Screenshots, before vs after, motion off and videos on their first frame, compared screen by screen.
- F. Links: every link on every page goes to a page that exists (or a _redirects line), every
  #section it names is on that page, no placeholder `href="#"`, and every _redirects target and
  its #section exists. (Was tools/check_links.py; folded in 2026-12-18, so one command checks everything.)

## Not covered

Safari (Playwright's WebKit download is blocked in the cloud workspace), real phones,
how motion feels, Google Fonts (blocked in the workspace, so text renders in fallback fonts
in both copies), and the live site after the push.

## Proof it works (2026-12-15)

A copy with rail.js removed from the four case-study pages (the v12 bug) failed in B, C, D and E.
The real tree with only the build log changed passed with no false alarms (172 screens).
