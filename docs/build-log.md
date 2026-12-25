# maxspector.com rebuild — build log

<!-- START HERE -->
**SESSION 38 WRAPPED 2026-12-24.** Unpushed: only this log (`12-24 v5 – Build log wrap`, no site change). `12-24 v3 – Alex thread animation` (35e6ee6) broke in Safari; `12-24 v4 – Alex animation fixed for Safari` PUSHED (c119f97) and LIVE. [stated] Max 12-24: looks good now on Safari. CHECKED LIVE in the built-in browser at 1440 and 390: new files served, plays, no page errors. Not checked: iPhone. Unpushed: only this log.
**NEXT: "Website rebuild"** → the open list:
  1. Max looks at, when convenient: the thread animation on an iPhone; the Presentation Design panels (Fandom) and the Client Brands homepage row and hover in Safari and on a phone.
  2. Needs Max's art or edits: animation 12c edits; phone frames for the Presentation Design panels, FanDNA first (low priority, don't lose); original logo files for the larger logo layout; Alex mobile hero redesign (Max, later).
  3. Placement of the "How can Alex help?" animation, not decided.
  4. Claude cleanup: unused old files (needs a delete permission once).
- Test pages for Safari: claude.ai artifacts need Safari 26.2 or later, and Max's Safari is older, so they don't open there. For a Safari look before a push, give him one self-contained .html file to open in Safari (fonts inlined, animation in an iframe).
- SAFARI BUG: [stated] Max 12-24: live version badly broken; Safari only. His screenshot: whole line showing while the list was halfway, stray green pieces, right only in small patches around the dots and labels. Likely cause (Claude, not reproduced: WebKitGTK 2.52 on Linux plays the broken version correctly): Safari on the Mac doesn't repaint when animated SVG masks change, so the last loop's line stays. FIX: no SVG or masks left; the line and the Alex mark are drawn on canvases every frame (drawLine / drawMark in player.js), bubble fill is a plain div. Same look: compared at 61 moments, differences only at edges, under 1 px. Full check vs 35e6ee6: B-F PASS, 185 screens unchanged, 2 files changed as intended.
- LESSON: new motion gets a look in real Safari on the test page BEFORE the push, not after.
- SELF-PLAYING THREAD ANIMATION (12d): [stated] APPROVED Max 12-24 ("ready to place on the real site"). Last row of Identity & Design Language on the Alex page, after the website on a laptop. Loops every 15 s; starts when half of it shows, pauses off screen. Desktop 1200x750 stage (913x571 at 1440, 28 below the laptop), phone 390x580 (16 below).
- [stated] Max's notes that shaped it: Faster speed for the first half; second half (from where the thread straightens) much quicker (11.3 -> 4.8 s); loop; at least 40 px taller, bubble was too close to top and bottom (15 -> 43 px); no slowdown in the shrink around "at agentic speed and scale" (the bubble now has its own clock, BOX in player.js, separate from the text).
- Files: assets/alex-ai/anim-thread.html, anim-thread-mobile.html, -poster .jpg/.avif for each; block in content/alex-ai.yml. Source: _scratch/alex-video/; rebuild = `python3 _scratch/alex-video/build_video.py _scratch/alex-anim/round-12-index.html assets/alex-ai`. Pace is built in (KNOTS and BOX in player.js), so no `speed:` key.
- Full check vs f36d01c: first run FAILED in D (browser console errors: blank {{ }} placeholders were read before the script filled them; not visible). Fixed: the art sits in a <template> and is filled before it goes on the page. Second run: B C D F PASS. STOPs explained: 4 changed + 6 new files as intended; Alex pages 599 px taller at 1440 and 596 at 390 = the new row + gap; every other element same size, only moved down. The fixed file matches the approved test page on 62 of 62 frames at both sizes. Only this log changed after the check. Not checked: Safari, a real phone, the live site.
- Test page (private, frames identical): https://claude.ai/artifact/GqP199WzRzXeQHJ1Au1CgE. 12c still needs Max's edits.

**SESSION 37 WRAPPED 2026-12-24.** Unpushed: only this log (`12-24 v2 – Build log wrap`, no site change).
**NEXT: "Website rebuild"** → FIRST PRIORITY, [stated] Max 12-24: look at an HTML video version of the thread animation (12d) instead of the parallax scrolling version, placed at the end of the first section of the Alex page. Then the open list.
- Notes for that build (Claude's reading, not confirmed by Max): "HTML video" = an HTML animation that plays by itself, like the hiring animation (`embed:` in alex-ai.yml), not an .mp4; first section = Identity & Design Language, which now ends with the website-on-laptop image. The math already takes one progress number from 0 to 1, so _scratch/alex-stage/thread.js can be driven by a clock instead of the scroll. To settle: running time, loop or play once. The hiring animation opens the same section and tells a similar story.
- REJECTED, Max 12-24: the scroll-driven version full width after the intro ("I don't think it's working"). 12c still needs his edits; not discussed whether it becomes a video too.
**Session 37 details.** `12-23 v5` PUSHED (2aed668). PUSHED `12-24 v1 – Client Brands cover resized, hover crops restored` (2d01271) and CHECKED LIVE 12-24 in the built-in browser: new cover and all 4 hover images load, row shape right at desktop and 390, no page errors. Not checked: Safari, a real phone.
- HOMEPAGE CLIENT BRANDS ROW: [stated] Max 12-24, Figma 277:10537: cover redrawn at 913x560 so the row is close in size to the two above it, which lets the hover images go back near their earlier crops. Built: montage/cb-grid-2 (1826x1120, 2x export, JPG q84 + AVIF q78), now eight logos, outer four cropped by his frame; row shape 912/608 -> 913/560 (same as the Fandom row). Hover recut to 913:560 from the larger sources, matched by measurement to the pre-12-23 crops: cb-verve-3, cb-venus-4, cb-caw-3 (1826x1120), cb-brownie-3 (1805x1107, from v2/bm-hero.jpg). Verve is his earlier tight crop, V and E at the edges. Order unchanged: Verve, Venus, Craftsman and Wolves, Brownie & Madam, then the grid. Now unused: cb-grid, cb-verve-2, cb-venus-3, cb-caw-2, cb-brownie-2. Measured: 1440 = 913x560, 1920 = 1233x757, 390 = 390x239 (each equal to the Fandom row); no sideways scroll or page errors. Full check vs 2aed668: B C D F PASS; STOPs explained (this row only; homepage 48 px shorter at 1440, 21 at 390). Only this log changed after the check. Not checked: Safari, a real phone.
- ALEX THREAD ANIMATION (12d) IN PLACE, TEST ONLY: [stated] Max 12-24 picked the paused animations back up. Close to done as design artifacts; he's unsure how to include them, likes the parallax scrolling, worries it feels out of place, wants a test/staging view. First try: the thread animation full width, like the hero image, right after the intro text. BUILT as private artifact "Alex page test: thread animation" (https://claude.ai/artifact/XxW43jwuiBW8gxo1bsCLCj, version 1798148668-a9a6): a copy of the live Alex page with 12d (12d mobile at 860 px and under) pinned to the page scroll, same 28 inset and height as the cover, edge to edge on phones. Panel at the bottom switches scroll length: Short 3 screens, Medium 6 (default), Original 13 (about the artifact's), Off. Animation math unchanged from round 12; runs without React or Babel. It starts while the frame is still scrolling in, so the frame doesn't pin empty. Source: _scratch/alex-stage/ (build_stage.py, thread.js, thread.css, panel.html); rebuild = build_stage.py <site root> <round-12-index.html> <out>. Nothing in the live page changed. Checked in Chrome at 1440 and 390: plays start to finish, no sideways scroll, no script errors. Not checked: Safari, a real phone, reduced motion.

**SESSION 36 WRAPPED 2026-12-23.** Pushed and checked live: `12-23 v2` (3859338), `12-23 v3` (33f0301), `12-23 v4` (5ffe34d). Unpushed: only this log (`12-23 v5 – Build log wrap`, no site change).
**NEXT: "Website rebuild"** → (1) raise the paused Alex animations reminder below; (2) then the open list. Max still to look at in Safari and on a phone: the new Presentation Design panels, the Client Brands row and its hover.
- STATE OF FANDOM SUBHEAD: [stated] Max 12-23: "Strategic insights on fan behavior, brought to Fandom’s B2B audience through live-streaming events and client presentations." Built (closing period added by Claude to match the other subheads). Full check vs 0cc7414: B C D F PASS; STOPs explained (this line at 1440; one more text line at 390, so the page is 24 px taller and later screens shift). Only this log changed after the check. PUSHED `12-23 v2 – State of Fandom subhead` (3859338) and CHECKED LIVE 12-23 in the built-in browser (new line shows, no broken images, no sideways scroll, no page errors; not Safari or a real phone). The search for an old written description is closed.
- REAL-PHONE CHECK: [stated] Max 12-23: the Fandom slide wall and the Alex hiring animation both look good on mobile, and in Safari. Homepage hover sequences in Safari: not specifically confirmed.
- NEW PRESENTATION DESIGN SECTION: [stated] Max 12-23, Figma 258:5217 ("updated presentation design section (with animation placeholder) up top"). Order: live moving slide wall (his flat image is the placeholder), all-hands panel, FanDNA + franchise pie, Fan Journey trio, template grid. Each panel exported 2x from Figma as one image: assets/fandom-brand/pres-panel-{allhands,fandna,fan-journey,templates} (2400 wide, JPG q84 + AVIF q78). Replaces the light-gray collage, the 2024/2025 all-hands pair, reach-fans / work-together pair, context-matters and the Fan Journey laptop (files kept, now unused on this page). Rows 28 apart (29 in Figma). Wall keeps its approved shape (Figma placeholder is 1200x675). Full check vs 3859338: B C D F PASS; STOPs explained (3 files + 8 new images as intended; section 401 px shorter at 1440 and 756 at 390, every other section the same height, so later screens only moved up). Measured at 1440: all five 913 wide, 28 apart, at file proportions; 1920, 800, 390 fine; no sideways scroll, no page errors. Only this log changed after the check. Open for Max: small slide text in the panels at 390 (each is 190-245 tall); optional taller phone crops. PUSHED `12-23 v3 – New Presentation Design section` (33f0301) and CHECKED LIVE 12-23 in the built-in browser at 1440 and 390: all images load, wall rows move opposite ways, no sideways scroll, no page errors. Not checked: Safari, a real phone.
- HOMEPAGE CLIENT BRANDS ROW: [stated] Max 12-23, Figma 276:10274: new cover = his six-logo grid (HDC, GG, SFH, CAW, CC, Ft MC); keep the Craftsman and Wolves image (old cover) in the hover; remove Kayu from the hover. Built: montage/cb-grid (1824x1216, 2x export, JPG q84 + AVIF q78); row shape 913/547 -> 912/608 so the grid is uncropped (61 px taller at 1440). Hover order: Verve, Venus, Craftsman and Wolves, Brownie & Madam, then the grid. Hover art recut to 3:2 from bigger sources so no wordmark is cut: cb-verve-2 (whole verve-hero-mosaic.jpg; the old tight crop clipped the V and E), cb-venus-3 (Max's upload), cb-caw-2, cb-brownie-2. Old cb-0/verve/venus-2/3/4 unused on the homepage. Full check vs 33f0301: B C D F PASS; STOPs explained (this row only; homepage 61 px taller at 1440, 27 at 390). Measured 913x609 / 1233x822 / 390x260, hover order confirmed in Chrome, no errors. Only this log changed after the check. PUSHED `12-23 v4 – New Client Brands homepage cover` (5ffe34d) and CHECKED LIVE 12-23 in the built-in browser: grid cover at 1440 and 390, hover order correct, all images load, no page errors. Not checked: Safari, a real phone.
- CACHING: DONE 2026-12-23, OK'd by Max. Cloudflare > maxspector.com > Caching > Configuration > Browser Cache TTL changed from "4 hours" to "Respect Existing Headers" (still set after a reload). CHECKED LIVE: page, jpg, avif, svg, mp4, woff2, js, css and animation html all send max-age=0, must-revalidate; unchanged art, fonts, CSS and JS answer 304 (nothing re-downloaded). Browsers now ask about each file on every visit, so a pushed replacement shows on the next page load even under the same file name. Copies saved before the switch can last until about 9:20 pm PT on 12-23. Undo = set it back to "4 hours". Not a _headers change, so nothing to push. This replaces the four caching options below; the saved 30-day patch should NOT be applied. New file names for replaced art are no longer required for caching.

**SESSION 35 WRAPPED 2026-12-23.** `12-23 v1` PUSHED (0cc7414) and CHECKED LIVE (built-in browser, www.maxspector.com/fandom-brand, 1440 and 390): all slides load, rows move in alternating directions, no sideways scroll, no page errors. Not checked: Safari, a real phone (Max). Unpushed: only this log (`12-23 v2 – Build log wrap`, no site change).

(The caching options and the search for the old State of Fandom text that stood here are closed; see session 36 above. History is in git, 0cc7414.)
- Testing note: motion freezes and lazy images stall while the browser pane is hidden; call browser.show() first.

**SESSION 34 WRAPPED 2026-12-23.** `12-22 v3` checked live (passes at 1440 and 390). BUILT, NOT PUSHED: `12-23 v1 – Moving slide wall on the Fandom page` (includes the earlier log-only wrap note). NEXT: "Website rebuild" → raise the paused Alex animations reminder below; check 12-23 v1 live, including motion in Safari and on a real phone; then the open list (asset caching, unused old files).
- What it is: first block of Presentation Design on /fandom-brand, 28 above the template collage (16 on phones). 36 finished slides, 6 rows, tilted 10 degrees, alternating directions, 9 s per slide (54 s loop). Stripes "Softer": ground #758B8E, dark #6A8185, white 10%.
- How: new `slide_rows:` item in build.py media() (folder, count, rows, alt, back); CSS in fandom-brand.yml `css:`; files assets/fandom-brand/slide-rows/01-36 (.jpg q84, .avif q78, 720x405; 1.2 MB as AVIF). Loads when within 1200 px of the window, pauses off screen, holds still under reduced motion. Site rule `.cs-img img{border-radius:0!important}` needed an !important override for the rounded slide corners. To change slides: edit `rows` in _scratch/fandom-slide-rows/cut-slides-v3.py, then run export-site.py with cut-slides-lib.py on the path as slidelib.py (needs the two Dropbox website folders and the GP Decks folder connected), then `python3 build.py fandom-brand`.
- Checked: full pre-push check vs de4992a, B C D F PASS; STOPs all expected (changed files, 72 new images, page height +624 at 1440 and +478 at 390 = wall + gap, later screens shifted). Measured at 1440, 1920, 800 and 390: same width as the collage below, all slides load, rows move opposite ways, no sideways scroll, no page errors. Only this log changed after the check. Not checked: Safari, real phones, how the motion feels.

**SESSION 34 (2026-12-23), FANDOM SLIDE ROWS (how it was decided; now built, see the wrap above):** [stated] Max wants his tilted slide collage (Presentations_cover_3-1.indd) remade in motion: rows of slides moving in alternating directions, to show how many slide designs and types the system has; compare tilted vs not tilted; simplify the background and foreground graphics. BUILT as private artifact "Fandom slide rows, tilted vs straight" (https://claude.ai/artifact/E1s42miD5cPgpyVbKCiHbh, version 1798068313-5b21): A tilted 10 degrees (6 rows), B straight (4 rows), phone versions of both, speed and background buttons. Flat ground, no light streaks or shadows. 36 slides = 9 templates cut from Company_templates_01.png + 27 finished slides (site Linked Art PNGs and the Fandom 2022 GP, Fandom 2024 GP Deck and 2025 Mobile Gaming PDFs), 720x405 WebP, 1.1 MB total. Left out: PDF pages with broken line breaks, two slides naming employees, slides already shown as stills in the section. Source: _scratch/fandom-slide-rows/ (index.html, slides/, cut-slides.py). [stated] DECIDED Max 12-23: TILTED, MEDIUM speed (9 s per slide), the current page's background (#838D86), plus his InDesign background stripes behind the slides (flat looked flat). NO blank templates (they're in the template collage, which stays below; they don't belong beside finished slides). NO all-hands slides, no 2022 dates. ROUND 2 BUILT (same artifact, version 1798069412-e5f4; index-v2.html, slides-v2/, cut-slides-v2.py, picked-v2.jpg): 36 finished slides, 1.2 MB; stripes = Layer 2 of the .indd redrawn as SVG, two color buttons (page gray, with dark stripe #5E6661 chosen by Claude; his InDesign colors #758B8E / #486469). Also dropped by Claude: "Fandom is the answer" (2022 Capabilities), Franchise Factor cover (2023 badge), Fan Mode (source line Inside Fandom 2022). Small years still in: slide 14 "in 2024", slide 25 "in 2021" twice, slide 05 "2024" tiny; all three are in his own collage. [stated] Max then clarified: only big, prominent dates bother him, and only 2023 or earlier; small ones can stay; show him questionable slides and decide together. So slides 05, 14 and 25 stay, and Fan Mode (d2-03) can come back. Sent _scratch/fandom-slide-rows/questionable.jpg (A Fandom is the Answer, B Franchise Factor cover, C + D '2021 vs 2019' slides, E + F Product / Content Vision). [stated] DECIDED Max: InDesign blue-gray stripes, overlay colors toned back for less contrast; A, B, C, E, F in, D out (too close to C); one more review, mostly of the background, THEN build it into the Fandom page above the template collage. ROUND 3 BUILT (same artifact; index-v3.html, slides-v3/, cut-slides-v3.py, picked-v3.jpg): base #758B8E; Soft = dark #5F787C, light stripe white 20% (the .indd is #486469 and about 40%); Softer = #6A8185, white 10%. Fan Mode (d2-03) is back. Out to make room: Why Fandom?, How should you work with Fandom?, purchase funnel, And they're everywhere, An ideal partner, Gamers visit us. 36 slides, 1.2 MB. [stated] DECIDED Max: Softer; build it in.

**WRAP 2026-12-23 (Alex animations + stats/sourcing pair chat):** `12-22 v3 – Lighter Alex hero animation, phone version, stats and sourcing pair` PUSHED (de4992a; main matched origin/main, nothing uncommitted at wrap). CHECKED LIVE 2026-12-23 (session 34, built-in browser, www.maxspector.com/alex): 1440 loads anim-hero-v12 and plays; 390 loads anim-hero-mobile and plays; stats/sourcing pair touches side by side at 1440 and stacks at 390; no sideways scroll, no page errors. Not Safari, not a real phone. Live cache header on images and CSS is still 4 hours (max-age=14400). Only this note is unpushed (`12-23 v1 – Build log wrap`, log only). NEXT: "Website rebuild" → raise the reminder below first; check v3 live; then the open list (asset caching, unused old files).

**(CLOSED for 12d: live since session 38. 12c still needs Max's edits. Don't raise this reminder again.) REMINDER FOR MAX (2026-12-22): the two Alex scroll animations are PAUSED, not done.** [stated] Max paused them to work on other site items and asked to be reminded to come back. Where they stand: artifact "Alex scroll animations, round 12" (https://claude.ai/artifact/3MqYsRcJZLF3YHziwYRcNZ, version 1797910996-f62e). 12d / 12d mobile: line at one even speed with a slight ease, task list synced to it; Max had not yet confirmed the last timing. 12c: Max still owes edits. Then: where they go on the Alex page and the pinned page-scroll build. Bring this up at the start of each "Website rebuild" session until Max picks it back up.

**ALEX STATS + SOURCING PAIR (2026-12-22, separate chat):** [stated] Max: add two Figma frames (file 9duarVJ4gVHRkq0fpyX3kn, "Frame 2147214804" 16100:148 = stats phone over blurred office; "iPhone 16 & 17 Pro - 24" 16100:317 = recruiter at laptop with Alex cards; each 2010x2262) after the wall-art image and above the Alex lockups, side by side with no gap on desktop, stacked on phones. BUILT: assets/alex-ai/stats-office + sourcing-laptop (.jpg q84 / .avif q78, 1300x1463); alex-ai.yml grid-2 `class: pair`; styles.css `.cs-wide .cs-media .cs-grid.cs-grid-2.pair{column-gap:0}` (plain `.cs-grid-2.pair` lost to the side-by-side gutter rule; stacked phones keep the row gap). Measured: 1440 = 499-955 + 955-1412 (513.7 tall, same 913 width as the wall art), 1920 = 617 each, 390 = stacked 390x439, 16 apart; no sideways scroll. Max chose to build on top of the unpushed phone-hero work; full check run on both together: B C D F PASS; STOPs = phone hero (see session 33 notes) + this row (Alex @1440 +542 = row + gap; @390 +1139 = hero +229 + pair 910); sheets read. PUSHED (de4992a, one commit with the phone hero) `12-22 v3 – Lighter Alex hero animation, phone version, stats and sourcing pair`.

## START HERE (updated 2026-12-22, session 33 wrap)
**SESSION 33 WRAPPED 2026-12-22.** Pushed this session: `12-20 v1` … `12-21 v5` (Fandom core elements, type sheet, characters/icons, personas, social), `12-22 v1` (carousel slide + lazy carousel, phone images 1200x1500, React prod, video re-encodes), `12-22 v2` (Fandom designers trimmed: Dermot Jiang, Colleen Starr, Eric Neff out). UNPUSHED, full check passed (0 FAIL; STOPs explained below): `12-22 v3 – Lighter Alex hero animation, phone version`.
- Desktop hero = `assets/alex-ai/anim-hero-v12.html`, the alex.com/platform desktop file (https://alex-platform-hero-dt.netlify.app/) + our speed shim. Pixel-identical to v11 over 38 frames (0.5 s steps, Playwright fake clock). ~0.8 MB vs v11's 1.5 MB, no in-browser Babel. v11 file kept for rollback (point alex-ai.yml back at it).
- Phones (≤860 px) = `assets/alex-ai/anim-hero-mobile.html`, the alex.com mobile file (https://alex-platform-hero-mobile.netlify.app/) + shim, stage 1080x1210, ground #082900, speed 1.5 (46.7 s loop → ~31 s, same pace as desktop's 35.9 s at 1.2). Poster anim-hero-mobile-poster.jpg/.avif (frame at 1 s). [stated] Max: older mobile design on purpose; he plans to redesign it to match desktop.
- New yml keys on embeds: embed_phone, poster_phone, w_phone, h_phone, bg_phone, speed_phone (+ existing aspect_phone). build.py writes data-embed-phone/-w-phone/-h-phone; templates/case-study.html picks the file at load (matchMedia 860); styles.css swaps poster + ground. Backups in _to_delete/*.before-phone-embed.
- Check STOPs: all html restamped (styles.css changed); Alex @390 page +229 px (hero frame 208 → 437) so later screens shift. Probe: 1440 + 861 load v12, 860 + 390 load mobile, no errors.
- netlify hosts are blocked from both shells; Max saved the files via the built-in browser into `_scratch/alex-platform-hero-*.html`.
- Still open: longer browser caching for /assets and /fonts; old unused files (personas.jpg/.avif, old social files, fandom-brand.jpg, m-fandom-brand.jpg, v11 once v12 is confirmed live); Alex scroll animations (round 12) waiting on Max's review.

**Previous (2026-12-21, Alex animations):**
**ALEX ANIMATIONS (2026-12-21, separate chat from the Fandom work that day):** [stated] Max on 12d: running task text must start as soon as the dashed line starts next to Open role; be out of the way before the line approaches it, the last lines rising and fading at the same place as the others (no end fade); pauses after New hire and after the line straightens were too long. BUILT in the round 12 artifact (same artifact, new version 1797908122-4e0f; repo copy _scratch/alex-anim/round-12-index.html updated; edits in _scratch/alex-anim/edit-12d-timing.py, applied to the built page since build12.py needs the Nov 20 export): list starts at p 0.10 with the line, 40 lines + 12 extra steps so the last line exits at the top by p 0.48 (line reaches the column ~p 0.50); same on 12d mobile (exits by p 0.48). Holds cut to 30%: New hire to sweep 17% -> 6% of the scroll, straight line to fade 13% -> ~6%; heights 16035 -> 12984 (desktop), 15940 -> 12889 (mobile). Measured by running the page math in node (not yet looked at in a browser by Claude). [stated] Max then: text clears too early (line only at Validate); the line should be nearly at its end, crossing under the last line just after it clears → text end moved p 0.48 → 0.51 (last line gone ~0.505; line enters the column at x 913 ~p 0.517); line pace unchanged; artifact version 1797908500-5c6f. [stated] Max: better, not quite: last line still leaving while the line was at the top of the Validate climb → text end 0.522: last line fades during the final S-curve (op .66 at p .505, gone .514), line enters the column .518; version 1797908625-8532. [stated] Max: line should have a slight ease in and out but otherwise one consistent speed start to finish (was slow at the start; it eased to a stop at each stage), and it still arrived a bit late → REBUILT (artifact version 1797910996-f62e; script _scratch/alex-anim/edit-12d-even-line.py, run as `python3 edit-12d-even-line.py 0.518 0.555 0.06` against the 0.522 page): scroll pace even from 0 to New hire (KJ knots before p 0.57 removed); line drawn at constant speed from p 0.06 (right after Open role fades in) to 0.555 with a 12% ease at each end; stage dots, stage names (and mobile phase names) now fire when the line reaches them; task text starts with the line (0.06), last line gone 0.510, line enters the column 0.512. Total scroll unchanged. Waiting on Max's review; still open: 12c edits, list column fixed at x 913.

**Previous (session 31, Alex animations):**
**SESSION 31 WRAPPED 2026-12-20.** Site: everything through `12-19 v5` PUSHED (8088092); only this build-log note is unpushed (`12-20 v1 – Build log wrap`, log only, no site change). WORK THIS SESSION = Alex scroll animations for the Alex case study, still being refined (not on the site yet). Three private artifacts: 'Alex scroll animations, round 12' (THE CURRENT ONE: 12c, 12d, 12d mobile), 'Core value prop animations, Nov 20 export' (Max's newer export, source of record: 11c, 11f, 11g + mobile), 'Alex scroll animations, round 11' (older Nov 2 export). Source files: _scratch/alex-anim/round-12-index.html + build12.py (build12.py rebuilds round 12 from the Nov 20 export; it needs the export unpacked, which lives in Max's upload core-value-prop-v11.zip, not in the repo). Round-12 state: 12c = 11c + 11a dashed outlines; 12d / 12d mobile = 11f / 11f mobile C with one running task list, first section 40% less scroll (F=0.6), no stage labels/dots after the sweep. NEXT: "Website rebuild" → Max has more edits to 12c/12d (he'll bring them); open questions: amount of first-section cut (0.6), fixed desktop list column (x 913) vs 11f's per-phase positions. Later: placement on the Alex page (Max's call, no Figma frame yet) and a page-scroll (pinned) build in site style. Details: session 31 paragraph below.

**Previous (session 30):**
**SESSION 31 (2026-12-20):** [stated] Max wants two Alex scroll animations on the Alex case study, made in Claude in another account; he sent Core_value_prop_animations.zip (rounds 1-11 of 'Core value prop' .dc.html concepts, React + support.js from unpkg). [stated] Max picked 11d 'The detour' (dashed path winds Source→Validate, straightened under 'Alex handles it all', shrinks to the mark) and 11c 'The hours, side by side' (four cards Source/Assess/Coordinate/Validate, recruiter vs Alex hours, merge to the mark). Both already scroll-driven inside their own frame; Max leans toward page-scroll parallax. Zip is in Max's upload to this chat (not yet copied into the repo). Open: placement on the Alex page, build approach. [stated] Max 12-20: keep refining before the portfolio; new page with new versions of 11c and 11d; for 11c try 11a's dashed-line-to-filled treatment. BUILT round 12 (artifact 'Alex scroll animations, round 12'): 12c = 11c + 11a's dashed outline per card (traced in 4/4 dashes from the left edge, p a-0.05→a+0.005, fades a+0.025→a+0.045; card hidden until its fill starts), 12d = 11d unchanged. Source: _scratch/alex-anim/core-value-prop-v12.dc.html (needs support.js + _ds from the zip). Round 11 viewable as artifact 'Alex scroll animations, round 11'. [stated] Max 12-20: a second, NEWER export core-value-prop-v11.zip (files dated 2026-11-20, React vendored, no unpkg) holds Core value prop v11.html (11c, 11f, 11g, 11f mobile C, 11g mobile) and v11 archive.html (11a, 11b, 11d, 11e, 11f mobile A/B). Checked: its 11c and 11d match the Nov 2 copies (round 12 still valid); differences are in the 11e/11f code. Viewable as artifact 'Core value prop animations, Nov 20 export'. Treat this export as the source of record. [stated] Max 12-20: 12d follows 11f (Nov 20) + bring in the mobile version; tighten the first section (Open role → New hire): green task text = ONE long running list so New hire comes sooner in the scroll (same pace, less distance); in 'Alex handles it all' remove Source/Assess/Coordinate/Validate and their dots. BUILT round 12 v2 (same artifact): 12c unchanged, 12d from 11f, 12d mobile from 11f mobile C. All tasks in one continuous column (desktop x 913, mobile under the line with phase name beside); first section 40% less scroll (KJ remapped, F=0.6; desktop height 19547→16035, mobile 19452→15940); New hire at ~36% (desktop) / ~33% (mobile) of the scroll, was ~47%; stage labels removed after the sweep, phase dots fade as the sweep reaches them; Open role/New hire end dots kept. Source: _scratch/alex-anim/round-12-index.html (+ build12.py, run against the Nov 20 export).

**SESSION 30 (2026-12-19):** `12-19 v2 – Phone carousel 4:5` PUSHED (3c2e522, checked with git fetch). No 4:5 crops from Max yet. NAV LOGO BUG reproduced at 390 on the homepage: nav has no background, so on scroll-up the logo (24-83 x 20-79) sits on the "Alex AI" row title (24-139 x 26-79); same on any page since phone text now starts at 24. Mocked (not built): 1 = solid bar in the page color behind the nav while it shows; 2 = same color fading to clear. Seen: solid bar on Alex uses the page white, which clashes with beige art panels; fading bar lets a faint ghost of text show. [stated] Max 12-19: phone carousel controls + progress bar need a mobile-first design; with 4:5 there is room above/below; move label, controls, caption outside the image, or rework the image area, or tint the strips above/below so it reads as one component; mock options. Mocked (not built): A = label + bigger controls in a row above the image, bar full width at the image bottom, caption below, all on the page ground; B = same in a dark frame #0D110A; C = label above, caption + 9-segment progress + bigger controls inside the image bottom over a gradient. Mock sheets: _scratch/navlogo/Phone carousel options.png, Phone nav options.png. Waiting on Max to pick both. [stated] Max 12-19: carousel is A or C, leaning C if it works on all images; caption kind + title on ONE line; C keeps the solid desktop progress bar (not segments), length long vs short undecided. Mocked: "Carousel A vs C one line.png" (A, C long bar, C short bar) and "Carousel C on light slides.png" (C1 dark fade + Cream text vs C2 dark text/no fade on Coffee Cultures, Alex HQ, Fandom). Seen: with the stand-in center crops, C1 reads on all three; C2 fails on Coffee Cultures and Alex HQ (the bottom of those crops is dark), works on Fandom. Tone per slide must be re-judged on Max's real 4:5 crops. [stated] DECIDED Max 12-19: phone carousel = C with the long solid bar and C1 (dark fade, Cream text on every slide); kind + title on one line. Open: controls left vs right (mocked "Carousel C controls left.png": buttons at 24 left, bar from 174 to the right margin). [stated] DECIDED Max 12-19: nav logo overlap on phone scroll-up is fine as is; no change (closed). [stated] Max 12-19: controls on the LEFT, nudged so they line up with the caption text. BUILT (styles.css PHONE CAROUSEL block, phones only): label above the image at 24; caption one line at 24, 66 above the image bottom; back/play/forward at left 26.25 (back-arrow ink measured 23.75 vs caption ink 24.0 at 360 and 390), icons x1.33, 44-tall tap areas kept; long solid bar from 176.25 to the right margin; dark fade 200 tall on every slide, Cream text everywhere. Tags restamped. Full pre-push check vs 3c2e522: B C D F PASS; STOPs all expected (11 files: CSS block + ?v= tags + this log; home @390 +29 px from the label row; home-390 screens 1-3 differ = carousel + the shift below it); all 3 sheets read. 1440 unchanged (measured). NOTE for Max: on load the hero leaves 32 px of the carousel peeking; on phones that strip is now the FEATURED WORK label row, not the image. Pending push `12-19 v3 – Phone carousel controls under the caption`. v3 PUSHED (5340032). [stated] Max 12-19: hero down arrow unnecessary on phones → `.home .h-down{display:none}` under 861 (click handler left; element still in the page). [stated] Max 12-19: FEATURED WORK label Beige on phones, Cream looked wrong → var(--paper). Full check vs 5340032: B C D F PASS; STOPs expected (CSS 2 lines + ?v= tags; home @390 89 px shorter from the arrow; screens 1-3). Pending push `12-19 v4 – No down arrow on phones, Beige carousel label`. [stated] Max 12-19: mobile carousel frames in Figma ('Mobile Carousel (export 2x) 1-9', 860x1075, nodes 202:50/54/58/64/71/77/82/108/116), output at 2x. Exported 1720x2150 PNG via Figma MCP → assets/home/carousel/m-*.jpg (q84) + .avif (q78, Pillow). Matched to slides by picture, not frame number: 1 Unite + Ignite, 2 Coffee Cultures, 3 SoF, 4 Alex HQ, 5 Alex KEYNOTE (woman with phone; used for the Alex slide on phones, whose desktop image is the website laptop), 6 Verve, 7 CAW, 8 Fandom brand, 9 Fan Journey. index.html: two <source media="(max-width:860px)"> (avif + jpg) at the front of each slide's <picture>. Verified: at 390 all 9 slides load m-*.avif 1720x2150; at 1440 all 9 load the wide 2400x1349 files. Full check vs 5340032: B C D F PASS; STOPs expected (18 new files, index +10/-10, CSS + tags, home @390 -89, screens 1-3 = new slide 1 + shift); all sheets read. Pending push now `12-19 v4 – Phone carousel images, no down arrow, Beige label`. [stated] Max 12-19: frame 5 keynote was his mistake; he updated mobile frame 5 (202:71) and the desktop frame to the website-on-laptop image. Re-exported 202:71 at 2x → m-alex-website.jpg/.avif (1720x2150); index.html phone source swapped; m-alex-keynote.* moved to _to_delete. Full check re-run vs 5340032: same expected STOPs; slide 1 on phones now the laptop. Desktop already showed the laptop (no change). v4 PUSHED (ded2ba8). [stated] Max 12-19: FEATURED WORK back inside the image, Cream, with a top fade mirroring the bottom; he adjusted all 9 mobile frames in Figma. BUILT: .hc-top static zero-height holder; label absolute at 24/24, Cream; .slides::before 200 px fade rgba(13,17,10,.78)→clear at z 3 (above the active slide). All 9 frames re-exported at 2x and overwritten in place (same m-*.jpg/.avif names; all 9 differed from v4). Measured 360/390: label 24/24, caption 24, buttons 26.25 (ink at 24), no sideways scroll; 1440 unchanged. All 9 slides rendered at 390 (Phone carousel all slides.png). Full check vs ded2ba8: B C D F PASS; STOPs = 18 replaced images, CSS +4/-2, tags; home @390 29 px shorter (label row gone); screens 1-2. Note: same file names as v4, so a phone that loaded v4 may show the old crops until its cache expires (not measured). Pending push `12-19 v5 – Phone carousel label back on the image, updated crops`.

**Previous (session 29):**
**SESSION 29 WRAPPED 2026-12-19 (SESSION_LOG, SESSION_ENTRY, changelog, next_steps updated). `12-19 v1 – Phone margins: text at 24, images edge to edge` PUSHED (cfe4503; includes the phone row spacing). Unpushed: `12-19 v2 – Phone carousel 4:5`: [stated] DECIDED Max: phone carousel 4:5, built with the current images center-cropped (object-fit cover, 50% 50%) until his 4:5 crops arrive; label/controls/caption at 24 (styles.css end block `PHONE CAROUSEL`). Measured 360/390/600: label 24-175, buttons 193-247, bar 265-315, caption 24 above the bottom, no overlap, no sideways scroll; 861+ unchanged. Full check vs cfe4503: expected changes only (home @390 +268 px), all sheets read. When Max's crops come: add them as separate phone sources (<source media="(max-width:860px)">) per slide, keep the wide ones for desktop. NEXT: "Website rebuild" → Max's 4:5 crops, then the nav logo over the Alex AI title on phone scroll-up; Safari + real-phone check of the phone layout.** Details of the session follow. **SESSION 29 (2026-12-19):** main matched origin/main at start (only the 12-18 wrap note unpushed). [stated] DECIDED Max: homepage rows on phones 64 apart (was 128). Built: styles.css phone block `.home .hr:has(+ .hr){padding-bottom:32px} .home .hr + .hr{padding-top:32px}`; first row keeps 64 above, last keeps 64 below; tags restamped (`build.py --stamp`). Measured at 390: image to next label 64, a row's text to its image 32; 1440 unchanged (107 / 28 / 28 / 107). Full pre-push check: only STOPs are the expected ones (11 files, each +1/-1 = the CSS line + ?v= tags + this log; home @390 128 px shorter, screens 2-3 differ, sheets read); B, C, D, F pass. Not checked: Safari, real phones. Pending push (now with phone margins) `12-19 v1 – Phone margins: text at 24, images edge to edge`. NEXT: nav logo over the Alex AI title on phone scroll-up. ALSO session 29: [stated] Max: phone side margins (16) too tight; logo's 24 looks right. Mocked at 390 (not built): A = everything at 24 (override --wide to 100%-48px on .home/#featured/.cs-row/.cs-wide/.overlay), B = text at 24, images full bleed (--wide:100% + 24 padding on text blocks, carousel label/caption at 24). Waiting on Max's pick. [stated] Max: homepage carousel needs its own phone version, taller (square or portrait, maybe taller); reference koto.com's mobile carousel; Max can supply square/portrait crops. Not started. Seen in mock: on phones the carousel's FEATURED WORK label runs into the arrows/play. [stated] DECIDED Max: B. BUILT (phones, under 861): styles.css end block `PHONE MARGINS`: --wide:100% on .home/#featured/.cs-row/.cs-wide; 24 padding on hero, row text (.h-meta), .rail-head, .rail-statement, .rail-meta, About/404 text; carousel label + caption at 24; about.html photo edge to edge (max-width 384 removed). Measured at 390 on all 6 pages: every text line starts at 24 (only inline continuations elsewhere), images 0 to 390, no sideways scroll. Full check: only expected STOPs (phone pages taller from bigger images; homepage headline now wraps to 4 lines on phones), 1440 unchanged, B C D F pass, all 86 sheets read. Pending push with the row spacing as `12-19 v1 – Phone margins: text at 24, images edge to edge`. KOTO STUDY (built-in browser, 390x844, 2026-12-19): koto.com phone hero = one full-screen picture 390x845 (object-fit cover, the whole first screen), an animated reel (one file cycling purple illustration → light gradient → face close-up), headline "We're Koto / The Creative Company" over its bottom-left, small play button in the middle for the showreel (showreel videos are 390x488 = 4:5). No arrows, caption, label or progress bar. Their 'Our work' list below is NOT a carousel: stacked 358x269 (4:3) videos, title + one line under each, 16 margins. Waiting on Max: shape of our phone carousel (full screen vs 4:5 vs square).

**SESSION 28 (2026-12-18): everything through `12-16 v3 – Sharper State of Fandom image on Fandom page` (6d356e6) is PUSHED; main matched origin/main at session start. 12-16 v1-v3 CHECKED LIVE at www.maxspector.com (built-in browser, 1440):** live index.html and fandom-brand.html match the repo apart from Cloudflare's own additions (email link protection + Pages Analytics snippet); fandom-fan-journey-2, fandom-sof-keynote-2, pres-fan-journey-laptop-2 and sof-keynote-whats-next-2 all return 200 at the same byte size as the repo; the carousel steps through all 9 slides (SoF slide 7, Fan Journey slide 9, all 2400x1349); Fandom page shows the laptop (903x596) and What's next (903x612) at file proportions; carousel pause froze zoom and bar for 3 s at the same time (1959 to 1967 ms, one frame), play continued from there; 0 page errors. Not checked: Safari, phones. 12-16 details are in the log body (grep 2026-12-16). PRE-PUSH CHECK EXTENDED (same session): tools/check.py part D now also clicks the carousel: pause turns the button to Play, the slide holds 4.8 s while paused, Next steps one slide (caption follows), Previous steps one back (judged on its own), play resumes. New part F = links (was tools/check_links.py, now in _to_delete): every link on reachable pages goes to a real page or _redirects line, every #section exists on its target, no href="#", every _redirects target and #section exists; pages that _redirects sends away (case-study.html) are skipped. PROOF: a copy with the Next listener removed, a link to /alex.html#no-such-section and a _redirects line to a missing page FAILED in D (Next) and F (both); the real tree PASSED (36 behavior checks, 173 screens, 85 links, 27 redirect lines), full diff.txt read. README updated. `12-18 v1 – Pre-push check: carousel arrows and links in one command` PUSHED (fd411b5). Unpushed: `12-18 v2 – Build log wrap`. Phone row spacing: rendered at 390 for Max (now 128 from an image to the next row's label vs 28 with `.home .hr` 14/14 under 861); waiting on his call. **SESSION 28 WRAPPED 2026-12-18 (SESSION_LOG, SESSION_ENTRY, changelog, next_steps updated). NEXT: "Website rebuild" → Max's phone spacing call, then the nav logo over the Alex AI title on phone scroll-up.** Open list below still stands.

**SESSION 27b (2026-12-15): PRE-PUSH CHECK BUILT. [stated] DECIDED Max: build it now; the same full check runs before EVERY push, whatever changed.** Files: tools/check.py, tools/pack-check.sh, tools/README.md (how to run); `_redirects` gets `/tools/* / 302` so the scripts aren't public. Steps: `bash tools/pack-check.sh` on the Mac (6 s) → stage `_scratch/check/*` → `python3 tools/check.py <folder> --out <run> --wrangler <path>` in the cloud workspace (4 min) → read report.md, ALL of diff.txt, every diff sheet → Summary line with Checked / Not checked. Parts: A changed files, B rebuild matches, C page rules (scripts/styles per page vs before, rail.js on rail pages, current ?v= tags, every referenced file exists), D browser before AND after at 1440 + 390 (errors, failed files, sideways scroll, pinned page name, menu, carousel, carousel pill, 3 hover montages, 404, every _redirects line), E screenshots screen by screen (172 screens), motion off, videos on frame 1. PROOF: copy with rail.js removed (the v12 bug) FAILED in B, C, D and E; real tree passed with no false alarms. Speed fixed 22 → 4 min (wait for on-screen images to decode instead of slow scroll-through; before and after run side by side). Not covered: Safari (Playwright WebKit download blocked; cdn.playwright.dev not allowed), real phones, motion feel, Google Fonts (blocked in the workspace, fallback fonts in both copies), the live site. Pushed `12-15 v1` (6d0acf6, made in a parallel session) checked after the fact vs 2115698: passes; full diff read, every line explained. Overlap to sort out later: that session's tools/check_links.py (also checks #anchors and redirect targets, which check.py doesn't). Pushed in `12-15 v2` (7d57682). Still open for Max: save as standing rule (memory + ways_of_working.md)? global-instructions line (draft in chat 12-14)? Two sessions edited this repo at once on 12-15: risky. **SESSION 27b WRAPPED 2026-12-15 (SESSION_LOG, SESSION_ENTRY, changelog, next_steps updated). Unpushed: `12-15 v3 – Build log wrap`. NEXT: "Website rebuild" → push v3; run the full check (tools/README.md) before EVERY push from now on; then the open list.** `12-15 v2` (7d57682, pushed from the parallel session: Fan Journey carousel slide + Fandom laptop image, carousel arrows moved up beside play, plus the check) CHECKED AFTER PUSH vs 6d0acf6: rebuild, page rules, 31 behavior checks, 404 and redirects all pass; every STOP explained (slide-arrows.js removed on purpose with the old side arrows it colored; Fandom 630 px taller from the new image; homepage screens 0-1 show the new arrow cluster). Not checked: clicking the new back/forward arrows (no probe for them yet; add one).

**SESSION 26 (2026-12-13): v22 PUSHED (edd6447). v17-v22 CHECKED LIVE at www.maxspector.com (built-in browser, 1440):** Client Brands: Venus barrel venus-barrel-4 1826x1077 shown 903x533 (whole frame), CC + Venus asset sheets 903x667 at file proportions, CAW jars caw-jars-02 square 438x438, Kayu packaging kayu-packaging-2 with no presentation text, Brownie & Madam last, 0 broken images, 0 page errors. Homepage: Alex row cover alex-cover-2, Alex hover keynote/social/phone/Verify/tote; Fandom hover grid, Love of Fans, cosplay, Fandom 20 (GS video lives in fandom-brand/, its slot not checked); all 19 montage files 200; css/js carry ?v= tags; 0 errors. Still open: Safari check (Max), Post Inspector refresh (Max), open list. [stated] LOCKED Max 12-13, Unite + Ignite subhead: "Capital campaign for Congregation Beth Sholom, a 100-year-old San Francisco temple and community." (client-brands.yml + rebuild; page diff = that line only).

**SESSION 27 (2026-12-14), pending push `12-14 v1 – Full Brownie & Madam box, Unite + Ignite screen, new Coffee Cultures sign`:** [stated] Max: Brownie & Madam header box = the horizontal original (Linked Art/Project - Client Brand Highlights/Brownie & Madam/BM_02.jpg, 1920x1107) → v2/bm-box-2.jpg/.avif (1826x1053, uncropped); old square bm-box.* unused. [stated] Max: Unite + Ignite "Let us merge our lights" brochure spread replaced by the homepage carousel mockup (LED screen, cb-unite-ignite.jpg, his Figma crop) → v2/bs-unity-screen.jpg/.avif (1826x1026); bs-unity.* unused. [stated] Max: new Coffee Cultures sign photo (Coffee-Cultures-73_02.jpg; upload arrived 2576x1682, his original 5112x3337) replaces the square sign in the header → v2/cc-sign-2.jpg/.avif (1826x1192, uncropped, 913x596 at 1440); upload kept in _scratch/uploads; old cc-sign.* unused. Checked in Chrome: both 913 wide at 1440 at their own proportions (527 / 513 tall), 358 on phones, no sideways scroll, no page errors.

**12-14 v1 PUSHED (e3df7e4). Pending push `12-14 v2 – New Venus barrel photo`:** [stated] Max: new barrel photo VSP_logo_barrel_FB_02.jpg (upload 2576x1432, his original 3360x1868; copy in _scratch/uploads) replaces the barrel on the Client Brands page → v2/venus-barrel-5.jpg/.avif (1826x1015, uncropped, 913x508 at 1440) and in the homepage Client Brands hover → home/montage/cb-venus-2.jpg (1600x959, 93 px trimmed each side to fit 913:547, whole wordmark kept); index.html data-montage updated. Old venus-barrel-4.* and cb-venus.jpg unused. Checked in Chrome: page image at file proportions, 358 on phones, no sideways scroll; hover order cb-0, Verve, Venus (new), cb-3, cb-4; no page errors.

**Pending push `12-14 v3 – Verve mosaic hover crop, Open pill on carousel`:** [stated] Max: carousel gets the same Open pill as the rows → index.html: one `.hm-cursor.hc-cursor` span in .hc-slider; js/home-montage.js: second block (pill follows the pointer over a slide, hides over the play button, arrows, label and off the carousel; none on touch); styles.css: `.hc-live` slides cursor none, `.hc-on` shows the pill. Tags restamped on all pages. Checked in Chrome 1440: pill 74x28 centered on the pointer over slides, cursor none there; hidden with normal pointer over play and next arrow; row pills unchanged; no errors. Not checked in Safari. [stated] Max 12-14: carousel slide 1 (Alex website laptop) text back to light → data-cap/data-label removed: label, play button, caption Cream #F7F7F1, soft dark bottom gradient on (as on other Cream slides). Reverses the 12-13 Dark choice. Checked in Chrome. ALSO: [stated] Max: the Verve tile-floor image on Client Brands uses the homepage hover crop instead → v2/verve-mosaic-crop.jpg/.avif (copy of home/montage/cb-verve.jpg, 1600x959, aspect 1600/959; 913x547 at 1440). 1600 is ~1.75x the slot, a little under full retina; the original Verve_logo_mosaic_02.jpg (2785x1567) is not in the repo or in Case Study Files/Client Brands/Verve. Old verve-hero-mosaic.* unused. Checked in Chrome: 1440 and 390, no sideways scroll, no errors.

**12-14 v3 PUSHED (21264a2). Pending push `12-14 v4 – New Craftsman & Wolves header`:** [stated] Max: new CAW header image CAW_logo_hero_2026_01.jpg (2074x1383, olive-toned cafe with the monogram) replaces the square caw-logo → v2/caw-logo-2.jpg/.avif (1826x1218, uncropped; copy in _scratch/uploads); old caw-logo.* unused. [stated] Max: CAW egg/wordmark image (caw-hero-landscape) moved down one row, now after the jars + interior pair. [stated] Max: new homepage Fandom row image (Fandom_logos_2026__bg_01.png, 1920x1080, logo + "For the love of fans" on the brand pattern) → home/montage/fandom-cover-2.jpg/.avif (1761x1080, 80 px trimmed each side to fit the Fandom row slot 913:560; copy in _scratch/uploads); fandom-0.* unused. It is also the last frame of the Fandom hover (montage loops back to the row image).

**12-14 v4 PUSHED (8555741). Pending push `12-14 v5 – Fix: persistent page name on case studies`:** BUG (Max 12-14, reported from the live site): the page name in column 1 no longer stayed pinned past the first section, and it showed over the nav logo on scroll-up. CAUSE (Claude, session 23, 12-13 v12, commit 54fff35): build.py added js/rail.js to rail pages by an exact-string match on `<script src="/js/footer-dock.js" defer></script>`; stamp_assets() added `?v=` to that tag, the match failed silently, and rail.js dropped off alex, alex-ai, fandom-brand and client-brands (live since 12-13 ~7:30 pm). rail.js also runs the section-label fade, so that was off too. FIX: build.py matches the tag with or without `?v=` and now stops the build (assert) if rail.js is not inserted; rebuilt the 3 rail pages (+1 line each). Checked in Chrome at 1440 on all 3: name pinned through every section on the way down, hidden while the nav logo shows on scroll-up, back on scroll-down; no errors. RULE: build steps must not depend on exact script/link strings; anything inserted must be checked for.

**SESSION 26 WRAPPED 2026-12-14. FIRST PRIORITY NEXT SESSION (Max): a quality check and assurance plan for ALL work, likely for Max's global instructions (Claude drafts, Max pastes into Settings). Double-check the proposal below is the most efficient, reliable path before adopting. Then the website open list.** QUALITY PROCESS: v5 PUSHED (rail.js fix). Root cause of the v12 bug: Claude checked only what it meant to change; the commit diff showed rail.js deleted from 4 pages and nobody read it. Claude's proposed plan (Max to review, possibly in another model): checks scaled to what changed. (1) EVERY push: read the FULL diff, every file, any unexplained line stops the push; build fails loudly on any failed insert (one guard done in v5, rest to do); fast load check of every page and asset. (2) When shared code changes (styles.css, js/*, build.py, templates): behavior checks on every page (pinned name, menu, carousel + pill, hovers, footer, 404, redirects) + before/after screenshots vs the last push at 1440 and 390 with motion paused. (3) Every Summary line comes with Checked / Not checked. Same principle for ALL project work: compare whole before/after, make failures loud, state what was and wasn't checked. Open decisions for Max: build the check tooling? save as a standing rule (memory + ways_of_working.md)? Audit done 12-14: every page loads the same scripts/styles as before v12; all build.py exact-string inserts match except the `theme: dark` intro swap (used only by a deleted test page; dormant).

Read only this block at session start. Everything below is history: search it (grep) when a detail is needed, don't read it whole. Replace this block at every wrap.

**THE SITE IS LIVE at https://www.maxspector.com** (switched session 21, 2026-12-13). maxspector.com 301s to www (Cloudflare Redirect Rule "maxspector.com to www (301)", query string kept). work.maxspector.com stays as noindex staging. **Every push now goes straight to the live site.**

**Pushed:** everything through `12-13 v21 – Full Venus barrel and CAW jars, build log wrap` (cb3f5fc). Unpushed: `12-13 v22 – CAW jars back to square, Kayu packaging text removed` (Max 12-13: the full-frame jars looked worse; jars row restored to the v20 markup, caw-jars-02 square; caw-jars-03 moved to _to_delete. Kayu packaging sheet had presentation text "OPTION 1" and "KAYU PACKAGING DEVELOPMENT ROUND 3 / 07.15.14": cropped off → v2/kayu-packaging-2.jpg/.avif, 2400x1447, 55 px white above and below the art; old kayu-packaging.jpg unused). Pushes go straight to main and the live site.

**SESSION 25 (2026-12-13), WRAPPED.** v17 Alex row cover (montage/alex-cover-2). v18 Alex hover = keynote, social (alex-1), phone, Verify, tote (alex-keynote/-phone/-verify/-tote, cropped to 913:547 from repo originals; subway alex-2 and slide grid alex-3 out) + hover videos play a STEP-long snippet (home-montage.js hold() = STEP). v19 Fandom hover order: grid, Love of Fans, GS video, cosplay, Fandom 20. v20 CC + Venus core-asset sheets as `layout: full`, aspect 2200/1625 (band and bg/pad removed; Max's files carry the padding); Brownie & Madam last. **RULE (Max, stated sharply): NO square rule for header images; every image at its own proportions; mixed rows share one height (`wide: {cols: …fr …fr}`).** Claude had cited a stale 11-01 comment as a rule and cropped Max's wide barrel to a square; both fixed. Audit: all Client Brands slots match their files, except the CAW jars, which stay a square crop by Max's choice (full frame tried in v21, reverted v22). A crop Max already approved is his call; ask before changing approved art. Not confirmed as Max's framing (sources not in Dropbox Case Study Files): verve-glass-sq, bs-logo-sq, bs-history-sq. v17-v20 not yet checked live. NEXT: push v22, check v17-v22 live, Safari, then the open list.

**SESSION 24 (2026-12-13), WRAPPED. NEXT SESSION:** (1) Max refreshes the homepage in LinkedIn Post Inspector; (2) Safari check (refresh fix, row motions, AVIF, 404, new hovers); (3) the open list below. Fandom 20 original RECEIVED (no longer waiting). Session 24 details are in the SESSION 24 paragraph just below.

**Done session 21:** WordPress backed up (UpdraftPlus → Dropbox `WordPress backup 2026-12-13`, incl. db.gz); custom domains www + apex added to Pages project maxspector-site; redirect rule; checked live (apex→www with path+query, old /project/* redirects, 404, no noindex on real domain, /alex-ai noindex); Max checked email and LinkedIn card; homepage title "Max Spector — Designer · Builder". Old site = DreamHost, Boris's account (Max guest user); canceling it is Boris's call. UNDO for the switch: remove the 2 custom domains, A www and @ back to 173.236.247.115 (proxied), delete the redirect rule.

**SESSION 24 (2026-12-13): v12 PUSHED (863fbc9) and checked live at www.maxspector.com in the built-in browser:** every /css and /js link carries its ?v= tag; menu at 1440 = kinds x 499, titles x 653, 90px (About 54), matches the session 22 numbers; homepage carousel slide 1 = laptop mock; live assets/share/home.jpg is the same file as the repo (80,516 bytes); all 12 montage files return 200 (incl. both Fandom .mp4); Fandom row shows the character grid on hover with the Open pill; no page errors. Not timed live: the full montage sequence (built-in browser pauses drawing when the pane is hidden). Still to do: LinkedIn Post Inspector refresh for the new share image (Max). **ALSO session 24, pending push `12-13 v13 – New Fandom 20 art and Love of Fans video in hover`:** [stated Max 12-13] new Fandom 20 art (Max's upload, 2521x1681) → `assets/home/montage/fandom-20.jpg` (1826x1120 center crop, q84, 628 KB; halftone texture keeps it heavy, q72 only saves 26%); Max: it goes LAST in the Fandom montage. Max sent the For the Love of Fans tagline as a GIF (18.8 MB, 5.4 s, 33 fps, franchise list) and an MP4 (2.8 MB, 6 s, 15 fps, Amazon titles, has sound); they are different cuts, not two versions of one. Used the GIF, re-encoded to `assets/home/montage/fandom-love-of-fans.mp4` (H.264 CRF 26, 30 fps, no sound, 486 KB; looks the same as the GIF at full size), replacing `fandom-brand/motion-love-of-fans.mp4` in the hover only (case study unchanged). Order now: grid, cosplay, GS review video, Love of Fans video, Fandom 20, row image. Checked in Chrome at 1440: that order, both videos play through, loop restarts, no errors. fandom-20-years.jpg now unused. **v13 PUSHED (e6b220a). Session 24, pending push `12-13 v14 – New Coffee Cultures and Venus core assets`:** [stated Max 12-13] new core-asset sheets for Client Brands: Core_assets_CC_04 (badge-style secondary icon) and Core_assets_Venus_02 → `v2/cc-assets-2.jpg` / `v2/venus-assets-2.jpg` (+avif; 2200x1625 from 2600x1920; new names so old cached copies can't show). CC band ground changed #FFFFFF → #F7F7F1 to match the ground baked into Max's new file (Venus file's ground #EEF7F5 vs band #EEF7F6, left). Max's new files have wider margins, so the art reads about 15% smaller in the band than before. Checked in Chrome at 1440: both load as AVIF, no seams, no errors. Old cc-assets.* / venus-assets.* left, unused. **Same pending push (v14):** [stated Max 12-13] new Verve tile-floor photo (Verve_logo_mosaic_02.jpg; his upload arrived 2576x1449, original 2785x1567) replaces cb-1.jpg as the first Client Brands hover image → `assets/home/montage/cb-verve.jpg` (1600x959 center crop to the 913:547 slot, q84, 261 KB). cb-1.jpg left, unused. **Same pending push (v14):** [stated Max 12-13] Kayu subhead should talk about the brand, not the deliverables (no print/packaging; he plans to position the work more broadly). Claude draft v2 placed: "Woven straw, carved wood and shell, made by hand across Southeast Asia using techniques passed down for generations. Warm light, palm shade, and an easy kind of elegance." Facts checked on retailer pages (Anthropologie, Moda Operandi): California brand, founder Jamie Lim, artisans in the Philippines, Indonesia, Malaysia, Thailand, natural straw/wood/shell, traditional techniques. Max to review. **Then Max set the Kayu line himself (LOCKED):** "A California label built to keep Southeast Asian handcraft alive, with artisans paid a living wage. Natural materials, old techniques, and modern lines." **v14 PUSHED (ae901fb). Pending push `12-13 v15 – Venus barrel photo, Kayu line`:** [stated Max 12-13] new Venus barrel photo (VSP_logo_barrel_FB.jpg, 2048x1208) replaces the square barrel in the Venus split header → `v2/venus-barrel-2.jpg` (+avif, 1200x1200 crop centered on the logo) and cb-2.jpg (Venus bottles) in the Client Brands hover → `home/montage/cb-venus.jpg` (1600x959). Old files left, unused.

**SESSION 23 (2026-12-13), WRAPPED. Pending push, all in one commit: `12-13 v12 – Menu fixes, Fandom montage video, Alex website mock`.** Contents: cache tags on every /css and /js link (`stamp_assets()`, fixes new pages loading old styles after a push); phone menu lines up with the logo; Fandom row hover montage (Max's 5 picks incl. 2 videos, montage JS plays .mp4 through); montage faster (1.2 s per still); Alex website-on-laptop mock on the case study (billboard moved above the sales deck) and as carousel slide 1 with Dark text; homepage share card now the laptop image (Max: share card = carousel slide 1; he reorders the carousel to change it); menu-open logo and X hover Dark #25341B (checked on all 6 pages). **NEXT SESSION:** after Max pushes, re-check the homepage link preview in LinkedIn Post Inspector (new image) and look at the live menu + Fandom hover; **waiting on Max: a Fandom 20 original at least 1826 px wide** (library max is 1200x800) for `assets/home/montage/fandom-20-years.jpg`. Old unused files (fandom-1..5.jpg, alex-keynote.*) left in place.

**Session 23 (2026-12-13): v10 menu looked broken live (kind label and title run together, old sizes). Cause: Cloudflare sends /css and /js with `max-age=14400` (4 h) while pages are `max-age=0`, so browsers paired the new page with the OLD styles.css. Not a design bug: Figma 192:272 matches the code. FIX BUILT, pending push `12-13 v12 – Menu fix: new styles load right after a push`: build.py `stamp_assets()` adds `?v=<8-char hash>` to every /css and /js link in all root pages + templates on every build (`python3 build.py --stamp` after hand edits to CSS/JS). Checked: rebuild keeps tags; live server serves new CSS at the tagged address. ALSO in v12 [stated Max 12-13]: phone menu moved right to line up with the logo: `.overlay nav` padding-left = `clamp(24px,3.4vw,48px)` (same as `.nav-inner` on phones; was 16-28 depending on page). Measured at 375/393/700 on index, alex, about: logo and menu both at 24. ALSO in v12 [stated Max 12-13]: new Fandom row hover montage from Max's picks, order Claude's: character grid tiled twice (`home/montage/fandom-grid.jpg`, from vl-chars-pair.jpg) → NYCC cosplay (`fandom-cosplay.jpg`, from ev-nycc-13) → GameSpot review video (`fandom-brand/gs-review-anim.mp4`) → Fandom 20 (`fandom-20-years.jpg`, from ev-20-year) → For the Love of Fans video (`fandom-brand/motion-love-of-fans.mp4`) → row image. home-montage.js now plays .mp4 frames muted from the start and holds them until they end (stills still 1.8s). Old fandom-1..5.jpg now unused. Tested in Chrome: sequence and timing correct, loop restarts videos. ALSO in v12 [stated Max 12-13]: Alex website-on-laptop mock. Case study: `assets/alex-ai/website-homepage-mock.jpg` (+avif, 2400x1924, from Dropbox Case Study Files/Alex AI/Alex_website_homepage_mock_01.jpg 3919x3141) takes the subway billboard's place at the end of Identity & Design Language; billboard moved to Extended Design System, directly above the sales-deck grid. Homepage carousel slide 1: `assets/home/carousel/alex-website.jpg` (+avif, 2400x1349, from ..._16x9.jpg 5269x2963) replaces alex-keynote (old file left, unused); caption still Brand / Alex AI. Measured at 1440: both 913 wide, 28 gaps. Open for Max: carousel text color on this light frame (cream now; earlier light frames got Dark per his Figma); homepage share card still shows the keynote image. [stated Max 12-13] Dark text on the Alex website slide (data-cap + data-label dark). Hover montage faster: STEP 1800→1200 ms, entrance 1200→850 (videos still play through). fandom-cosplay.jpg remade from the photographer's original (Events & Experiences Work Samples/Fandom Party NYCC 2022/029-ROCKSTEADY…R5JR0206.jpg, 2048x1366) at 1826x1120. Fandom 20 art: largest copy in the library is 1200x800 (Linked Art/Project - Fandom Brand/Events/Fandom_20-year_02.jpg); waiting on Max for a larger original.**

**NEXT SESSION:** check v10 on the live site (built-in browser); Max reviews it live and in Safari; then the open list below. **Session 22 (2026-12-13), WRAPPED: new overlay menu BUILT from Figma 192:272, pending push `12-13 v10 – New menu, gentler wide hero, tighter rows` (also carries the hero and row-gap changes below).** Details in the session 22 entry below. Waiting on Max: review on the live site after the push; two questions (open-state + vs X; phone layout). Also still: recheck dash custom domains (both said "Verifying" right after setup though the site worked); consider a preview branch now that pushes go live.

**Open, in rough order:**
- Overlay menu (session 22): built, pending push and Max review. DECIDED Max: keep the X when open (Figma + was an oversight). Phone layout is Claude's (no Figma frame), Max to review live.
- Homepage hero on wide windows: DONE session 22 (option C), pending push with the menu.
- Phones: homepage rows keep the old spacing (ask Max if he wants 28 there too). On scroll-up the nav logo sits over the Alex AI row title (seen in Max's screenshot, not changed).
- Questions for Max: keep the soft dark bottom gradient on the Cream-caption slides (not in Figma)? Montage images and the Client Brands row image are stand-ins until Max picks them.
- Max to confirm in Safari: refresh fix, row motions, AVIF images, 404 page.
- Logo collections: larger layout needs the original logo files.
- LOW PRIORITY, don't lose ([stated] Max 12-23): update some of the mobile images in Presentation Design (Fandom page). Today the desktop panels just shrink (190-245 px tall at 390), so small slide text is unreadable. Needs taller phone frames from Max, as with the phone carousel; the FanDNA + pie panel would gain the most, then all-hands, Fan Journey, templates (pres-panel-*.jpg).
- Older: Alex cover bubble cut on phones; extra Next spacing on phones; footer bottom 42 vs Figma 53; phone credit placement; "How can Alex help?" animation.
Post-launch ideas: Project doc `claude/post-launch-ideas.md`.

**How to preview:** tar the repo (exclude .git, _scratch, _to_delete, _contact-sheets) into `_scratch/<task>/site.tgz`, stage it, extract in the cloud container, serve with `npx wrangler pages dev site --port 8788` (needed for 404, _redirects, _headers; curl with `--noproxy '*'`) and measure with Playwright + /usr/bin/google-chrome. New images: `_scratch/launch-fixes/enc.py` (local only), then rebuild; hand-built pages: `python3 build.py --avif index about`. Live checks: the built-in browser (the shells can't reach maxspector.com; use fetch() inside the page to read headers).
<!-- END START HERE -->

## 2026-12-13 (session 22) — New overlay menu (Figma 192:272)

- **Built from Max's frame** `odEzaPK4VKQPfLnkOLnCdc` node 192:272 (get_design_context read first). Coral ground (unchanged), logo and + cream (unchanged). Four rows, each one link: small caps kind (Playfair opsz 10 / wdth 103 / wght 650, 16px, 1.5 tracking, 130 wide) + 24 gap + title (Playfair Light, wght 300 / opsz 50 / wdth 87.5, 90px, .93). About row smaller: title wght 450 / opsz 40 / wdth 100, 54px, -0.81 tracking; kind tracking 1.2. Rows 66 apart (cap-trimmed), block centered top to bottom, left edge at column 5 of the wide grid (499 at 1440). Kinds: Case Study, Case Study, Collection, Information. Hover: whole row turns Cream (same rule as before). Open/close circle and row stagger unchanged.
- **Scaling:** titles clamp(40px, 6.25vw, 90px) (About 3.75vw, 24-54), row gap clamp(36px, 4.583vw, 66px); stays at 90 / 66 above 1440 and sits at column 5 of the 1920-capped grid. **Phones (860 and under), Claude's version, no Figma frame:** kind stacks 14 above the title, left at 16 (page text edge), titles 48 (About 32), rows 40 apart.
- **Files:** css/styles.css (overlay block replaced); content/site.yml (About gets `kind: Information`, `small: true`); build.py `menu_link()` writes the rows for generated pages, and next_up() skips `small` items so Client Brands' Next still points to Alex AI; index, about, 404 rows written with the same function (about.html keeps aria-current). Rebuilt alex-ai, fandom-brand, client-brands: each HTML diff is the 4 menu lines only.
- **Checked (Chrome, local server):** at 1440 on all six pages: kinds 498.7 / 234.6, 352, 469.4, 576.5; titles 652.7 / 213.5 (248.8 x 51.4), 330.9 (281.5), 448.3 (474.7), About 565.6 (131.1 x 30.8). Figma: 499 / 235, 352, 469, 576; 653 / 214 (249 x 51), 331 (282), 448 (475), 565 (132 x 31). All within 1px. Every title hit-tests to its link; hover Cream rgb(247,247,241); close clears menu-open. 1920: block at 658.7, same sizes. 1024: titles 64, block at 355. 390: rows at 16, Client Brands 253 wide, no sideways scroll. No page errors. Not checked in Safari.
- **Pre-existing, not changed:** logo 58.5 vs Figma 58; + center 1px right of Figma; Figma shows a + while open, the site rotates it to an X; hovering the X on the open menu turns it Coral Hover #8C8259 (low contrast on coral).
- **Homepage hero on wide windows (Max, same session):** the three-column text growing with the window looked odd on his Studio Display; he suggested the right margin grow instead. Claude rendered four versions at 1920 and 2560; **Max picked C.** styles.css wide-window block: `--u` now runs 1px at 1440 to 1.15px at 1920 (was 1.333), and `.h-hero-inner` is held to `913.33 * --u` wide, so the extra width becomes right margin. Nothing changes at 1440 and below. Checked in Chrome: headline 90 / 96.75 / 103.5 and column text 16 / 17.2 / 18.4 at 1440 / 1680 / 1920; right margin 28 / 120 / 211 (531 at 2560, where the 1920 grid is centered); the three columns break on the same words as at 1440 at every width; no sideways scroll, no page errors. Not checked in Safari.
- **Homepage rows 28 apart (Max, same session):** was 214 (107 + 107). `.home .hr:has(+ .hr){padding-bottom:14px}` and `.home .hr + .hr{padding-top:14px}`, desktop (861+) only; the first row keeps 107 above (carousel to first image still 217) and the last keeps 107 below (footer gap unchanged). Checked in Chrome at 1024, 1440, 1920: image to image 28 and 28; no page errors. Phones unchanged (rows stack there; image to next image 346). Seen in Max's screenshot, not changed: on scroll-up the nav logo sits over the Alex AI row title.

## 2026-12-13 (session 20) — 404 page; analytics choice

- **Decided (Max):** 404 = plain page from site parts (no Figma frame exists; checked page `New site design`); analytics = Cloudflare Web Analytics.
- **404.html** (hand-built, root): About's nav, menu, hero type and footer. Label "Page not found"; headline "This page doesn't exist, or it moved when the site was rebuilt." (Claude draft, Max to review); coral links Home, Alex AI, Fandom, Client Brands, About (Playfair Light 36, 28 on phones; hover Coral Hover). `noindex` meta, no share tags. All paths absolute so it works at any depth.
- **Fix for one-screen pages:** footer-dock.js docks the footer at once on a short page, which tucks the top nav (and its +) away. On the 404 only: top nav stays, footer logo and up arrow hidden (one logo on screen, nothing to scroll). Shared code unchanged.
- **Checked (wrangler pages dev + Playwright/Chrome):** /does-not-exist, /nope/x, /some/deep/path/x.html → status 404 with this page; /, /about 200; /project/* still 301 (so /project/anything goes home, not 404). Label and headline at 499,100 / 499,149 at 1440 and 16,100 / 16,149 at 390, same as About; logo 42,42 and + at top; menu opens; no sideways scroll; no page errors; no failed files. Not checked in Safari or on live staging.
- **Max, same session: keep the 404** (Claude's case: old WordPress addresses will hit the new site at the switch). **Copy replaced with Max's:** headline "Four / Oh / Four" (t-display, one word per line, no label above), then "This page could not be found." (Beige) and "Continue to the Homepage." (coral link to /), both Playfair Light 36 (28 on phones); then Max: "make this smaller" → About bio style, Playfair Light 20 at all widths, 20 apart (text 459, link 506 at 1440). The five-link list is gone. Phones: headline starts at 149 like About's (it touched the logo at 100). Checked: status 404; desktop headline 499,100, text 459, link 517; phone headline 16,149; one screen, no sideways scroll, no errors.
- **Analytics:** no code. Cloudflare docs: Workers & Pages → project → Metrics → Enable under Web Analytics; Cloudflare adds the snippet on the next deploy. Counts staging visits too (filter by hostname).

## 2026-12-13 (session 19, wrap) — Homepage share text, www

- **Decided (Max):** homepage meta description and share text = the hero line "Design with purpose & play, for the benefit of people & products." **www.maxspector.com is the main address** (Max's lean; Claude agreed: the old site and its search listings already use www, so the switch changes fewer addresses). build.py `SITE` set to www; rebuilt; index/about updated. No apex addresses left in the pages.

## 2026-12-13 (session 19, cont.) — Link previews and favicon

- **Decided (Max):** each page's share card uses its own cover; the homepage uses the first carousel slide (Alex keynote); favicon is the circle MAX monogram.
- **Files (assets/share/):** alex.jpg, fandom-brand.jpg, client-brands.jpg, home.jpg (1200x630 center crops of the covers / carousel slide 1, JPG q84, 103-241 KB; LinkedIn doesn't read AVIF); favicon.svg (copy of Max_logo_icon_01.svg, coral), favicon-32.png, apple-touch-icon.png (180, coral mark on Dark #25341B). About uses home.jpg (it has no cover). /alex-ai uses alex.jpg.
- **Markup:** build.py `share_tags()` + `{{SHARE}}` in templates/case-study.html after the description: favicon links, og:type/site_name/title/description/url/image (+ width, height, alt), twitter:card summary_large_image. Title and description come from each content file; `share:` / `share_alt:` keys in the yml. index.html and about.html got the same 13 lines once (hand-built). Diffs: 13 lines added per page, nothing else changed.
- **Host:** `SITE = 'https://maxspector.com'` in build.py. The old WordPress site uses www as its main address; decide apex vs www at the switch and change SITE if needed (one line, then rebuild + rerun on index/about). Share cards can't be tested until maxspector.com serves the new site; test then with LinkedIn's Post Inspector.
- **Open for Max:** the homepage meta description still says "Design across brand and product, for people and purpose." (older line, not the current hero); it is now also the share-card text.

## 2026-12-13 (session 19, cont.) — Drafted subheads, AVIF images

- **Subheads (Max: Claude drafts and places them, Max reviews later; on the open list).** State of Fandom, Kayu, Unite + Ignite. The yml lines carry `# Claude draft 2026-12-13, Max to review`.
- **AVIF.** 153 AVIF files (quality 60, Pillow) sit beside the JPGs and PNGs used on the homepage, About, Alex, Fandom and Client Brands, covers, phone covers and montage art included. The originals are untouched and stay as the fallback. 20 images that were wider than their largest use (2x the slot at a 1920 window, 3x on a 390 phone) are smaller in their AVIF (e.g. sof-slide-02 1440 to 1000). One (swag-set) is skipped: AVIF saved under 10%. Script: `_scratch/launch-fixes/enc.py` (local only). Before encoding, crops of a photo, a halftone graphic and a logo sheet were compared at full size: no visible difference at q50 or q60.
- **Markup.** build.py `avify()` wraps every /assets/ JPG or PNG `<img>` that has an .avif beside it in `<picture>` with the AVIF first, and adds `image-set()` after the plain `url()` on covers. Runs on every build; hand-built pages with `python3 build.py --avif index about`. styles.css: `picture{display:contents}`, so layout is unchanged.
- **Checked (Playwright + Chrome, old HTML vs new, 1440 and 390):** every image loads, all served as AVIF except SVGs, the webp laptop mockup and swag-set; every image box and every page height identical; no page errors; covers use image-set. Image bytes per page at 1440: homepage 3.39 → 1.40 MB, Alex 4.63 → 1.87, Fandom 10.31 → 4.74, Client Brands 12.51 → 5.73, About 0.11 → 0.05. Videos not included (they load only when played). Not checked in Safari or in a browser without AVIF.

## 2026-12-13 (session 19) — Launch fixes 1-3: search, old-site redirects, test pages

- **Search.** The `noindex, nofollow` meta tag is removed from templates/case-study.html and from index, about, alex, alex-ai, fandom-brand, client-brands (no rebuild; one line each). robots.txt now allows everything. New `_headers` sends `X-Robots-Tag: noindex` on work.maxspector.com, any *.pages.dev address and preview addresses, so staging stays out of search while maxspector.com and www will be indexable with no change at the switch. /alex-ai (the no-nav interview copy, duplicates /alex) sends noindex on every host.
- **Redirects** (`_redirects`, permanent 301): /project/fandom-brand → /fandom-brand; /project/fandom-family-brands → /fandom-brand#show-formats-and-sub-brands; /project/presentations → #presentation-design; /project/events → #events; /project/campaigns_and_content and /project/client-brands → /client-brands; each with and without the trailing slash; any other /project/* → home; /about/ → /about (/about itself is the new page). Old URL list taken from the live maxspector.com homepage links (which use www). File reordered so exact rules come before wildcard ones (Cloudflare's local server flagged the old order as slower).
- **Test pages removed** (deleted from the repo): home-reel-a..e, campaigns, fandom-full-width, fandom-rail. Redirects: /home-reel-* → home, /campaigns → /client-brands (fandom-full-width and fandom-rail already redirected). Nothing on the site linked to them. Kept: content/campaigns.yml, fandom-full-width.yml, fandom-rail.yml (not public; /content/* redirects home). Correction to the 12-13 launch findings: _layouts.html and _arrangements-preview.html were never public (they're in .gitignore, so never pushed); case-study.html already redirects home.
- **Checked live on staging after the push (built-in browser):** robots.txt is the new allow file; all 9 old/test addresses tried redirect to the right page; /project/events, /presentations and /fandom-family-brands each settle with their section at the top of the window; X-Robots-Tag noindex on /, /alex and /alex-ai at work.maxspector.com (/alex-ai shows "noindex, noindex" because two rules match; harmless); no robots meta tag left on the page.
- **Checked first** with Cloudflare's own local server (wrangler 4.173.1 `pages dev`): 26 redirect rules and 5 header rules parse; every redirect above returns 301 to the right address; /about, /, /fandom-brand, /client-brands, /robots.txt return 200; noindex header present for work.maxspector.com, maxspector-site.pages.dev, abc123.maxspector-site.pages.dev and /alex-ai; absent for maxspector.com and www. Not checked on the live staging site yet (this session's network can't reach it).

## 2026-12-13 — About closing line (Max)

- **Locked (Max):** "I work with teams that explore unusual ideas, work unsolvable problems, and make life better for humans." Replaces "If you're trying something that's never been done, working an unsolvable problem, or making someone's life better, let's talk." Max dropped the old line because the reader-addressed "If you're…, let's talk" shape is all over designers' LinkedIn profiles and reads as AI-written; he wants a first-person statement, without "my mission is" (the page already opens with "My purpose is").
- about.html only (`.ab-lead` above the footer); no other page carried the line. Checked: 2 lines at 1440 (was 3), 3 lines at 390, no sideways scroll, no page errors.


## 2026-12-01 (session 18) — Three new row motions, homepage footer gap

- **Row motions replaced (Max: iris, cut, wipe all "clunky," "too cute," "trying too hard").** New rule for the set: one direction, one easing family, no randomness, no pointer tricks, slower. All Web Animations in js/home-montage.js; the soft-edge masks and `@property --hm-r / --hm-p` are gone from styles.css.
  - **Settle (Alex row, `.hm-settle`):** fade in while easing 103% to 100%, 1.4s, cubic-bezier(.33,0,.2,1); next image every 2.8s.
  - **Dissolve (Fandom row, `.hm-dissolve`):** plain crossfade 1.2s, cubic-bezier(.45,0,.55,1); next image every 3.7s. No movement.
  - **Reveal (Client Brands row, `.hm-reveal`):** sharp edge left to right (clip-path inset), image drifts 24px left as it comes in, 1.1s, cubic-bezier(.65,0,.35,1); next image every 2.6s.
  - First image starts 300ms into the hover (was 180). Fandom montage trimmed to 4 images (fandom-5.jpg dropped from the list, file kept).
- **Checked (Chrome 1440):** settle opacity .07 → .64 → .96 → 1 at 450/800/1200ms, scale 1.028 → 1; dissolve opacity .05 → .53 → .99, no transform; reveal clip 97% → 50% → 0%, drift 23 → 12 → 0px. Older frames cleared after each entrance; all frames off after leaving. No page errors. Not checked in Safari.
- **Decided (Max, same session): settle on all three rows, cycling faster.** Dissolve and reveal code removed; rows are plain `.hm`. New image every 1.8s (was 2.8), entrance 1.2s (was 1.4). Checked in Chrome on all three rows: each image reaches opacity 1 / scale 1 before the next starts at 1.8s; no page errors.
- **Homepage footer gap (Max: about 100px too much).** Last row image to footer icons was 267 (row padding 107 + footer padding 160). New `.home .dock-foot{padding-top:60px}` (desktop only) makes it 167. Measured at 1440: image bottom 3946, icons 4113. Case-study pages unchanged (Alex 361, includes the Next line). Phones unchanged. No sideways scroll at 1440 or 390.


## 2026-12-01 (session 17, cont.) — Row motions round 2 (Max)

- **Iris (Alex):** soft edge (140px feathered radial mask instead of a hard clip) and the image fades up over the first half of the reveal; entrance 1.3s (was .9), each image holds 1.65s (was 1.15, Max: half a second longer).
- **Cut (Fandom):** slower: 1.3s per image (was 1.0), settle 1.2s (was .9).
- **Wipe (Client Brands):** soft-edged wipe (30% feathered linear mask) from a different direction each image, picked at random from 8 (sides and diagonals), never repeating or reversing the last one; 1.05s; holds 1.25s.
- Masks animate through registered CSS properties `--hm-r` / `--hm-p` (@property in styles.css, Web Animations in home-montage.js). Older frames are cleared only after the new one fully covers.
- **Checked (Chrome 1440):** mid-reveal iris mask radial with a soft edge, opacity ramps; wipe directions seen 225, 90, 315, 270, 0; screenshots mid-motion; no page errors. Not checked in Safari (it needs @property, Safari 16.4+).
- Pushed in the second `11-30 v3` commit (051146b).

## 2026-11-30 (session 17) — 11-30 v3: carousel from Max's frames, wide hero, row motions

- **Carousel rebuilt from Max's frames `Carousel 1`-`Carousel 8`** (beside 152:930; `Carousel 9` is an alternate Fandom frame, left out per Max). Each slide's art exported from Figma at 2x with his crops (Verve logotype included), saved 2400x1349 JPG q84 in assets/home/carousel/ (alex-keynote, cb-coffee-cultures, fandom-sof-keynote, cb-verve, alex-hq, cb-unite-ignite, fandom-brand, cb-craftsman-wolves). `alex-entry-wall.jpg` now unused. Captions are Max's, from the frames: Brand / Alex AI; Brand / Coffee Cultures; Research study / State of Fandom; Brand / Verve Coffee Roasters; Environment / Alex AI Headquarters; Campaign / Unite + Ignite; Brand / Fandom; Brand / Craftsman & Wolves. Order (Claude, per Max's brief): that list, alternating projects and dark/light. Carousel text Cream #F7F7F1 (label was Beige), except the dark-green captions Max set in Figma (next bullet).
- **Caption color per slide (Max: dark green as in Figma):** Coffee Cultures and Alex AI Headquarters captions are Dark #25341B (label stays Cream); Fandom label, play button and caption are Dark. Set by data-cap / data-label on the slide; the dark bottom gradient turns off on those three. Coffee Cultures also gets Max's Figma "Ellipse 8" (soft light glow behind the caption, #E8E5DD at 70%, blur 74). Checked colors on all five sampled slides and by screenshot.
- **Starts on screen:** the carousel now waits on slide 1, unzoomed, with the bar empty, until 60% of it is on screen; then it starts from slide 1 (push-in and bar). After that it holds whenever it is scrolled away, as before.
- **Row motions:** drift removed (Max: strict left-to-right not elegant). Alex row now `iris`: each image opens as a circle from wherever the pointer is (Web Animations clip-path, .9s), which also ties the reveal's direction to the visitor instead of an arbitrary edge. Cut slowed: 1s per image (was .55), settle .9s (was .5). Wipe unchanged.
- **Wide hero:** above 1440 the hero keeps its 1440 composition and scales with the window (--u = 1px at 1440 up to 1.333px at 1920: type, letter-spacing, gaps, padding, arrow). Past 1920 the grid stops at its cap and centers, so extra width becomes side margin.
- **Checked (Playwright + Chrome):** 1440 unchanged (label 162, headline 499,231 913x219 at 90px, carousel 28,868 1384x778). 1920: headline 120px, body 21.3px, carousel 1864x1048. 2560: same as 1920, centered (headline x 979, carousel x 348). 390 unchanged. Before scrolling: slide 1, bar held; after scrolling to it: runs, all 8 captions in order at 4s. Label and caption computed color rgb(247,247,241). Iris hover: circle clip from the pointer, one frame on after 1.5s. No page errors. Slides 2, 5, 7 and iris checked by screenshot. Not checked in Safari.

## 2026-11-30 — New homepage: carousel and hover rows (Figma 152:930)

- **Scroll snap removed (Max: too much resistance at the carousel).** The 11-23 window-filling slideshow block and its snap are gone from styles.css. The hero is now 100svh minus 32, so the top 32px of the carousel shows below it (the page visibly continues). Hero copy and 3-column Ex row from Figma (decided copy).
- **Carousel (node 152:941).** Full width, 1384:778. Five frames built from Max's Figma layers with his crops (assets/home/carousel/, 2400x1349, JPG q84). Order (Claude, for project and color mix, recruiter appeal first): Alex keynote, Coffee Cultures wall, State of Fandom keynote, Alex entry + wall art split, Unite + Ignite billboard. Featured work label + play/pause (plays on load, shows pause) + 50px progress bar top left at 28; arrows 14 in; caption bottom left (italic kind 16 + title 30, cream). 4s per slide; each slide slowly pushes in (scale 1 to 1.06 over 6.5s); the outgoing slide stays solid under the incoming fade. Holds while off screen or keyboard-focused. Soft bottom gradient added for caption contrast (not in Figma, Max to OK).
- **Rows.** One image each in cols 5-12 (913 wide at 1440; Alex 913x547, Fandom 913x560 per Figma, Client Brands 913x547). Hovering hides the cursor and shows the Open pill (Figma 152:1285) following the pointer; a montage plays (js/home-montage.js; images assets/home/montage/{alex,fandom,cb}-N.jpg, stand-ins). Three motions for Max to choose from: drift (Alex), cut (Fandom), wipe (Client Brands). Moving off fades back to the row image. No montage on touch or with reduced motion.
- **Measured at 1440 against Figma:** hero label 162 (Figma ~163); carousel 28,868 1384x778 (exact); label/button/bar/caption/arrows within about 1px; Alex row label 1863, title 1907 (1908), image 1863 913x547; Fandom row 2624. Advances every 4s when on screen; pause/play toggles; hover checked on all three rows. No page errors. Phone (390) checked by screenshot.
- Built in the cloud copy while Max's Mac was offline, then copied in; repo files verified byte-identical (md5) to the tested build.

## 2026-11-30 — Even logo spacing

- **Problem (Max).** On Client Brands, Trademarks & Monograms and Logotypes & Lockups showed bigger gaps between the logo sheets than between logos, side to side and row to row.
- **Cause and fix.** Each sheet (logos-1..6.jpg, 1200 square) is a 3x3 grid of 400px cells with every logo centered in its cell, so sheets line up evenly only when they touch. The page put its 28px gutter between them. Both blocks now have `gap: 0` in client-brands.yml.
- **Checked.** At 1440 sheets are 456.7 square and touch exactly (x 498.7 / 955.3; rows 15432 / 15888.7). At 390 they stack and touch (358 each). Desktop screenshot checked: even spacing.

## 2026-11-25 — New Verify laptop mockup

- **Swap (Max).** Verify animation now plays in Dropbox Case Study Files/Alex AI/Alex_Verify_video_mock_03.png (3498x2442) → `assets/alex-ai/verify-laptop-mock-03.webp` (2400x1675, 107 KB). Old `verify-laptop-mock.webp` left in place, unused.
- **Screen box** measured from the PNG's transparent area: outer bounds 455, 324, 2562 x 1620. The screen tapers slightly (2556 wide at the top, 2512 at the bottom, laptop shot at a slight angle); the animation fills the outer box and the mockup covers the angled edges, so there are no gaps and at most about 1% is hidden at each bottom corner.
- **Checked at 1440 and 390.** At 1440: mockup 913 x 638, screen 669 x 423, animation frame 669 x 446, so about 2.6% is cropped top and bottom (was 2% on the old mockup). Corners and notch checked zoomed in at 2x: no gaps. No page errors.

## 2026-11-25 — Refresh keeps your place

- **Problem (Max).** On a case study, after the cover arrow was clicked (or after arriving from a homepage slide), every refresh jumped to that section, even from the top of the page. Cause: the arrow linked to `#intro`, which stayed in the address, and the template's load script scrolled to whatever `#section` was in the address, overriding the browser's own restore.
- **Fix (templates/case-study.html, rebuilt alex-ai, alex-ai-share, fandom-brand, client-brands).** Arriving with a `#section` still lands on it after everything loads, then the `#section` is removed from the address (history.replaceState). The cover arrow scrolls to the intro without adding `#intro`. Tradeoff accepted: no copyable section links in the address bar.
- **Checked in Chrome at 1440 (Playwright).** Alex, Fandom and Client Brands: arrow click lands intro top at 0 with the address unchanged; refresh at 3000 returns to 3000; refresh at the top stays at the top. Fresh tab to /alex.html#brand-identity and #intro: section top at 0, address cleared, refresh at 5000 returns to 5000, back then forward returns to 5000. No page errors. Not checked in Safari; Max to confirm on staging.

## 2026-11-24 (evening) — Next spacing, Alex carousel, section rename

- **Next spacing (Max).** At 861px and up: 50 more above Next and 100 more below it (CSS `--next-top` 28 → 78, title-to-footer 134 → 234). Measured at 1440 on Alex, Fandom and Client Brands: art-to-title +50, title-to-footer-bottom 212 → 312 on all three. Phones (860 and under) left as they were.
- **Alex social carousel (Max).** The two square social cards (`social-recruiter.jpg`, `social-candidate.jpg`, now unused) are replaced by one full-width 16:9 image, `assets/alex-ai/social-carousel.jpg` (from Dropbox Case Study Files/Alex AI/Alex_social_carousel_01.jpg, 1920x1080, JPG q84, 200 KB). Source is 1920 wide, so no larger version exists. Measured at 1440: 913x514, same width and left edge as the type plate above it, 28 gap.
- **Verify animation in a laptop (Max).** The Verify product animation (`anim-verify-product.html`) now plays inside Max's laptop mockup (Dropbox Case Study Files/Alex AI/Alex_Verify_video_mock_02.png, transparent screen). Saved as `assets/alex-ai/verify-laptop-mock.webp` (2400 wide, 27 KB; the 951 KB PNG version is in _scratch). New `device:` option for embeds in build.py (img, size, screen box in the image's own pixels) plus `.cs-device` CSS: the animation sits under the mockup in the screen box, mockup on top. Screen box measured from the PNG's transparent area: 405, 335, 3037 x 1958 of 3833 x 3005. Measured at 1440: mockup 913 x 716 (same width as the row above), screen 724 x 467, animation loads and plays; corners and notch checked zoomed in, no gaps. The animation is cropped about 2% top and bottom to fill the screen (its shape is 1.50, the screen's is 1.55).
- **Order swap (Max, later).** The brand-art wall mockup now comes before the social carousel, which closes the section.
- **Hiring-sequence animation frame (Max, later).** Max saw a band above and below the resume cards on the Screen step. Cause: `anim-hero-v11.html` keeps its stage at a fixed 1440:767 shape and letterboxes inside anything taller; the frame was 16:10 (1440 x 900), so 67px bands of ground showed top and bottom. Measured standalone: at 1440x900 the stage is 1440x767 at y67; at 1440x700 it fills the height. Frame is now `aspect: 1440/767`, w 1440, h 767. Measured on the page at 1440: frame 913 x 486 (was 913 x 571), the stage fills the whole iframe (1440 x 767), so the cards run off the top and bottom.
- **New Alex cover (Max, at wrap).** Dropbox Case Study Files/Alex AI/Keynote_preso_mock_1-8.jpg (2815x1582) → `cover-keynote-8.jpg` (2400x1349, 327 KB). Phone cover `cover-keynote-8-mobile.jpg` (800x1193, same shape as the old one) cropped from x 1139-2200 of the original to keep her face, the phone, the bubble's left half and the speaker. Rendered at 1440 and 390: both load. On a 390 phone the window is narrower than the mobile art, so the bubble is cut at the right edge (same as before). Old cover-keynote-7 files left in place, unused.
- **Sharper carousel (Max, at wrap).** Max saved a 3840x2160 export over Alex_social_carousel_01.jpg; `social-carousel.jpg` is now 2400x1350 (same 16:9 shape, 280 KB), checked by eye.
- **Section 1 reorder (Max, later still).** Identity & Design Language now runs: hiring-sequence animation, social carousel, wall art mockup, lockup trio, colors, type sheet, subway billboard (billboard moved from second to last). Checked in the built alex.html.
- **Section rename (Max).** "Brand Identity" is now "Identity & Design Language". `id: brand-identity` kept in alex-ai.yml so the homepage slideshow link still lands. At 1440 the label now wraps to two lines.



A running record of the new hand-coded site. Newest entries at the top.

This file also lives in the repo at `docs/build-log.md`. Edit it there and
re-upload, rather than retyping it.

---

## 2026-10-25 (later) — Footer dock, Next links, Client Brands v2

**Footer (option A "Bookends", from the Site Footer Options canvas).** No rule. Logo bottom-left, Email • LinkedIn and © beside it, a back-to-top arrow bottom-right, mirroring the nav. `js/footer-dock.js`: at the bottom of the page the nav's own logo and + fly down into the footer slots (the + fades into the arrow). Scroll up about 85px and they fly back to the top. The footer's copies only show once the flying ones land, so there is one logo on screen. Measured at 1440 and 390 on 5 pages: the landed logo and arrow sit exactly mirrored to the top ones (logo 40px from the edge and bottom, arrow center under the +). With reduced motion it swaps instantly. Shared footer markup is `templates/footer.html` (`{{FOOTER}}`), and the homepage and About carry a copy.

**Next links (from option C).** Case studies and the collection end with "Next — Case Study / Collection" and a 90px link to the next menu item (Fandom → Client Brands → Alex AI). Set by `kind:` in site.yml (`{{NEXT}}` in the template). Not on the standalone Alex page.

**Bug fixed.** On alex.html (standalone, no menu button), the 10-25 dot fix had left `if(menuBtn)` in front of the function, which broke the page script. It's guarded now, with no script errors on any page.

**Client Brands v2 (Max).** The Pattison six-tile boards are dropped. Each project now opens on a full-width hero at the art's own shape, followed by four half-width tiles (square for CC, CAW, B&M; 5:4 for Verve and Venus; 4:5 catalog pages for Kayu; 3:4 brochure pages for Beth Sholom), with extra full-width pieces where the art is large and landscape. Art is in `assets/client-brands/v2`, cut by `_scratch/cb/make_cb2.py`. The old 16:9 tiles in assets/client-brands are now unused.

Not pushed.

---

## 2026-10-25 — About page, menu cleanup, nav at the edges

**About page** (`about.html`, hand-built like the homepage, dark ground). Built from the live maxspector.com/about, using the new type, colors and 12-column grid. The portrait is smaller (4 columns, 384px, was 570). Copy leads with a design-led-maker line, followed by Max's LinkedIn About copy (Alex, Fandom, agency/teaching, closer) and one new paragraph about building with AI. The four Highlights are rewritten around Design + Build, Agentic Workflows, Brand Systems, Leadership + Impact. In the lists, "Exhibitition" is fixed and the duplicate Verizon is removed. Photo: Linked Art/About/Max_2026_02.jpg → `assets/about/max-portrait.jpg` (800px).

**Menu.** Campaigns is removed from every menu (site.yml + index.html), and About now links to `/about.html`. The homepage Campaigns row is gone. `campaigns.html` still exists but nothing links to it.

**Nav.** The logo and + now sit at the window edges, 40px from the top, on every page (were inside the 1200 column on the homepage). The menu circle now opens from and closes onto the + button's measured center (`placeDot()` sets `--dot-x/--dot-y`). It was hard-coded before, which is why the dot landed in the wrong place. Measured on 4 pages at 1440 and 390: the circle center equals the button center, both at the top and after scrolling.

Not pushed.

---

## 2026-10-23 (later) — Client Brands page built

New page `client-brands.html`, from `content/client-brands.yml`, art in `assets/client-brands/`. Max chose the whole page first, using art that already exists, with six tiles per board everywhere.

- **Format.** One board per project in Nick Pattison's style: six 16:9 tiles, two across, 14px gap, project name and one line above. Measured at 1440: tiles 593×333.6, gaps 14 / 14.4. At 390: 168×94.5, still two across (`keep-row`). No sideways scroll at either width, all 54 images load, no script errors.
- **Tiles** are cut by `_scratch/cb/make_tiles.py` from Max's originals in Linked Art / Project - Client Brand Highlights (and assets/campaigns for Kayu and Beth Sholom), 1200×675, JPG q84. Each tile has a crop center you can adjust; rerun it for one project with `python3 _scratch/cb/make_tiles.py cc`.
- **Order and grounds** match the old site: Coffee Cultures (cream), Verve (#433C2A), Venus (white), Craftsman and Wolves (cream), Archetypes (#F14E23), Brownie & Madam (#32342A), Kayu (cream), Beth Sholom (cream), then the six client-logo sheets on white.
- **Copy.** The intro and the project one-liners are the old site's copy, carried over. Kayu, Beth Sholom and the logo section subheads are DRAFT.
- **Picks to confirm.** Left out: CC collage, Archetypes spreads B + C, Brownie & Madam box (BM_02) and the circle poster (BM_07). Added: the Verve mosaic, which was in the folder but never on the old site. Kayu catalog pages and both Beth Sholom pairs are shown two to a tile on a #EDEBE3 panel. GDS and CA Freemason (1 and 2 pieces) are not on the page.
- **Soft tiles** (small sources): CC wall (620px), CAW jars (643px), Venus aquavit (662px). These are the first ones to replace with new mockups.
- **Links.** The menu (site.yml + index.html) and the homepage Client Brands row now point to `/client-brands.html`. Campaigns is still live until Max says to retire it.

- **Revised same day (Max):** Archetypes in Branding removed. The logos are back to two sections, as on the old site: Trademarks & Monograms (sheets 1–2) after Verve, and Logotypes & Lockups (sheets 3–6) after Brownie & Madam. Measured at 1440, they start at 31% and 68% of the page height. The cover is now the Beth Sholom Unity spread (`cover-unity.jpg`, 2400×1350, from the 5400px original). The unused `arch-*` tiles are still in assets/client-brands.
- **2026-10-25 (Max):** Franchise Features removed from the Fandom page (9 sections, 48 images now). Its art stays in assets/fandom-brand, unused, and the section is still on the Campaigns page until that page is retired.
- **2026-10-25 (Max), later:** cover is now the Kayu "sun filtered" postcard (`cover-kayu.jpg`, from the 1200px Kayu_card_02, enlarged; Max will supply a larger file once the hero is settled). Repeats and low resolution are fine for now.
- **2026-10-25 (Max):** cover was briefly the Verve window shot (`cover-verve.jpg`). The only source is 1024px wide, so the cover is enlarged about 2.3x and reads soft on big screens; it needs a larger original. The same shot is also Verve tile 4.

Not committed or pushed.

---

## 2026-10-21 to 10-23 — Beth Sholom edits, site structure change, Client Brands format

**Beth Sholom (Campaigns page, not pushed).**
- Removed the Unite + Ignite / "A good deed" pair.
- Courtyard photo replaced with CBS-onsite-courtyard-1_02.jpg (`bs-courtyard.jpg`, 2400×1094, wider than the old 3:2).
- Cover now pairs with the brochure back cover, page 20 ("107 years and counting", `bs-back-cover.jpg`). Max asked for a new partner for the cover.
- New pair: brochure pages 04 + 05 (`bs-moments-left/right.jpg`, 1200×1600).
- Both pairs carry `class: keep-row`, a new CSS modifier (end of styles.css) that keeps a `grid-2` pair side by side on phones. Measured: 588×784 each at 1440, 163×217 each at 390.
- Section title is now "Unite + Ignite Capital Campaign"; Beth Sholom moves to the subhead (Max wants it de-emphasized, not hidden).
- Source: Dropbox Case Study Files/Campaigns/Beth Sholom (the PNG folder holds all 20 brochure pages).

**Site structure decided (Max, 2026-10-23).** Two case studies (Alex AI, Fandom) and one collection (Client Brands). The Campaigns page dissolves:
- State of Fandom and Franchise Features moved into the Fandom page (images copied to assets/fandom-brand). New order: Core, Styles, Motion, Social, **Franchise Features**, Sub-Brands, Presentation, **State of Fandom** (id `state-of-fandom`), GameSpot, Events. Franchise Features is provisional; Max may cut it if the page runs long.
- Kayu and Beth Sholom go to Client Brands. Beth Sholom gets reframed as a campaign brand.
- The Campaigns page, its menu link and its homepage row stay until Client Brands exists, so State of Fandom / Franchise Features currently appear twice.
- Watch: Presentation (#3A434B) and State of Fandom (#294148) are now back-to-back dark grounds. Check the transition once pushed.

**Client Brands format (decided).** Modeled on Nick Pattison's studio boards (Max's copy: Figma `0HBJ3Yy0XQfskEgRoSk60w`, page 0:1; each board is one flattened image, 800×694 for 2×3, 1200×694 for 3×3).
- Measured on the Gauge board: every tile is 16:9 (386×219), gutter about 9px on 800 wide, and a dark frame the same width as the gutter.
- Recipe per board: logo on brand color / mark in the world / product UI or site / system (palette, pattern) / physical mockup / detail or variation.
- On the site: one board per project at 1200 wide, 16:9 tiles of about 591×333, **14px gap** (Max agreed), project name plus one line above each board, two-up on phones.
- Still open: nine-tile boards for the two biggest projects (Coffee Cultures, Brownie & Madam Optical), or six everywhere.
- Inventory from the old site: Coffee Cultures 7, Archetypes 8, Brownie & Madam Optical 8, Venus 6, Craftsman and Wolves 6, Beth Sholom 8, Verve 5, Kayu 4+ (more on Campaigns), GDS 1, CA Freemason 2.

**Why.** Campaigns felt thin, and State of Fandom was the only reason for it. Max ruled out an "archive" page (it reads as old stuff). "Client Brands" files the work by who it was for, which says range.

---

## 2026-10-20 — Fandom: social update, GameSpot rework, Presentation edits

**Social Content.** Re-exported from Max's revised Figma frame (82:27077): new John Wick panel colors, Knives Out as a framed card on gold, and the bottom row now one gradient panel holding Andor, Sonic and Metascore (`social-stories-trio.jpg`, 1200×620). Bond unchanged. Measured against Figma: 640/560×700, 1200×675, 1200×620.

**GameSpot.**
- Palette + voice lists are one butted row: palette 742 wide, a cream "GameSpot is… / is not…" panel 458 wide, both 458 tall. The lists follow the brand guide's own design (Kanit Black heads, JetBrains Mono on yellow / dark highlight bars, red + and ≠). On phones the palette goes full width and the voice panel stays one piece, both lists side by side, scaled like an image.
- New product-style UI panel beside the homepage mock (`grid-2`, both 1584/1742): color tokens, type scale, button states, inputs/navigation, article card, on brand cream with dashed-purple component frames. Card thumbnails are crops from the homepage screenshot (`gs-ui-thumb-a/b/c.jpg`), a little soft. Homepage mock has a 1px white keyline.
- Gotcha: `cqw` used on the container element itself (padding, gap) resolves against the viewport, not the panel. Use % padding on `.cs-html`, cqw only on children. Also `.cs-img` inherits letter-spacing .16em and forces `img{height:100%}` and `border-radius:0!important`; override in the page CSS.

**Order and spacing.** Sub-Brands moved up to sit after Social. Removed the extra 96px above the NYCC pair in Events.

**Presentation Design.** Ground is Fandom Dark Gray #3A434B (Max's call). New template collage from Dropbox Case Study Files/Fandom/Presentation Design/Presentation_design_03a.png, transparent background filled with #3A434B (`pres-template-collage-v2.jpg`). Context Matters moved to the bottom. 96px space after the collage. The five slides below get rounded corners to match the collage slides (22px at 2400 = 11px at full width, `min(11px,.92vw)`).

All checked at 1440 and 390 (sizes measured, no sideways scroll). Max pushed through 10-20 v6.

---

## 2026-10-18 — Fandom polish, Figma rebuilds, Campaigns page

**Fandom.** Palette tiles show hex only, secondaries taller than tertiaries (rows 3fr/2fr). Rubik panel is now purple with yellow type, Space Grotesk yellow with purple; the panels and the palette butt together. Logo row is 3fr/2fr so the cream lockup panel lines up with the three primaries (measured 120–840 both). "Visual Language" renamed "Styles and Image Treatments". Motion Design on brand cream.

**From Max's Figma layouts.** Duotone grid and icon columns rebuilt in Figma as editable layers (79:2); Max recomposed them (82:16878, 82:13986) and the social section (82:27077). Each block exported at 2x and placed to match: personas first, then characters + icons as adjacent 600×640 blocks; social as John Wick panel (640) + Knives Out (560), Bond 1200×675, Andor (472) + stories panel (728), 48px between rows. Blocks stack on phones. Removed from social: Andor Empire, Tom Cruise, Eddie, Dumbledore, the separate Bond slides.

**Campaigns page** (`content/campaigns.yml` → `campaigns.html`, art in `assets/campaigns/`). Four sections: Congregation Beth Sholom (cream), State of Fandom (#294148, cards on #558895), Kayu (cream), Franchise Features (#151516; Skywalker on #C3E9E9, Harry Potter cards on #282821). Grounds read from the live old site. Desktop cover SoF_2026_hero_01; phone cover CC_cover_02_mobile shown whole on #23CCD1 via new `cover_mobile_fit: contain` / `cover_mobile_bg:`. `links_html` is now optional in the intro. Menu and homepage Campaigns row link to `/campaigns.html`. All copy is DRAFT.

Checked at 1440 and 390: all images load, no sideways scroll. All pushed (10-18 1–4).

---

## 2026-10-17 (late evening) — Fandom Build v3, from Max's review

Max reviewed Build v2 and the core problems were process, not taste: art was put on colors Claude picked instead of the ones it had on the old site, cutouts went in uncropped and unscaled, the presentation template collage was dropped and show title cards were added without asking, and the checks only proved images loaded. Two standing rules came out of it: art keeps the background it had on the old site, and American spelling everywhere.

Build v3 was made from the old maxspector.com Fandom and Events pages and Max's original files in Linked Art. Core Brand Elements now opens with the logo reveal on white, then the primary lockup large on cream beside a smaller stacked lockup on purple, a single composed palette block, and one wide Rubik panel over two short ones. Visual Language is on white and uses Max's original duotone grid and icon columns. Social is on purple black with the carousel sets edge to edge and air between groups. Presentation is on cornflower with the template collage back. GameSpot leads with the sizzle and the brand system, no logos. Sub-Brands only, on white, sized to equal visual weight, with Max's fixed French badge. Events uses the old SDCC sequence plus the new Events folder.

`build.py` blocks take `width:` and `space:` (in `content/README.md`). British spellings fixed across the repo. Checked at 1440 and 390: 50 images load, no sideways scroll, every section looked at as a layout. New GameSpot videos not playback-tested. Not pushed. Eight open questions at the end of `docs/fandom-recompose-plan.md`.

---

## 2026-10-17 (evening) — Fandom page rebuilt web-first

All twelve recompose questions settled with Max, the asset folder checked, then the page rebuilt from a new `content/fandom-brand.yml` (old long version kept in `docs/fandom-brand-v1-backup.yml`). Nine parts: logo reveal lead, Core Brand Elements, Visual Language, Motion Design, Social Content, Presentation Design, GameSpot, Show Formats & Sub-Brands, Events (SDCC 2023). 65 images, 5 silent videos.

Brand elements are live, not saved-out plates: SVG logos on color panels, the palette as HTML tiles, type panels set in Rubik / Space Grotesk / Space Mono, and the GameSpot is / is-not lists in Kanit + JetBrains Mono. Fonts are subset woff2 in `assets/fandom-brand/fonts`. `build.py` gained `bg` / `pad` / `align` on images, `html` items (`html_class`, `ink`) and a page-level `css` block; documented in `content/README.md`.

Verified at 1440 and 390: every image loads, no sideways scroll, all brand fonts load. Video playback not tested (test browser lacks H.264); all clips decode in ffmpeg. Not pushed. Details and the review list are in the "Build v2" section of `docs/fandom-recompose-plan.md`.

---

## 2026-10-17 (later) — Fandom page recompose: walkthrough done, assets gathering

Max walked through the live Fandom pages section by section to recompose the case study in a contemporary, web-first way (reference: kylebmacy.com/Addison-AI). Every keep/cut call, the open questions and the asset status are in `docs/fandom-recompose-plan.md`. Headlines: Core Platform and Office Branding cut; GameSpot, campaign logos, By the Numbers and the SDCC party (broadened to events) come in; brand elements get rebuilt live from SVGs, real fonts and HTML swatches.

Assets are collecting in Dropbox `Max Spector Website 2026 / Case Study Files / Fandom`. Claude pulled 50 files from the design archive into `_from-design-archive/` and downloaded the brand fonts (Rubik, Space Mono, Space Grotesk). Online-only Dropbox files can't be copied from Claude's side.

Also today: homepage rows relabelled **Case Study** (Alex, Fandom) and **Collection** (Client Brands, Campaigns placeholders); menus trimmed to Alex AI, Fandom, Client Brands, Campaigns, About; slideshow slides are now links with per-slide captions and smarter autoplay; every headed section gets a link address; Alex Coordinator/Verify heroes replaced (pushed as 10-17 V4).

---

## 2026-10-17 (later) — Slideshow links into pages and sections

Featured Work removed from both menus (Max: it is a homepage area, not a
destination). Menus now: Alex AI, Fandom, Client Brands, Campaigns, About.

The Featured Work slideshow exists to show work you wouldn't otherwise see from
the homepage, especially from the two collections, so each slide now links out
to a page or straight to a section of it.

- **Section addresses.** `build.py` gives every headed section an id from its
  heading (`#office-branding`, `#brand-in-the-world`). `id:` on a section pins
  it. Documented in `content/README.md`.
- **Link check.** Every build now checks each slide link in `index.html` and
  lists any that point at a missing page or section.
- **Landing.** Case-study pages re-jump to the section once everything has
  loaded, so media settling above can't push the target off. Measured: section
  top lands at 0, heading 72px down, nav tucked away, at 1440 and 390.
- **Slides are links** (`<a class="slide" href=… data-caption=…>`). The caption
  under the slideshow now changes per slide and ends with an arrow.
- **Autoplay** pauses while the pointer or keyboard focus is on the slideshow,
  stops for good once the arrows or dots are used, and is off for visitors with
  reduced motion turned on.

Three placeholder slides with DRAFT captions, linking nowhere yet. Needs from
Max: which images go in the slideshow and which project each belongs to.

---

## 2026-10-17 (later) — Case Studies and Collections

Max decided the four destinations split in two: **Case Studies** (Alex AI,
Fandom: a deep dive into one company) and **Collections** (client brands,
campaigns: separate projects shown together). The homepage row label carries
the split.

Homepage (`index.html`, still hand-built): Alex row now links to `/alex.html`
(was the blank template) and its leftover Fandom description is replaced with
a DRAFT placeholder; the Fandom row is retitled "Fandom" and links to
`/fandom-brand.html`. Two new rows labelled "Collection": Client Brands
(big image right) and Campaigns (big image left), with placeholder titles,
DRAFT descriptions and empty image boxes. Checked at 1440 and 390: all four
rows the same height on desktop, no overflow, no script errors. Not pushed;
Max will go live once all four pages are ready.

---

## 2026-10-17 (later) — Coordinator and Verify heroes replaced

Max's narrower `Coordinator - hero_02.png` and `Verify - hero_02.png`
(1888×1422) replace the pair at the bottom of Brand in the World. Saved over
`coordinator-hero.jpg` / `verify-hero.jpg` at 1200×904, JPG q84 (~135 KB each).
The pair's `aspect:` changed from 1200/762 to 1888/1422 so nothing crops.
Measured: 588×443 per image at 1440 (was 588×373), 350×264 at 390, no
horizontal overflow. Not pushed yet.

---

## 2026-10-17 — Alex page: new hero animation, new art, Verify overlays

All rebuilt and render-checked at 1440 and 390 (no overflow, no errors).
Everything except the new lead animation went live in Max's "10-17 V1/V2"
pushes. The animation swap is the only change still to push.

**Lead animation replaced.** The embed at the top is now Max's "Alex Hero
Animation _desktop embed_11" (platform hero v3: It used to take weeks →
Initiate → Screen → Interview → … → Coordinate), saved as
`anim-hero-v11.html` with the speed shim added so `speed: 1.2` still works.
Fully self-contained (no outside requests). New poster
`anim-hero-v11-poster.jpg` is the opening frame. The old
`anim-end-to-end.html` stays in assets, unused.

**Brand in the World, bottom of page.**
- Print one-sheet removed; the digital one-sheet now fills the column at its
  own 5:3 proportions, from Max's new 2700px export (`one-sheet-digital-2400.jpg`).
- Last image is now a side-by-side pair (`grid-2`): `coordinator-hero.jpg` and
  `verify-hero.jpg`, each 1200px wide, 588×373 on the page. From Max's PNGs in
  Dropbox `Max Spector Website 2026 / Case Study Files / Alex AI`.
- Unused now: `product-scheduling.jpg`, `one-sheet-digital.jpg`,
  `one-sheet-print.jpg`. Clear out in the compression pass.

**Verify overlay alternates in Figma.** Two redesigns of the Verify hero's
UI card sit on the "All files" page of the Alex portfolio-artwork file
(x 2395, y 4070): Alt A glass card, Alt B dark compact. Max's final
Verify hero (dark green card) is what went on the page.

**AVIF.** Supported by every current browser; ship with a `<picture>` JPEG
fallback. Plan stands: Max exports full-quality PNG/JPEG, Claude right-sizes
and converts once a page's layout is final.

---

## 2026-10-16 (later) — Site structure: four case studies

Max revised the August 30 plan. The site now has four case studies:

1. **Alex AI** — leads.
2. **Fandom** — renamed from "Fandom Brand". Absorbs the events work (SDCC,
   NYCC, Pyrkon, the anniversary, Community Connect) and GameSpot, each as
   its own clearly labelled section. Fandom now occupies one page, not
   three. GameSpot needs to be easy to find because Max's resume features it.
3. **Client brands** — name still open ("Brand work" was floated). GameSpot
   stays out of it: it was in-house Fandom work, not a client.
4. **New campaign case study** — one-off campaigns that each got their own
   visual world. Starting set: State of Fandom and Harry Potter (moved off the
   Fandom page), Kayu and Beth Sholom (lifted from the client gallery tail).
   Max is hunting for more Kayu and Beth Sholom material and other candidates.
   The title should say what the page proves, not just "Campaigns".

Still to settle: which client projects get their own pages, and the trim on
the Fandom page now that it gains events and GameSpot.

Also today: section subheads (`.cs-hsub`) are no longer italic and dropped
from 16px to 14px, site-wide.

---

## 2026-10-16 (later) — Alex palette: warning red removed

Max compared three layouts without warning red and chose B. The supporting
block is now three tiles across the top (Secondary gray, Secondary sage,
Accent green) over three full-width pastel strips (mint, tan, sage). Grid is
`cols: 1fr 1fr 1fr`, `rows: 47fr 17.67fr 17.67fr 17.67fr`, same 1200/786
frame. Checked at 1440 and 390: no overflow, every label fits, and the halves
still stack on a phone. Not committed yet.

---

## 2026-10-16 — Alex page: Verify animation, swag, palette in HTML

Edits to `content/alex-ai.yml` (page published at `/alex`), all rebuilt and
render-checked, none committed yet.

**Feature Animations.** The Verify product hero is in at full column width,
between the trio and cheat detection: `anim-verify-product.html` plus
`verify-product.mp4` (Max's newer optimized cut, audio track stripped, 1.9 MB).
The chat overlay is adapted from Max's alex.com homepage Verify module and
laid out to the four "Verify product hero" storyboards. All four stages were
checked in sequence using a temporary WebM copy, because the test browser can't
decode H.264. The workflow (cadences) animation now has the hairline frame.

**Brand in the World.** Subhead is now "How Alex shows up for candidates and
customers. Photography, office signage, swag, and sales materials." Order: the
three product photos, the lobby, the sales deck grid (`sales-deck-overview.jpg`,
from Sales - Presentations), the swag set (`swag-set.jpg`, from Swag), the
one-sheets, then scheduling.

**Palette is live HTML now.** The two palette images are replaced by a new
`swatches:` item type in `build.py`. Each swatch reuses the `.cs-labels`
corner-label type, so names and hex values match the identity plates exactly
(11px at a 20px inset; 10px at 12px on phones). Text goes light or dark by the
swatch's brightness. The two halves still stack on a phone. The old
`palette-main.jpg` / `palette-support.jpg` remain in assets, unused.

**Next session starts with:** a couple of palette options where warning red
goes away.

---

## 2026-10-16 — Flush layouts, and a background for every section

**Six new arrangements**, from Figma node 62:9. The pieces touch — no gutter
between them. Each comes at content width and full bleed:

| layout | content width (1200) | full bleed (1440) |
|---|---|---|
| `flush-pair` | 600 + 600 | 720 + 720 |
| `flush-wide-pair` | 1200×675, then 600 + 600 | 1440×810, then 720 + 720 |
| `flush-pair-wide` | 600 + 600, then 1200×675 | 720 + 720, then 1440×810 |

Add `-bleed` for the edge-to-edge version. Every number was measured against
the rendered page and matches the Figma file exactly. No horizontal overflow
at 1440 or 390; on a phone the two squares stack rather than squeezing.

**Backgrounds are now named per section.** `ground:` on a section takes
`white`, `cream`, `dark`, or any hex such as `"#1B2A3A"`. Type on a custom
color is set light or dark automatically by measuring the color's
brightness. The hex must be quoted or YAML reads the `#` as a comment.

**The convention, from Max.** On the existing maxspector.com every section of
a case study has a different background, and that carries over: three
categories — white, brand cream, or a color matching the case study. The
intro under the cover is always cream. The page itself is white, and each
section paints over it. A section with no `ground:` falls back to white, but
that is a fallback, not a choice — on a finished page every section names one.
The build now prints how many are still falling back.

**A stale assumption, corrected.** Claude asked Max to choose a default while
describing the cream/white alternation as current behavior. It wasn't: on
10-04 a CSS rule had been added forcing every light section white, with the
intro pinned to cream. The question was built on a picture twelve days out of
date. That 10-04 decision has been kept, but it is now decided in `build.py`
and written onto each section rather than forced in CSS — so a named ground
is never overridden. `grounds: alternate` at the top of a content file brings
the alternation back for that page; the layout catalog is set that way.

**Still to assign:** Fandom Brand has 9 of 11 sections with no ground, Alex
has 4 of 5. Those need Max's color choices before either page follows the
convention.

**Housekeeping:** a stale `.git/HEAD.lock` blocked a commit again. Claude
can't delete inside the repo, so it was renamed to
`.git/stale-head-lock-20261016` — safe for Max to delete.

---

## 2026-10-04 — Alex AI page, V1 for a job application

Max needed his recent Alex work in front of a hiring manager today, so the
Alex AI case study got a fast V1 built on the existing page. It's generated
from `content/alex-ai.yml`, and Max pushed it live the same day.

**What's on it.** The keynote stage mock is the cover; Max chose to keep the
full-bleed zoom so it matches the Fandom page. The intro copy is Max's own:
the statement, Roles & Responsibilities, and "Learn more at alex.com". There
were no other contributors, so the Team block was dropped. There are six
sections: Brand Identity, How Alex Works, Product in Motion (dark), Feature
Animations, Product Imagery, and Brand in the World. Each section subhead
still starts with "DRAFT —".

**Brand plates.** Five new plates: the primary lockup, the mark light-on-dark
and dark-on-light, the palette, and a DM Sans specimen. They're built from the
production SVGs in Core Assets and the nine palette colors read exactly from
Figma: #082900, #EEF2E1, #6B7F66, #B7C7A7, #D3E1C9, #DFD7C0, #BAD1C0, #009B58
and #C92626. The neutral 50–950 scale was not read, so it isn't on the page.
DM Sans was pulled out of the fonts embedded in the hero animation file.

**Animations.** Eight live HTML embeds: end-to-end hiring sequence, dark
product hero, live interviews, talent match, AI interviews, identity
verification, cheat detection, and interview everyone. Four MP4s were encoded
from the 4K exports: resume screens, verify, coordinator and fraud. Using the
MP4s avoids the unpkg dependency the HTML versions of those pieces have.

**Where the art came from.** Most pieces came from the Alex AI library at
`Dropbox/Spector Documents/Design archive/Alex AI` (Videos & Animations, Core
Assets, Brand Visual Style, Portfolio Files). Five exist only in Figma, and
Max exported those himself: the scheduling phone shot, the two square social
cards, and the two blurred-office logo frames. Claude resizes and compresses
everything on its end, so Max doesn't need to optimize exports first.

**Figma limit.** Max's Starter plan caps Figma MCP calls, and the cap was hit
mid-session. Prefer library sources over Figma pulls. (Max upgraded his plan
later the same day, so the cap no longer applies.)

**Commit blocked.** GitHub Desktop refused to commit because of two empty,
stale git lock files (`.git/index.lock` and `.git/HEAD.lock`) left over from
September 25. Deleting them cleared it.

**Verified** at 1440 and 390: no horizontal overflow, no broken images, no
console errors, all 8 embeds load. The MP4s can't be checked in the headless
browser (it has no H.264 decoder). They were encoded with the recipe the
Fandom page already uses.

---

## 2026-09-26 — Contact sheets for the animation library

Dropbox had more files than the first pass saw — 49 HTML animations in the
Alex AI folder, 39 of them distinct once identical copies are collapsed. Ten
had not finished syncing when I first looked: Proctor hero (desktop and
mobile), identity verification (desktop and mobile), Verify_animation_dt_03,
Resume Screens v3 and the M3 fit-bar version, Talent Match mobile, and the two
Alex AI Interviews files.

Every one of the 39 was run in a browser and photographed at 1.5, 7 and 15
seconds. Seven contact sheets, saved to **Alex AI / animation-contact-sheets**.

**A live gallery too.** `animation-gallery.html` sits in the Alex AI folder and
runs all 39 for real, in a labeled grid, loading each as you scroll to it. It
is built by `build-animation-gallery.py` beside it — re-run that any time
files are added and the gallery rebuilds itself. Verified it works opened
straight from the Finder, no server needed.

**The dependency split.** 22 are completely self-contained and can go into a
page today. 16 pull a script from unpkg.com, and the work network blocks that
host, so those render as a flat background color and nothing else — the gray
panels on the sheets. They are not broken; they just cannot draw without the
library. Before any of them can ship, that library has to be baked into the
file. The affected pieces are the four Accelerate Hiring ones (Engage
Instantly, Evaluate Fairly, Hire Faster in two versions), Resume Screens v2
and v3, Alex Workflows desktop, Verify_animation_dt_03, and both Alex AI
Interviews files.

**Two notes for picking.** `Alex Hero Animation _standalone_4.html` shows its
own playback controls along the bottom — fine on its own, wrong inside a page.
And `Agentic-Recruiting-Platform-Dark-V2.html` is not an animation at all; it
is the whole platform web page, and it reaches out to alex.com for assets.

---

## 2026-09-26 — The animation library

**What's already on the Mac.** 36 HTML animations in the Alex AI folder. 20 of
them are completely self-contained — no external files of any kind — which is
exactly what the `embed:` type wants. Those can go straight into pages. Seven
smaller ones pull a script from unpkg.com and fonts from Google, so they'd
need that inlined before they could be counted on.

Roughly what's there: several versions of the platform hero, Talent Match,
End to End Hiring, Interview Everyone, Candidate Blueprint, the Signal Cascade
fraud pieces, Alex Workflows, and the four "Accelerate Hiring" pieces
(Engage Instantly, Hire Faster, Evaluate Fairly). Most exist in two or three
versions, so each needs a look before picking one — the same trap as the
GameSpot folder.

**Pulling one down from Netlify.** Max's machine can't reach netlify.app — the
work network blocks it — so curl and wget are out from there. Claude's own
browser can reach it and read the actual source file, which is what matters:
a deployed page saved from the rendered screen is a snapshot that won't
animate again.

Saved this way, byte-for-byte: `alex-live-interviews.html` (7 KB) from
alex-built-for-industries.netlify.app, now in Alex AI / Videos & Animations.
A dark piece — four role cards cycling through interviewing and scored states
over a live counter, looping forever with no controls. It runs on the Alex
brand dark (#082900), so it would sit naturally as one of the dark chapter
breaks.

Its only outside dependency is DM Sans from Google Fonts.

**The rule of thumb.** Small self-contained pages pull down cleanly through
the browser. Anything large or built as a bundle should come from the original
export instead — the deployed build is the wrong thing to copy.

---

## 2026-09-25 — Live HTML animations

Animations exported as single HTML files now run directly on the page. No
video file, no quality loss, and roughly a twentieth of the weight — the Alex
hero animation is 1.5 MB as HTML against 29 MB as a .mov.

**How it works.** A new `embed:` field sits alongside `img:` and `video:` in a
content file, so an animation drops into any layout the template already
knows. The animation is authored at a fixed size (1440 × 900 for this one) and
the page scales it to whatever frame it is placed in. It loads only when you
scroll near it, and a still image stands in until it is ready. With reduced
motion turned on it never loads at all — the still is all you get.

**Where it went.** The Alex hiring sequence runs as a full-bleed section on
the Alex AI page rather than as the page hero. It is a 36-second, six-step
narrative with its own controls, so it needs to be a thing you arrive at, not
something playing behind the title.

**Two bugs found and fixed while verifying.** Image frames were missing
`position: relative`, so anything layered inside one was anchored to the page
instead of the frame. And a later background rule was overriding the
animation's own ground color. Both were pre-existing; neither had shown up
until an embed exercised them.

**Also.** A file name starting with `/` is now taken as a literal path, so one
page can borrow art from another page's folder. The layout catalog gained an
animation example, and the content README documents the new fields.

Verified at 1440 and 390: no horizontal overflow, no console errors, the
animation renders and plays, the still fades out on load, and reduced motion
suppresses it entirely.

---

## Where things stand

**Built**

- Content-first build system — YAML content files compile to static HTML
- Fandom case study — Build v3 2026-10-17 late evening from Max's review:
  8 sections, 50 images, 7 videos (not yet pushed)
- Alex AI page — V1 live 2026-10-04: Max's intro copy, brand plates, 8 live
  animations, 4 videos, product and campaign art
- Client Brands collection — v2 2026-10-25: 7 projects (hero + tiles) + two logo sections (not pushed)
- About page — built 2026-10-25 (not pushed)
- Footer dock + Next links — 2026-10-25 (not pushed)
- Campaigns collection — built 2026-10-18; DISSOLVING (2026-10-23): State of Fandom +
  Franchise Features now on Fandom, Kayu + Beth Sholom go to Client Brands
- Layout catalog — every arrangement on one page for reference, including
  the six flush layouts and a custom-color section
- Section grounds named per section: white, cream, brand dark, or any color
- Scroll motion, hover, and the coral dropdown nav

- 2026-10-25: Client Brands / Beth Sholom: four 3:4 brochure tiles replaced by two squares (Logo_gray_bg_square_01 left, History_moments_square_01 right) from Dropbox Case Study Files/Campaigns/Beth Sholom; added to make_cb2.py as bs-logo-sq / bs-history-sq. Not pushed.

- 2026-10-25: About: Highlights / Awards / Exhibitions / Clients headings changed from coral to beige (Max: coral reads as a link). Rule: coral is for clickable things only. Not pushed.

- 2026-10-25: Footer dock reworked (Max): the nav logo and + no longer fly down to the footer. Instead the footer's own logo and back-to-top arrow wait just below the window and rise into place (.35s) the moment you hit the page bottom, and drop away once you scroll back up 40px — the mirror of the nav sliding down from the top. Copyright line 11px -> 8px. js/footer-dock.js rewritten, CSS under FOOTER DOCK. Footer has overflow:clip so the hidden pieces don't add scroll length. Not pushed.

- 2026-10-25: Footer: top nav now stays hidden whenever the footer logo is showing (no double logo); footer text block vertically centered on the logo. About: Email/LinkedIn removed from under the closing line (footer carries them). About copy reworked with Max (intro, Alex+process merged, Fandom shortened, agency line, caption, hero aside). Not pushed.

- 2026-10-25: Footer type (Max picked after 3 rounds of previews): one line, Poppins Medium 12 'Email • LinkedIn' + '• © MAX SPECTOR 2026' in 8px caps, all in the page text color; Email/LinkedIn hover coral (deliberate footer exception). Phones (<=520) stack the copyright under the links. Arrow now centered on the logo row. About: Highlights section removed; 3-to-15 added back to the Fandom sentence. CSS only for the footer, so all pages match. Not pushed.

- 2026-10-25: Next link at end of case studies/collections: one row 'NEXT · Title · arrow' starting at column 5, equal 28px gaps (18 on phones), all three centered on one line; label is just 'Next'; title 72px (20% under .t-display). build.py next_up() + CSS. About: #connect section padding removed (lists->closing line 120, line->footer logo 200); 'Selected' added to the three list headings; bio gaps all 40. Not pushed.

- 2026-10-28/31 session (not pushed unless Max pushed after 10-28 v1):
  Fandom: Sub-Brands 3 across, Fandom 20 + Global Sales logos removed, Stars up / FanDNA down, logos capped at +15% vs the old 4-across size. GameSpot ground #002833. Character/icon pair and SoF 66%/74% pair now edge to edge (`flush-pair-bleed`) and butt the next section (new section option `flush_bottom: true`). State of Fandom rebuilt from State_of_Fandom_2025_1-2.pdf (slides in _scratch/sof/hi): slide 1 full, 2x2 of slides 2/4/5/11, What's Next hero (SoF_2026_hero_01), then the 66/74 pair; collage, sof-74 and sof-trends removed. Presentation Design moved above Sub-Brands.
  Footer (all pages incl. index/about): logo + up arrow take the footer text color, coral on hover; "Back to top" label beside the arrow in the Email/LinkedIn type.
  Client Brands: CC and Venus asset boards are full-bleed bands in the art's own bg color (new `band` class; art ~981px at 1440, full width on phones). CC hero = old site pattern (Linked Art/Client_brands_header_01). Verve hero = Shinjuku tile floor; espresso shot moved to a tile; window tile re-cut from a sharper file.
  Mockups (paused): three SoF keynote composites in Dropbox Case Study Files/Campaigns/State of Fandom (SoF_keynote_mockup_01/02_two-slides/03_16x9). Kyle Macy method researched: mostly paid template libraries (Mockup Maison codes in his file names), agency-made images, and Figma exports, not AI.


## 2026-10-31 (session 2) — Wide (Kyle Macy-style) test page

Measured kylebmacy.com/Addison-AI first: a fixed 28px side edge at every width,
32–36px between rows, no width cap; each two-block row is ONE image file with
the halves touching.

Decisions (Max): test on Fandom; stop growing at 1920px; splits flush (with
care so adjacent images don't get busy — Macy's mockups carry extra space).

Built `fandom-full-width.html` from `content/fandom-full-width.yml`, which `extends:`
fandom-brand.yml (new build.py feature) and sets `style: wide`. All copy and
art still come from fandom-brand.yml; rebuild both with
`python3 build.py fandom-brand fandom-full-width`. CSS is scoped to `.cs-wide` at the
end of styles.css; fandom-brand.html output is byte-identical.
- Image rows: window minus a 40px edge (the logo/+ inset; 20px on phones),
  capped at 1840 content / 1920 total. Rows 40px apart; `space: 0` butts kept.
  Splits flush. Old edge-to-edge blocks take the same edge.
- Headings and intro deliberately left on the 1200 grid for this first look.
- Verified by render: edges 40/40 at 1440 and 1920, 360/360 at 2560, 20/20 at
  390; every in-section row gap 40 (20 on phones); 0px horizontal overflow.
- Sharpness: at 1920 the photos are only 1.0–1.6x their display width, so they
  will look soft on Retina. Wide rows need ~3700px exports, halves ~1850px.

**Refinements (same day):** renamed to `fandom-full-width.html` (no reference
name in the URL). Image edge 28px (16 on phones) with rows 28 apart; logo, +
and footer moved in to 48px (24 on phones) so they sit inside the image edge.
Every section on white via new `grounds_all: white` (intro stays cream). Cover
inset by the same 28px on the sides and top. Verified by render at 1440, 1920,
2560 and 390: cover 28/28/28, image rows 28/28, logo and + at 48, all sections
white, 0px overflow.

**Dark test (same day):** fandom-full-width now sits entirely on the
homepage/About dark green (#25341B) with beige text: new `theme: dark` (drops
the cs-page class, turns the intro dark) plus `grounds_all: dark`. Verified by
render: body and every section #25341B, headings/intro/footer #CFC5AA, 0px
overflow. Also added `_redirects` rules sending /docs/*, /content/*,
/templates/*, /build.py and /case-study.html to the homepage so working files
aren't readable on the web (check after push).

**Back to white + gutters (same day):** fandom-full-width returned to white
sections and a full-frame cover. Side-by-side pieces now get the same 28px
gutter as the rows (16 on phones); blocks with their own `gap: 0` (lockups +
palette, type panels, John Wick/Knives Out, GameSpot palette + voice list) still
butt. New per-block `wide:` overrides and per-item `wide_aspect:` apply only on
`style: wide` pages, so fandom-brand.yml serves both. First use: Motion row is
a square flame-mark pattern beside the 16:9 By the Numbers video, same height.
Verified at 1440: 488x488 + 868x488, gutter 28; at 1920: 661 + 1175, both 661
tall; cover 0 to full width; all sections white; 0px overflow; fandom-brand.html
unchanged.

**Panels (same day):** new block option `panel: '#hex'` puts a row in a tinted
field padded 8% of its width on every side, with a tighter inner gutter
(clamp 12–28px); back-to-back panels join into one field. Used on the
full-width test only (via `wide:`), each in the color Max already chose for
that section: Presentation slides (2024/2025 + Reach Fans/Work Together, one
joined 2x2 panel) on #3A434B, State of Fandom slides on #294148, GameSpot
social cards on #002833. Verified at 1440 and 390: padding 111px (29 on
phones), gutter 23 (12), joined panel seamless, 0px overflow.

**(Old marker, superseded by START HERE at the top) Next session starts here**

**Session 13 (11-15): homepage design resumes.** Positioning v3 is not final, but the direction is agreed (Positioning work, 11-14/15): agentic work is the through-line; working label "designer and builder"; the design engine (never named publicly) is the lead proof; hands-on craft and art direction both stay visible. Max writes the hero line and the four Ex blocks from his three options in Design & Profession `positioning_v3_working_2026-11-15.md`; Claude critiques and gives word-level fixes only. Max's top priority: get the new site up (homepage content arrangement + design).
- Homepage mockups (static, 11-15) in `_scratch/home-mock/` (gitignored): A = short hero (label + headline) over a full-width reel, Ex row moved below the reel; B = text + Ex 2x2 in cols 1-4 beside the reel in cols 5-12 (913x514), whole first screen. Both: Alex keeps its full row; Fandom + Client Brands become two half-width rows (16:9 art, 44px titles). Reel shown as a still (Alex billboard). Nothing decided.
- Max rejected the layout mockups (B "cramped and useless"); layout design by Claude paused. Instead: REEL TEST on the current homepage, slideshow swapped for one looping video, everything else unchanged. Two test pages (not linked anywhere): `home-reel-a.html` = reel A, 17 stills, hard cuts 0.7-0.9s, 4.5% push-in (Verve-reel method), 13s; `home-reel-b.html` = reel B, stills + live clips (Alex coordinator / verify / resume-screen animations, Fandom anthem, GameSpot review, Verve reel), 1.1-1.6s holds, 21.4s. Both open on the Alex logo, then billboard and keynote; Alex first, then Fandom, then Client Brands. Files assets/home/reel-a.mp4 (5.3 MB) / reel-b.mp4 (6.5 MB) + posters, 1920x1080 30fps H.264 crf 22, silent. Script: `_scratch/home-mock/make-reels.py` (shot lists at the bottom). Verified headless at 1440: video plays, 1384x779 frame (same as the slideshow), 0 overflow, no script errors. Under the reel only the "Featured Work" label remains (no dots/caption/Fig.). Not pushed (summary `11-15 v1 – Homepage reel tests A and B`).
- Max asked for motion other than a straight zoom. Three more test pages, same Alex-first order, no zoom-ins: `home-reel-c.html` = DRIFT, each still slides slowly across the frame (direction rotates left, right, up, down), hard cuts, 16.4s; `home-reel-d.html` = PUSH, art holds still and each new shot pushes the last one out to the left (eased 0.4s), 21.3s; `home-reel-e.html` = SPLIT, full-frame shots alternate with 2-3 panel splits on the site's dark green with 28 gutters, panels cutting in left to right, 12.1s. Files assets/home/reel-c/d/e.mp4 (5.1 / 3.8 / 2.1 MB) + posters. Script `_scratch/home-mock/make-reels-2.py`. Not pushed (summary `11-15 v2 – Reel tests C, D, E`).
- Client Brands, Coffee Cultures: the flat pattern (v2/cc-hero-pattern.jpg, 16:9) replaced by Max's wall mockup v2/cc-wall-mock.jpg (Dropbox Case Study Files/Client Brands/Coffee Cultures/CC_wall_mock_2026_02.jpg, 2250x1500, re-saved q84, 786 KB), aspect 2250/1500, new alt. content/client-brands.yml -> build.py client-brands (build link check: all land). Measured: 913x609 at x 499 on 1440, 358x239 on 390, image loads, 0 overflow, no script errors. The flat pattern is still used by the homepage slide (cb-coffee-cultures.jpg) and reels A-E. Not pushed; ships in the same commit as reels C-E (summary `11-15 v2 – Reel tests C-E, Coffee Cultures wall mockup`).
- WRAPPED 11-15. Reel A and B pushed by Max (11-15 v1). C, D, E and the Coffee Cultures mockup are NOT pushed. Next "Website rebuild" session: Max pushes and reviews reels C-E on staging (home-reel-c/d/e.html) and picks a reel direction (or a mix); then decide whether the homepage slide/reels should use the new Coffee Cultures wall mockup. Positioning v3 is now written (`positioning.md` in Design & Profession, 11-15 afternoon session); per its changelog the homepage carries the Founding Designer / Head of Design variant. Hero line and Ex blocks: Max writes, Claude critiques. Layout design by Claude stays paused unless Max reopens it.

**Session 12 (11-14): homepage STRATEGY discussion. Nothing built, nothing to push except this log.** Homepage design is paused until positioning v3 is done (separate session, trigger "Positioning work"; handoff in the Design & Profession folder, `positioning_handoff_2026-11-14.md`).
- Homepage job (agreed direction): a tech/AI hiring manager understands what Max is, sees proof of quality, and clicks Alex AI within about a screen and a half.
- Max leaning, not final: Alex-led homepage with the full site kept (Alex clearly bigger than Fandom and Client Brands; today it is close to equal weight).
- Slideshow: Max counts impressions, not clicks. At 5s a slide, a 10-second look gets two images. Direction: replace it with a reel at Verve-reel pace. A smaller slideshow is out (reads as a fourth project row); the three-column layout didn't fix hierarchy either.
- Open when homepage work resumes: where the reel sits (Claude suggested hero level, opening on Alex shots, projects one level below; not agreed); reel as an edited video file vs. a coded sequence of stills and clips (pause on hover to show title + link). Slideshow size/placement and the right-arrow inset are moot if the reel replaces it.
- Two gaps Max agreed with: the first screen shows no work and the headline names no role; "Agentic Process" has nothing proving it. Both wait on positioning.
- When "Website rebuild" opens next: check whether positioning v3 exists before designing the hero or reel.

**Session 11 (11-10 to 11-12) wrapped.** Everything is pushed (through 11-12 v2). Done: Alex reorder + "Extended Design System"; new About headshot; Verve brand reel (Client Brands opener + homepage slide 4). Open: slideshow size/placement (Max testing in Figma play copy 110:1762; design of record is the other "Homepage (24px spacing)" frame) and right-arrow inset. Details: "ALEX REORDER", "ABOUT PORTRAIT", "VERVE REEL" at the end of this file.

**Session 10 (11-09 to 11-10) wrapped.** Pushed through 11-9 v1. NOT pushed: `11-10 v1 – Hero centered, arrow under Ex row`. Details: "SESSION 10" and "HERO v2" at the end of this file. Next: Max pushes and reviews; decide slideshow size (option A: cap the height so slide + caption fit one screen) and the right slide arrow inset (Figma 14 vs site 28).

**Session 9 (11-08 to 11-09) wrapped. Everything is pushed (through 6b58a50, 11-8 v16).**

**Final state after session 9**
- About rebuilt from Max's Figma 113:2575 (all tops match at 1440); new portrait export 1000px from Figma.
- Up arrow (pinned, scroll-up) only on pages taller than 4 screens and after 2 screens down (NN/g); footer arrow unchanged.
- Homepage: Client Brands row art (Coffee Cultures big; wolf / Brownie & Madam stacked, Alex 311/221 split); Client Brands description from the old site; slideshow now 8 slides (assets/home/slides), each linking to its section, titles/captions are Claude's wording; GameSpot slide is the review video (plays only while showing).
- Client Brands: Unite + Ignite family spread added (second to last).

**Next session: HOMEPAGE DISCUSSION FIRST (suggestions, not builds).** Max's notes (11-09):
1. Slideshow isn't working as hoped. Maybe too big: you can't see the slide and the caption/elements below it together. Or the image picks aren't strong yet.
2. Slideshow should auto-advance on a timer every few seconds. (Check the current autoplay code: it exists but stops for good once arrows/dots are used and pauses on hover/focus; confirm what Max is seeing.)
3. Prev/next arrows get lost on light slides; they should switch color for contrast.
4. Slide dots under Featured Work: hit area too small; lines look thin. Check against Figma 110:1762 (get_design_context on the dots) before proposing.
5. Whole-row hover/click on the case study / collection rows feels awkward, since the rows fill most of the screen.
Claude brings options with pros/cons for each; Max decides before anything is built.

Still open from before: Alex row description (DRAFT); sharper Verve (1152) and Verify (1200) slide exports; Unite + Ignite family spread is 1500 wide; delete retired files once delete permission is given.


**Session 8 (11-07 to 11-08) wrapped.** Max pushed through 11-8 v9 during the session (check GitHub Desktop); homepage v3 is the last change and is NOT pushed (summary: `11-8 v10 – Homepage v3 from Figma`).

**Final state after session 8**
- Rail layout (`layout: rail`) on Fandom, Alex AI and Client Brands. Page name (78 wide at 1440) shows once, then pinned at the top (js/rail.js), hidden on scroll-up; labels fade over the last 400px of a section; description + page name 120% line height; intro title capped at cols 1-3. /fandom-rail -> /fandom-brand.
- Footer everywhere (Figma 110:2001): logo / EMAIL / LINKEDIN, NEXT · title · arrow from col 5, up arrow (no label) pinned 42 from the right, shown on scroll-up (js/nav-up.js) and at the bottom. Nav logo and + 42/42 on desktop.
- Alex AI: normal nav/menu/footer/Next.
- Fandom: 2026 hero art; screen-height cover with even 28 border; phone cover never crops past the art's own edge (`cover_mobile_fit: width`); cover arrow auto light/dark (js/cover-arrow.js).
- HOMEPAGE v3 (Figma 110:1762), body.home, CSS "HOMEPAGE v3": hero from col 5 (eyebrow/Ex labels Playfair 650 16 caps, Ex keys italic 14), coral down arrow; slideshow full width with label + dots (cols 1-4), italic slide title + caption (cols 5-9), Fig. counter right (data-title / data-caption on each slide); rows: label, 60px Light title (beige, coral on row hover), description in cols 1-3; square cols 5-9 + two stacked cols 10-12 (Alex 311/221, others 1:1); 100 above/below. Row art exported from Figma into assets/home (Alex, Fandom). Coral Hover #8C8259 (logo, +, down arrow on dark pages). Measured at 1440 within 1px of Figma.

**Next**
1. Max pushes 11-8 v10 and reviews the homepage and the rail pages live.
2. From Max: Client Brands row art, Alex + Client Brands row descriptions (DRAFT now), slideshow slides with titles/captions.
3. About page pass (nav/footer done; layout not yet matched to the new system).
4. Delete retired files (fandom-rail*, fandom-full-width*, campaigns*, unused images) once Max grants delete permission.
5. Older: sharper exports for full-width rows, compression pass.


**Session 7 (11-03 to 11-07) wrapped.** The test page is pushed (063cc52, 11-7 v1). NOT pushed: Max's spacing adjustments (sticky 28, intro +60, 200 between sections) = 11-7 v2. Max pushes, then scrolls /fandom-rail.html on staging.

**RAIL WIDTHS (Max 11-08, Figma at 1440):** page name box = column 1 minus 12 (78 at 1440), in-flow and fixed; big intro title capped at columns 1-3 (325 at 1440), leaving a column and two gutters before the statement at column 5. Also fixed a stray `}` left in styles.css by the nav/footer move that was silently dropping the rules after it. Measured at 1440: title 325, statement 499, page name 78 (Client Brands on 2 lines), label 146; nav/footer checks on all 5 pages unchanged. Not pushed.

**FIX (Max 11-08):** the fixed page-name copy had no width, so "Client Brands" went to one line and crowded the label once it stuck. It now takes column 1's width. Measured: in-flow and fixed match (1440: 90 wide, 2 lines; 1100: 68 wide; 1920: column is 130 so it fits one line both ways). Not pushed.

**ALEX NAV (Max 11-08):** `nav: standalone` removed from alex-ai.yml. alex.html now has the full menu (+ at 42/42), the logo links home (top and footer), and the footer shows Next · Fandom. Menu checked: opens, links to Alex AI, Fandom, Client Brands, About; no script errors. Not pushed.

**RAIL ROLLOUT (Max 11-08): the rail is the site layout.** `layout: rail` set on fandom-brand.yml, alex-ai.yml and client-brands.yml (Fandom, Alex AI, Client Brands). /fandom-rail now 301s to /fandom-brand (files left in place). UP label removed, arrow only (all pages). Nav + footer chrome made global (CSS "NAV + FOOTER, every page"): desktop logo and + at 42 from sides and top, footer 42 sides and bottom, UP pinned 42 from the right and shown only while scrolling up (new js/nav-up.js sets body.nav-up; included on the template, index and about) and at the page bottom. Phones keep 24 edges and the regular footer dock. Measured at 1440 on all 5 pages: logo 42/42, + 42/42, UP 42 right / 62 bottom on scroll-up, hidden on scroll-down, footer logo 42/42; 0 overflow; no script errors. Alex's `lead:` animation now sits in the right 8 columns like everything else. Not pushed.

**UP FIX (Max 11-08):** pinned UP was peeking in all the time (its hide offset was too small for a fixed button). Now fully below the window except while scrolling up (with the nav) and at the page bottom. Light/dark switch removed: always text color, coral hover. Measured: off-screen on load and scrolling down, in at 42/62 on scroll-up and at the bottom. Not pushed.

**PERSISTENT PAGE NAME (Max 11-08):** the page name is written only in the first section head. Once it reaches the sticky stop (28), js/rail.js hands it to a fixed copy (.rail-page-fixed) that stays in column 1 while later labels swap, and is pushed off by the end of the last section (at 1440 the last section still fills the screen at page bottom, so it stays to the end). Hides while the nav shows (scrolling up), back on scroll-down. Scrolling back above the first section returns it to the first head. Phones: hidden. Measured: fixed at x 28, y 28 through the page; no script errors. Not pushed.

**UP BUTTON (Max 11-08):** up arrow shortened to 18 tall (Figma 110:1972), all pages. Rail pages (desktop): UP is pinned 42 from the right at the footer's own spot (centered on the footer logo row; footer bottom padding now 42 per Figma) and rises in whenever the nav shows (scrolling up) as well as at the page bottom, so it never jumps when it docks. js/rail.js reads what's behind it (image/video pixels or a panel's color) and turns UP + arrow white over dark content (.on-dark); coral hover kept. Measured at 1440: 42 from right, center 829 vs footer logo 829, white over the dark gray and purple panels, dark over white. Line height 120% on the section page name and description (Max set it in Figma 11-08) confirmed. Not pushed.

**RAIL HEADS v2 (Max 11-08, Figma 111:2012):** section heads now carry the page name (Playfair Light Italic 20/1.2, -0.5px) in column 1, label + description (263 wide, description line height 1.2) from column 2. The 108px shift is gone; instead js/rail.js puts .rail-nav-up on the body while the nav shows (scrolling up) and the page name fades out (0.3s), back on scroll-down. Fade-off of the whole head unchanged. Page name comes from the intro title. Phones hide it. Rail pages only: logo and + at 42 from the sides and top (Figma 110:592), footer side edges 42. Measured at 1440: logo 42,42; + 1383,42 (file 1382); page name x 28, label x 146 (file 146), art 499; footer logo x 42. Long labels (e.g. Styles and Image Treatments) wrap to two lines at 263. Not pushed.

**COVER ARROW + PHONE CROP (Max 11-08):** js/cover-arrow.js (all case-study pages) reads the cover pixels behind the down arrow at the current crop and adds `.on-light` (arrow turns #545E3D) on light art; rechecks on resize/scroll. Fandom: dark arrow; Alex and Client Brands keep the light arrow. New `cover_mobile_fit: width` (set on Fandom): on tall screens the cover takes the phone art's own shape (1440:2560), capped at one screen, so the sides never crop past the designed edge. Measured: 390x844 rail cover 358x636 (whole width of the art), 768x1024 crops top/bottom only. Desktop unchanged. Not pushed.

**FANDOM HERO (Max 11-07):** new cover from Case Study Files/Fandom/Hero: Fandom_brand_hero_2026_DT_01 (3840 sq -> cover-2026.jpg, 2880, q88) and _mobile_01 (1440x2560 -> cover-2026-mobile.jpg, via `cover_mobile:`). Set in fandom-brand.yml, so both the live Fandom page and fandom-rail use it; old cover.jpg unused. Rail cover now fills the first screen with an even border: height 100svh minus 2x edge. Measured 28/28/28/28 at 1440x900 and 1920x1080, 16 all round at 390. Open: white down arrow barely shows on the light art; on a 390-wide phone the mobile art crops at the sides and cuts the Fandom wordmark. Not pushed.

**FOOTER (Max 11-07, Figma 110:2001), all pages:** one row. Left: logo, EMAIL, LINKEDIN (Playfair Bold 14, 1.5px, caps, 28 apart; copyright and bullet gone). Middle (case studies): NEXT · title (Playfair Light 48) · arrow, starting at column 5 of the wide grid (x 499 at 1440, same as the rail art column); Next is now inside the footer (build.py next_up -> `<!--NEXT-->` in templates/footer.html). Right: UP + the Figma arrow. Hover coral: logo, Email, LinkedIn, NEXT + arrow (arrow slides 8px; title stays text color), UP + arrow. Arrows are the Figma 'down arrow' redrawn in currentColor. Edges stay at the site's 48 (Figma file has 42 left / 28 right). <=860: Next on its own line above the logo row. index.html and about.html copies updated. Measured at 1440: Next group 499-870 (file 370 wide), 0 overflow, no script errors on 5 pages. Not pushed.

**RAIL LAYOUT TEST (Figma 110:592)**
- Session 8 revision (Max): fade now starts 400px out and goes all the way to 0 (invisible); shift now holds the whole time the nav is showing (scrolling up), on every section label, not only ones near the logo. Not pushed.
- Session 8 (11-07, Max): section labels fade and shift (js/rail.js, CSS "Rail labels: fade + shift"). Fade: from 300px before a label starts moving off, opacity drops to 0.5 by the time it leaves the top; reverses on scroll-up. Shift: while the nav is showing, a label near the top slides 108px right (0.3s) to clear the logo. Label width capped at min(324, column - 108) so it never reaches the art. Measured at 1440: opacity 1 / 0.82 / 0.65 / 0.50 at 300 / 150 / 0 before unstick / just off; shifted label 136-460 (logo ends 107, art starts 499); no script errors. Desktop only. Not pushed.
- New test page `fandom-rail.html` (content/fandom-rail.yml extends fandom-brand.yml, `layout: rail`). Rebuild with `python3 build.py fandom-brand fandom-rail`. The live Fandom page is unchanged.
- Cover inset 28 at 1440/900 with the Figma down arrow (white, 14 from the bottom). Intro: "Case Study" label (from the page's menu kind) + 90px title in cols 1-4; statement, then meta in two columns (gap 56), in cols 5-12.
- Sections: label (Playfair Bold 16/18, 1.5px, caps) + description (Playfair Light 20/1.3) in cols 1-4, max 324 wide, sticky until the section's last row passes; all art in cols 5-12 (913 at 1440). No rules. Split-header pieces lead their section's column; bleeds stay in the column. Phones (<=860): label above the art, not sticky.
- Max's adjustments (11-07): sticky at 28 from the top (was 120 to clear the logo); intro 196 below the cover and 176 above the first section (Figma 136/116 + 60); 200 between sections (was 178).
- Measured at 1440: cover 28/28 1384x865, arrow y 851 (file 850), label y 1029 / title 1066 (file 1028/1065), right column x 499 w 913, labels align with each first row and hold at 28, gaps 196 / 176 / 200, 0 overflow, 0 broken images, no script errors. Page 20,875 tall before the spacing change vs 30,753 for the current Fandom page.
- KNOWN: at 28 the nav logo overlaps the stuck label when the nav slides back in on scroll-up (Max will move it down if it looks bad; 120 cleared it).
- Open if adopted: footer and Next link don't line up with the columns; type sheet small at 913; label weight (file says Bold, site labels are 550); "Client Brands" wraps at 90px in the left column; Figma logo at 42 from the edge vs site 48.
- Next-up now also works on `extends:` test pages (build.py `_extends`).
- Section-header mockups from the start of session 7 (7 options, cloud workspace only) are on hold behind this test.


**Session 6 (11-01 to 11-03) wrapped. NOTHING from session 6 is pushed** (Max committed partway, as 34f2519; everything after the Space Mono fix is uncommitted). Max pushes and reviews first. Full list under "Session 6" below.
- Fandom: Space Mono panel lines all yellow; logo row + palette 20% shorter, logos ~15% smaller; personas 90% width; +80 white after personas.
- All pages: + no longer jumps when the menu opens (scrollbar fix); logo/+/footer 48 from the edge everywhere; logo 10% smaller.
- Case-study pages (TRIAL): nav logo and + in olive, coral on hover. Check the dark Alex cover, where olive nearly disappears.
- Homepage: full width (slideshow + rows at 28 edge), row images and caption aligned to the hero text, +40 padding per row, slideshow parallax back, rows scroll in. About: portrait scrolls in.
- Max is not settled on the case-study section headers; don't carry them to the homepage or About until he decides.
- NEXT: Max starts "Positioning work" in a fresh session (design-led builder/maker, AI + agentic up front; research the language first; homepage hero is the first place it lands). Website next: Max's review of session 6, then the header rethink.

Session 5 (11-01) wrapped. NOTHING from session 5 is pushed: Max pushes from GitHub Desktop and reviews first. The session-5 notes below are in the order they were made and some were later reversed; this summary is the final state.

**Final state after session 5**
- Section headers (Figma 92:30112): rule across the row, heading Playfair Light 54 / 100% line height, italic Poppins subhead, left-aligned; heading text max 50% of the row (edge-to-edge) or 60% of its column (two-column). 178px from a section's last row to the next rule (phones 122).
- Two-column headers (`head: split` + `split_block:`) only where the right piece is square or taller AND a full-width image follows: Client Brands Coffee Cultures (sign), Verve (window, square crop), Venus (barrel, square crop), Craftsman & Wolves (logo-on-cafe tile), Brownie & Madam (box); Fandom Events (SDCC welcome wall). Everything else is edge-to-edge.
- Intro (Figma 92:30122 v2): no background, statement 650 + 126 gap + meta 282, centered, 100 above and below.
- Spacing 28 everywhere on all three wide pages (Client Brands 14px gaps removed).
- Image rule: every piece shown whole at its own proportions; mixed rows share one height.
- Craftsman & Wolves now: logo header, landscape hero, jars + interior, monogram + wolf, coast + mug. Poster and egg out.
- Fandom: typography section replaced by the option-A sheet (class `tyA`); Presentation collage in its own Light Gray panel; Motion pattern + By the Numbers row moved up; SoF "What's next?" is now the keynote mockup; GameSpot UI panel white with dashed purple border.
- Alex: social cards 28 apart; light hairline on framed pieces (`frame: true` works on wide pages).
- Figma: "Social post mockup — 3 up (1920x1080)" template + "Social post card" component on the Fandom page (x 21300), for Max to fill and export.

**Session 6 (11-01)**
- Fandom type sheet, Space Mono panel (Max): the slash and the two divider lines under the stats are now full brand yellow (#FFC500), like every other foreground element on that panel (were 40% / 35% see-through). Not pushed.
- Fandom Core Brand Elements (Max): logo row and palette each 20% shorter (row height 510 -> 408, palette 1200/440 -> 1200/352). Logos ~15% smaller (pad 15 -> 20 cream, 27 -> 20 dark gray). Measured at 1440: row 471 tall (was 588), palette 406; wordmark 498 wide (was 581), stacked lockup 249 tall (was 293). Phones unchanged. Not pushed.
- Fandom personas illustration (Max): 10% smaller, centered with more white each side, via new block option `width: 90%` (build.py now takes a % as well as px). Measured at 1440: 1246 wide (was 1384), 97 each side (was 28), 821 tall; phones 322 wide, 34 each side. 0px overflow. Not pushed.
- Fandom (Max): 80px more white after the personas illustration, via new block option `air_above: 80` (adds to the normal row gap on full-width pages; CSS `.air-above`). Measured: 108 at 1440 (was 28), 56 on phones (was 16). Not pushed.
- NAV FIX (all pages): the + jumped right when opened because locking the scroll removes the scrollbar (15px on Max's Mac), so the menu circle opened where the + used to be. The click now stores the scrollbar width in --sbw and the nav holds its place (`body.menu-open .nav{right:var(--sbw)}`). Measured with scrollbars on: + center 1369.5 closed, open and closed again; circle center 1369.5.
- NAV/FOOTER edges (Max): logo, + and footer sit 48 from the window edge on every page (24 on phones); homepage and About were 40/20. CSS under "NAV + FOOTER, all pages".
- LOGO (Max): 10% smaller everywhere, top and footer (65 -> 58.5).
- CASE-STUDY NAV (Max, trial): logo and + in the page text color #545E3D like the footer, coral on hover, cream while the menu is open. Watch: reads well on the Fandom and Kayu covers, nearly disappears on the dark Alex keynote cover.
- SCROLL-IN on homepage + About (Max): same rise + fade as case-study rows, via `.row-in` + js/row-in.js. Homepage: slideshow and the three case-row image groups (pieces follow left to right); About: portrait. Replaces the homepage parallax rise (data-rise removed from #featured and the case rows). Headers and homepage layout deliberately untouched (Max not settled on the case-study headers). Not pushed.
- HOMEPAGE full width (Max picked option 1 from mockups, 11-03): slideshow and project rows run 28 from the window edge (16 on phones), capped at 1920, 28 gutters; hero stays on the 1200 column. CSS under "HOMEPAGE, full width". Measured in the mockup at 1440: slideshow 1384x779, row images 913x560. Not pushed.
- HOMEPAGE rows (Max, 11-03): +40 padding above and below each project row so the hover background isn't cramped (44 -> 84 at 1440; scales down to ~55 on phones). Not pushed.
- HOMEPAGE (Max, 11-03): Featured Work slideshow parallax back (`data-rise="180"` on #featured): it sits 180px low and rises into place as you scroll. The slideshow's scroll-in fade removed so the two don't double up; the project rows keep the scroll-in. Not pushed.
- HOMEPAGE alignment (Max, 11-03): slideshow caption and project-row images now start at the hero text's x (cols 5-12 of the 1200 column) and keep their right edge on the wide row, so the image groups are a little smaller and the rows shorter. Done by measuring in a small script in index.html (margin-left), not CSS math, so it holds with scrollbars and at every width; phones (<=860) unchanged. Measured with scrollbars at 1440: hero, caption and images all start at 521; images 877x538; row 740 tall. 1920: all at 761. 1100: all at 383. 0 overflow, no script errors. Not pushed.

**Next**
1. Max pushes and reviews session 5 on the live site; take his fixes.
2. More two-column headers as Max supplies square/tall pieces (Kayu, Beth Sholom, Alex, other Fandom sections).
3. Homepage and About consistency pass (new headers, intro, spacing, scroll-in).
4. Sharper exports for full-width rows, then the compression pass.
5. Older open items: Client Brands "DRAFT —" subheads (incl. the Unite + Ignite one Claude reworded); retire Campaigns files, fandom-full-width.yml/.html and unused images (need delete permission); Alex homepage description.

**Session 5 (11-01): new section headers (Figma 92:30112)**

- DONE: every section header on full-width pages (Alex AI, Fandom, Client Brands) now follows Max's Figma. **Edge to Edge** (92:30137): a 1px rule across the image width, heading 18 below, left-aligned; Playfair Light 64 (opsz 35, wdth 103), 1.15 leading, -0.01em, cap-trimmed; subhead Poppins Medium Italic 14, 1.4 leading, 0.5px, 24 below; 100 to the first row. Sections start 100 below the previous section's last row + 28. Phones: heading 36, gaps scale down to 56/48. CSS under "SECTION HEADERS" at the end of styles.css. This replaces the centered 1200-column headings on these pages.
- DONE: **Two-Column header** (93:31699): `head: split` on a section puts the heading in the left half and one block in the right half, both 18 under the rule (678 + 28 + 678 at 1440); stacks on phones. `split_block: N` lifts block N into the right half so a wide opener stays as the first full-width row below. Right-half pieces must be 3:2 or squarer (Max's rule).
- DONE (Max approved the list): two-column on 11 sections. Alex: Brand Identity (subway billboard), Feature Animations (Verify animation), Brand in the World (lobby signage). Billboard and signage now show whole in the split (`wide_aspect`), not the 1.6 `ratio: wide` crop. Fandom: Styles (personas), Presentation (collage), Events (SDCC 03). Client Brands: Verve, Venus, Kayu (their heroes), Craftsman & Wolves (coast), Beth Sholom (Unity spread).
- RULE (Max): a two-column header's right piece is square or taller, and a full-width image follows it immediately. Max picked the pieces: Coffee Cultures sign, Verve window (square crop, verve-glass-sq.jpg, centered), Venus barrel (square crop, venus-barrel-sq.jpg, right side kept so the wordmark stays whole), Craftsman & Wolves egg, Brownie & Madam box. Each comes out of its 2x2 tile grid; the other 3 tiles now sit three across. Each section's hero follows full width. All other two-column headers (Kayu, Beth Sholom, Alex, Fandom) are back to edge-to-edge since their pieces were landscape. Measured at 1440: right pieces 678x678, hero 1384 wide 28 below, tiles 443 wide; phones stack at 358; 0px overflow, no script errors.
- Fandom typography (Max picked option A after 3 rounds): one live-HTML sheet replaces the Rubik panel + Space Grotesk/Mono pair. Rubik specimen on cream (Aa, name, 7-weight ladder, "For the Love of Fans", 2-col paragraph 5+5 lines, alphabet); Space Grotesk on yellow (headline + weights); Space Mono on purple (60% / 74% State of Fandom pair, source + 0123456789 rows). Sized from the 1384 mockup via --u (container units); stacks below 760px. Class `tyA` in the page css.
- Craftsman & Wolves (Max): wallpaper poster removed; mug back beside the coast image (same height, both whole); monogram + wolf a square pair again.
- Craftsman & Wolves (Max): mug moved to the right of monogram + wolf (two squares + vertical 1300x1600, one height, all whole); coast + poster now a pair at one height.
- Craftsman & Wolves (Max): jars + interior row moved above monogram + wolf.
- Craftsman & Wolves (Max): header image is now the CW logo-on-cafe tile; the new landscape hero (CAW_hero_landscape_01.jpg as caw-hero-landscape.jpg) follows full width; jars + interior now a pair. Egg tile (caw-egg.jpg) dropped since the landscape hero shows it.
- Craftsman & Wolves (Max): mug image swapped for the correct file CAW_mug_01.jpg (1300x1600) as caw-mug-01.jpg; row widths re-balanced so coast, mug and poster still share one height.
- Craftsman & Wolves (Max): wallpaper poster (CAW_wallpaper_poster_01.jpg, as caw-poster.jpg) added to the coast + mug row; three pieces at one height, all whole (cols 1.481fr 1fr 0.667fr).
- Craftsman & Wolves (Max): interior photo added (CAW_interior_01.jpg, 1200 square, as caw-interior.jpg); logo, jars and interior now sit three across.
- Craftsman & Wolves (Max): jars tile swapped for the newest file CAW_jars_02.jpg (2572x2312), center-cropped square as caw-jars-02.jpg, 1600px. Old caw-jars.jpg unused.
- Craftsman & Wolves (Max): the 2:1 logos hero is replaced by Max's two separate files (CAW_icons_01.png, CAW_icons_02.jpg) as a pair of squares, caw-monogram.jpg + caw-wolf.jpg, 1600px. caw-hero.jpg left unused.
- Craftsman & Wolves (Max): mug moved to the right of the coast image; the two share one row at the same height with both shown whole (cols 1.481fr 1fr). Remaining logo + jars tiles are now a pair.
- Presentation (Max): template collage panel is now Fandom Light Gray #838D86; collage re-made from the transparent original (Case Study Files/Fandom/Presentation Design/Presentation_design_03a.png) on that gray as pres-template-collage-lightgray.jpg. Slide panels below stay Dark Gray.
- GLOBAL (Max): +50px above every section rule. Section top padding now 150 at desktop (was 100), 106 on phones (was 56); last row to next rule = 178 at 1440.
- Client Brands (Max): Beth Sholom section heading is now "Unite + Ignite"; Congregation Beth Sholom moves into the (still DRAFT) subhead. Section address is now #unite-ignite.
- Alex (Max): light 1px border (#545E3D at 20%) round the white "interview everyone, hire the best one" brand art; `frame: true` now works on full-width pages.
- Alex (Max): the two social cards (recruiter / candidate) were butted (`gap: 0`); now 28 apart like every other pair.
- Events (Max): two-column header with the SDCC welcome wall (square) on the right; the SDCC key art follows full width. ev-sdcc-04 lost its partner, so it now pairs with ev-sdcc-03 at the same height (cols 1fr 1.167fr) where 03 used to run full width alone.
- GameSpot UI panel (Max): white background with a 1px dashed #9747FF border, the same as the component boxes inside it (was cream #F9EDD8, no border).
- PADDING (Max): Presentation template collage now sits in its own #3A434B panel (8% padding all round), separate from the slide panels below (new `class: panel-solo`).
- MOVE (Max): Motion Design flame-mark pattern + By the Numbers row moved up one, above the persona network video (order now: For the Love of Fans, pattern + By the Numbers, persona network).
- SWAP (Max): State of Fandom "What's next?" full-width image is now the keynote mockup (Case Study Files/Campaigns/State of Fandom/SoF_keynote_mockup_04.jpg, 3680x2494) as assets/fandom-brand/sof-keynote-whats-next.jpg, 2880 wide, q84. Old sof-hero-whats-next.jpg left in place, unused.
- CHANGED (Max, after push): Client Brands outside edge (28) was double its 14px gaps. Max chose 28 everywhere: `row_gap: 14` and every block `gap: 14` removed from client-brands.yml, so it follows the site rule. Measured: edges 28/28, side gaps 28, split gutter 28, gaps inside 2x2 tiles 28, row to row 28 at 1440; all 16 on phones; 0px overflow. (`row_gap:` stays available in build.py, unused.)
- CHANGED (Max): section heading 54px, line height 100% (was 64 / 115%); phones 30. Measured: 54/54 at 1440, 30/30 at 390; rule-to-heading 18 and heading-to-subhead 24 unchanged; 0px overflow.
- REVISED (Max, Figma 92:30122 v2): intro has no cream box now. Statement column 650, 126 gap, meta 282, centered in the row width, 100 above and below. Measured at 1440: statement 191-841, meta 967-1249, text starts 128 below the cover, 228 from the last intro line to the first section rule (matches Figma). 1920 stays centered; phones stack 32 from the edge. 0px overflow.
- FIX (Max, from the live page): Client Brands spacing didn't line up. Its tiles sat 14 apart side by side but 28 apart row to row, and the split header used 28, so the header image and the tiles below had different gutters. New page option `row_gap: 14` (client-brands.yml) sets one spacing for the whole page; measured: split gutter 14, every row 14 apart, tiles 14 apart. Alex and Fandom stay at 28. Section-to-section is now 128 everywhere (last row to the next rule), incl. Fandom Styles, which had 172 from an old flush-bottom rule.
- DONE (Max): header text never runs full width. Edge-to-edge headers stop at half the row (692 of 1384 at 1440); in the two-column header the text rags inside the left 60% of its column (407 of 678), 40% open. The rule stays full width. Phones use the full width.
- Edge-to-edge for now (no piece fits without breaking a composed pair/trio/2x2): Fandom Core Brand Elements, Motion, Social, Sub-Brands, State of Fandom, GameSpot; Client Brands Coffee Cultures, Brownie & Madam, both logo sections. Max may export 3:2-or-squarer versions of the openers later.
- Alex Feature Animation cards: three across with 28 gutters and edges (Max's call); they already were, no change.
- Verified by render at 1440 and 390 on all three pages: rule 28 to 1412, heading 18 under the rule, subhead 24 under the heading, 100 to the first row, split columns 28-706 / 734-1412, every split piece at 3:2 or squarer, 28 (16 on phones) to the next row, 0px horizontal overflow, no script errors. Not pushed.
- DONE (Max approved): intro is now an inset cream box (Figma 92:30122) on full-width pages: image-row width, 28 below the cover, padding 100/120, statement column 739 + 126 air + meta column 282, centered; label 30 above statement, meta blocks 42 apart, label 16 above body. Verified at 1440: box 28-1412, statement starts 148, meta 1010-1292, 100 from box to the first section rule; at 1920 the columns center in the box; at 390 it stacks with 32 side padding. 0px overflow, no script errors. CSS under "INTRO, full-width pages". Not pushed. Homepage and About still need the consistency pass.

**Session 4 (10-31, evening)**

- DONE: full-width is now the real Fandom page. `style: wide` + `grounds_all: white` moved into content/fandom-brand.yml (the `wide:` overrides stay on their blocks and now always apply). Output matches the approved fandom-full-width.html exactly, plus the Next link the test page lacked. /fandom-full-width and .html now 301 to /fandom-brand in _redirects. fandom-full-width.yml/.html left in place, unused (delete needs permission).
- DONE (to review): Alex AI switched to full-width as a straight port (`style: wide`, `grounds_all: white`, no panels or re-pairing yet). Checked at 1440 and 390: every row 28px edge (16 on phones), no sideways scroll, no broken images, no script errors. alex.html is the page shared with hiring managers, so it changes live only when Max pushes.
- DONE (to review): Client Brands switched to full-width as a straight port (`style: wide`, `grounds_all: white`). The 14px gap between pieces and 14px between rows inside a project are kept. Verve (#433C2A), Brownie & Madam (#32342A) and the cream projects now sit on white; their ground: lines stay in the file. Checked at 1440 and 390: 28px edge (16 on phones), no sideways scroll, all 46 images load, no script errors.
- DECIDED: Client Brands stays all white, no panels.
- OPEN: the Next link and section headings still sit on the 1200 column (Next starts at x=528 on 1440) while rows run 28 to 1412. Part of the headings/intro alignment decision.

**Done in session 3 (10-31)**

- DONE 2026-10-31 (session 3): redirects checked live — /docs/, /content/, /templates/, /build.py and /case-study.html all redirect; /fandom-full-width loads.
- DONE 2026-10-31 (session 3): row scroll-in built. Image rows only (`.cs-grid.reveal`); headings and intro text stay static. CSS in styles.css under "Row scroll-in"; JS in templates/case-study.html (head sets `rows-anim` unless reduced motion; observer at the end of the body). Verified headless at 1440x900: rows wait at opacity 0 / 40px, play on entry, reset when they drop below the screen, rows jumped past stay shown, reduced motion shows everything. Applies to every page built from the template (Alex AI, Fandom, Fandom full-width, Client Brands). Homepage and About get it in the rollout. Max approved the motion (10-31).
   - Revision 10-31: rows that sit flush against the previous row (back-to-back panels, zero gap) move as one group, so a section never splits mid-animation. Pieces after the first in a row follow left to right: each starts 0.15s later and 20px lower. Test on the live page with ?stagger=0.1 (gap between pieces) and ?third=0.5 (when the third starts). Verified headless. Not pushed; Max to pick the delays.
   - Revision 10-31: pieces that touch side by side (no gutter, e.g. GameSpot palette + is/is-not list, Fandom lockups, type samples) get no left-to-right follow; the row comes in whole (`row-whole`, set by measuring in JS).
   - Revision 10-31: padded panels (`panel:`) also come in whole, all their rows together, no left-to-right follow (Max chose this).

**Further out**

- Compress images once the design is locked. Right-sizing alone takes the
  Fandom page from 16.3 MB to 10.4 MB; AVIF on top takes it to 4.1 MB. 65 of
  85 images are oversized by more than a quarter even at 2× retina. Open
  question: replace the JPEGs in place, or write to a separate folder for
  comparison first.
- Bake the unpkg library into the 16 animations that need it.
- GameSpot case study — unblocked now that the brand guide has turned up.
- Sync the nav on the homepage and the old template to the shared one.
- Convert the homepage to the content system.
- Build the CMS, once a second case study has proven the content model.
- Staggered/offset pairs — the one layout from the original wish-list still
  unbuilt.

**ABOUT v3 (session 9, 11-08, Max's Figma 113:2575)** — replaces the v2 attempt and the six option mockups. Text block from column 5, 795 max (like the homepage hero). Lead 36 (800 wide). Bio and list text start 267 into the block (list label 184 + gap 83); portrait 443 square ends 80 before the bio, reaching back into the left columns; caption italic 20, 16 below. List rows 72 apart. New copy from the file: aside "(Also amenable to making amazing things with cool people)", caption "Staged selfie suggesting sincerity", closing note "If you're trying something that's never been done...", list heading "Exhibitions & publications". Portrait re-exported from the Figma image (1792 source, saved 1000px, was 800). Footer 190 below the note on desktop. Measured at 1440, every element matches the Figma tops exactly: label 100, title 149, aside 418, lead 569, portrait/bio 715 (x 243 / 766), caption 1174, lists 1322, note 1873, footer logo 2174 (42 from the bottom). 0 overflow at 1440 and 390; phones stack. Not pushed (summary: `11-8 v11 – About from Figma`).

**UP ARROW THRESHOLD (Max 11-08, session 9):** the pinned up arrow now shows on scroll-up only on pages taller than 4 screens (NN/g) and only after scrolling 2 screens down (NN/g "a few pages"; NYC design system uses 1 screen). js/nav-up.js only; the footer's own arrow at the page bottom is unchanged. Tested at 1440x900: hidden at 1.5 screens, shown at 2.5 on Home, Fandom, Alex, Client Brands; About (2.5 screens tall) never shows the pinned arrow. Not pushed (summary: `11-8 v12 – Up arrow waits two screens`).

**HOMEPAGE CLIENT BRANDS ROW ART (Max 11-08, session 9):** Coffee Cultures sign big (cb-big.jpg, 1120 sq), Craftsman & Wolves wolf crest top (cb-top.jpg, 650x533, center crop), Brownie & Madam box bottom (cb-bottom.jpg, 650x533, cropped to the main type). Measured at 1440: 577 square + two 335x274, same as the Alex and Fandom rows. Not pushed.

**CLIENT BRANDS / UNITE + IGNITE (Max 11-08, session 9):** brochure spread with the Sohn & Sturm family and Susie Coliver & Bob Herman added as the last row (v2/bs-families.jpg, 1500x1000 as supplied, full width). Measured at 1440: 913x609, 28 below the "bright and secure future" spread. Source is 1500 wide, so it will look a little soft on Retina; a 2400+ export would fix that. Not pushed.

**HOMEPAGE SLIDESHOW (Max 11-08, session 9):** 8 slides replace the 3 placeholders, cropped to 16:9 in assets/home/slides (max 2400 wide): Alex billboard, Coffee Cultures pattern, State of Fandom keynote, Verve window, Alex Verify, Brownie & Madam case, GameSpot review score (white border trimmed), Unite + Ignite spread. Each links to its section (build link check: all land). Titles and captions are Claude's wording ("<Project>" / "<what it is>, from the <page>"), for Max to revise. Verve (1152) and Verify (1200) are soft at the 1384 display width. Beige arrows are hard to see on light slides; open question. Not pushed.

**SLIDESHOW VIDEO (Max 11-08):** GameSpot slide is now the review score video (assets/fandom-brand/gs-review-anim.mp4, 1920x1080, 3.9s loop, poster gs-review-anim-poster.jpg), muted. index.html go() calls slideVideos(): the active slide's video plays, others pause; reduced motion shows the poster only. .slide video shares the img cover rule. Checked headless: video loads on slide 7, pauses on leaving, no script errors (playback itself not watched; test browser). assets/home/slides/fandom-gamespot.jpg now unused. Not pushed.

**SESSION 10 (11-09): homepage fixes from Max's notes** (summary: `11-9 v1 – Slideshow timer, dots, arrows, row links`)
- Timer: every 5s, driven by a coral fill in the active dot (its end advances the slide). Arrows and dots restart the full 5s instead of stopping autoplay. Pauses on hover/focus and while the slideshow is off screen. Reduced motion: no autoplay, active dot solid coral. Measured: no change at 4.5s, advanced by 5.5s; held through 6.5s of hover; advanced 5s after leaving.
- Dots match Figma 110:1937: 36x4 dashes, 6 apart, inactive white 20%, active coral. Click area 42x24 each (was 36x2). Label top to dash top 28, as in Figma.
- Arrows: each reads the slide behind it (js/slide-arrows.js) and turns dark (#25341B) on light art; hover coral. Position unchanged: they were already 28 inside the slide (prev glyph x 56 = Figma). Figma's next arrow sits 14 inside; the site keeps 28 for symmetry (ask Max).
- Rows are no longer one big link: only the title and the image group link (`.h-media` is an `<a>`, tabindex -1 so keyboard users get one stop per row). No full-row darkening; hovering the title or images turns the title coral and zooms the images.
- Still open: slideshow size (option A, cap the height so slide + caption fit one screen, not decided).

**HERO v2 (Max 11-10, Figma 115:3107)** (summary: `11-10 v1 – Hero centered, arrow under Ex row`): the hero block is centered vertically in the window (min-height 100svh, 100 padding top and bottom so it never meets the logo on short windows). The coral down arrow moved inside the block, left-aligned, 60 below the Ex row. Copy unchanged (already matched). Measured at 1440x919: label 187, headline 236, Ex row 535, arrow 703, exactly Figma; 187 above and below. 1440x800: 128/128. 1920x1080: 268/268. 1440x640: hero grows to 745, 100/100. 390x844: 130/130. 0 overflow, no script errors.

**ALEX REORDER (Max 11-10, session 11)** (summary: `11-10 v2 – Alex: animation + billboard lead Brand Identity`): the hiring-sequence animation (anim-hero-v11, was the headless `lead:` right after the intro) and the subway billboard are now the first two pieces of Brand Identity, before the lockup trio. `lead:` removed from alex-ai.yml. "Brand in the World" renamed "Extended Design System" (address now #extended-design-system); the homepage Alex Verify slide link updated to match (build link check: all land). Measured at 1440: animation 913x571, billboard 913x651, then lockup trio, all at x 499; 0 overflow, no script errors. Not pushed.
Figma note (Max 11-10): two frames are named "Homepage (24px spacing)". 110:1762 is now Max's exploration copy (slideshow in cols 5-12, 913x514); the design of record is the other, left-hand copy (node ID not yet read). Slideshow size/placement still undecided.

**ABOUT PORTRAIT (Max 11-11, session 11)** (summary: `11-11 v1 – New About headshot`): assets/about/max-portrait.jpg replaced with Dropbox Spector Documents/Professional/Photographs & Avatars/Pro headshot AI 2026/"Restored editorial portrait with natural bokeh-1_02.jpg" (1088x1445), cropped square (full width, from y 76) to match the old framing, 1000px, JPG q84 (108 KB). Same file name, so about.html is unchanged. Source is only 1088 wide, about 1.2x the 886px a Retina screen wants at 443; a larger export would be sharper.

**VERVE REEL (Max 11-12, session 11)** (summary: `11-12 v1 – Verve brand reel`): new looping video assets/client-brands/v2/verve-reel.mp4 (+ -poster.jpg), modeled on the Addison reel (vimeo 1211836765). 13 shots from Figma 120:3622 in Max's order, each exported at 1.25x so Figma's own crops/rotations hold; fixed white VERVE wordmark from the Figma vector (739x110 at 590,486); hard cuts, each shot 0.66-0.96s (10.3s loop) and scaling up 4.5% while on screen. 1920x1080, 30fps, H.264 crf 20, silent, 5.8 MB. Script: cloud scratchpad make4.py (frames = Figma exports, durations list, GROW).
- Client Brands: Verve section now opens with the reel (16:9), then the window square, mosaic and the three tiles. `head: split` / `split_block` removed from Verve (the reel leads instead of the window).
- Homepage: the Verve slide (4th of 8) now plays the reel instead of cb-verve.jpg (same link and caption). assets/home/slides/cb-verve.jpg now unused.
- Verified at 1440: reel 913x514 at x 499, playing (frame changed from the poster), window 913x913 and mosaic 913x609 follow; homepage slide 4 carries the video; 0 overflow, no script errors, slideshow links all land.
- Café interior updated 11-12 to the 4096px source (Verve slideshow 6, node 121:3647); reel re-rendered, 5.6 MB.

- 2026-11-15: Alex AI one-sheet swapped from the flat `one-sheet-digital-2400.jpg` to Max's laptop mockup (Dropbox Case Study Files/Alex AI/Alex_one_sheet_2026_V2_digital_mock_02.jpg, 1960x1571) as `assets/alex-ai/one-sheet-laptop-mock.jpg`, aspect 1960/1571. Not pushed (summary `11-15 v3 – Alex one-sheet laptop mockup`).
- 2026-11-16: Alex AI page ends with a new grid-2 row: stats phone (left) + tote bag (right), both square, from Dropbox Case Study Files/Alex AI (Alex_stats_phone_01.jpg, Alex_tote_01.jpg) resized to 1800px as `stats-phone.jpg` / `tote-bag.jpg`. Not pushed (summary `11-16 v1 – Alex stats phone + tote`).
- 2026-11-18: Moved the stats phone + tote squares up, between the signage photo and the sales-deck panel in Extended Design System (Max). Not pushed (summary `11-18 v1 – Move Alex phone + tote up`).
- 2026-11-18: **No-nav interview copy of the Alex page** at `/alex-ai` (Max: show Alex without exposing the unfinished site). `content/alex-ai-share.yml` = `extends: alex-ai`, `nav: standalone` (no menu, logo links nowhere, no Next), `assets: alex-ai`, `follows_base: true`. build.py now rebuilds any `follows_base` variant whenever its base is built, so `python3 build.py alex-ai` writes both alex.html and alex-ai.html. Only difference between them verified by diff: home links, menu, overlay, Next. Removed the old `/alex-ai → /alex` 301 from _redirects so the October link a hiring manager already has shows the clean page. Edit alex-ai.yml only. Not pushed (summary `11-18 v2 – No-nav Alex interview page at /alex-ai`).
- 2026-11-18: **Custom domain work.maxspector.com** added to the Pages project (Cloudflare dashboard > Workers & Pages > maxspector-site > Custom domains; CNAME work -> maxspector-site.pages.dev, proxied). Status Active, SSL enabled. Reason: LinkedIn flags every *.pages.dev link as "Possible malicious content". Share https://work.maxspector.com/alex-ai, never pages.dev. Verified live: no menu, no Next, 0 broken images, noindex.
- 2026-11-18: Alex Brand Identity: the four brand-art squares (brand-art-a/b/c/e) replaced by Max's wall mockup (Dropbox Case Study Files/Alex AI/Alex_wall_art_mock_02.jpg, 3072x2048) as one full-width image `brand-art-wall-mock.jpg` (2400x1600). Both alex.html and alex-ai.html rebuilt. Not pushed (summary `11-18 v3 – Alex brand art wall mockup`).
- 2026-11-18: Alex section "Feature Animations" renamed "Product in Motion" (anchor now #product-in-motion; nothing linked the old one). Both pages rebuilt. Not pushed (summary `11-18 v3 – Alex brand art wall mockup, Product in Motion`). work.maxspector.com and maxspector-site.pages.dev serve the same deployment, so one push updates /alex and /alex-ai on both.
- **Wrapped 2026-11-18. Next session starts here ("Website rebuild"):** Max pushes `11-18 v3`, checks https://work.maxspector.com/alex-ai, confirms the LinkedIn warning is gone on the new domain. Still open: homepage reel direction (C-E).
- 2026-11-19: **Footer icons** (Figma 113:2769 / 144:345): EMAIL and LINKEDIN text replaced with 36px circle icons (SVGs from Figma, color set to currentColor), footer logo shrunk 58.5 -> 36 so all three match, 21.6 apart. Footer text color, coral on hover; nav logo unchanged. Pinned up arrow re-centered on the 36px row. Applied to templates/footer.html + all 15 built/hand-built pages via `_scratch/footer-icons/apply.py`; build.py standalone step now matches `foot-icon`. Measured at 1440: x 42 / 99.6 / 157.2, each 36x36. Not pushed (summary `11-19 v1 – Footer icons`).
- 2026-11-19: Footer icons now rise in with the logo at page bottom (Max): logo, then Email (+70ms), then LinkedIn (+140ms); delay only on the way in, all drop together on scroll-up, hover color never delayed, reduced-motion skips the rise. CSS end of styles.css + js/footer-dock.js (icons skip the rise when the page loads already at the bottom). Measured transforms at 50ms steps confirm the order. Not pushed (summary `11-19 v2 – Footer icons rise in after the logo`).
- 2026-11-23: Homepage slideshow: 3s per slide (was 5s; `dotfill` in styles.css), no pause on mouse hover (the slideshow fills the screen, so it was always paused). Focus pause now keyboard-only (`:focus-visible`), so a mouse click on an arrow no longer stops it in Chrome. Off-screen pause kept. Tested with the mouse resting on the slideshow: advances at 2.96 / 5.93 / 8.99s; after a mouse click on Next it keeps going every 3s. Not pushed (summary `11-23 v1 – Slideshow 3s, no hover pause`).
- 2026-11-23 (later): **Slideshow fills the window** (Figma 148:651). Over 860px wide: section = one window tall, slideshow + caption row fill it with the side margin (28 at 1440) on all four sides; art crops to fill (object-fit cover). Light scroll snap: `html:has(body.home){scroll-snap-type:y proximity}` + `#featured{scroll-snap-align:start}`; rise motion moved from the section to its inner .h-wrap so the snap point never shifts (it made Chrome overshoot 180). Hero down arrow scrolls to the section in JS. Caption row: FEATURED WORK + dots left (dots start 181 in, dash 4.5 above baseline); right: italic title, 28, description (16px Ex style, ends on right margin); one baseline, 28 under the image; caption arrow removed; Fig. counter hidden (not in the design). Phones/<=860: square slideshow, no snap. Timing 4s. Homepage Alex row description set (also on reel test pages). All measured at 1440x900 / 1920x1080 / 1280x700 / 390x844; snap tested (holds when stopping 100-120 near, releases on further scroll). Not pushed (summary `11-23 v2 – Slideshow fills the window, 4s, new caption row, Alex description`).
- **Wrapped 2026-11-23. Next session starts here ("Website rebuild"):** Max pushes `11-23 v2` (slideshow fills the window, 4s, caption row, Alex description) if not yet pushed, reviews the snap feel and the phone square on staging. Still open: Fig. counter hidden (bring back?), video slides at 4s, How can Alex help? animation placement + recolor, reel direction C-E.
- 2026-11-24: **Post-launch ideas parked.** Max decided launch comes first; the ambitious/contemporary ideas (working pieces, design-engine section, per-application pages, Now page, view transitions) live in Project doc `claude/post-launch-ideas.md` for after launch.
- 2026-11-24: **Footer credit + Next v2** (Figma 110:592, 150:885, 150:918). Footer row gets "*Design by* Max · *Code by* Claude" (Max changed "Dev" to "Code"; roles italic, names roman, Playfair Light 16, 18 around the dot), at column 5 of the wide grid, centered on the icon row; rises in with logo/icons at page bottom (+210ms, after LinkedIn). Next moves out of the footer row onto its own line above it, title 36 (was 48); measured at 1440: last art -> title 56, title -> icons 134, Next and credit both x 498.7 (Figma 499 / 499.5). Phones (<=860): credit on its own line under the icon row. Markup via `_scratch/footer-credit/apply.py` (template + all hand-built pages); CSS block at the end of styles.css. Known, unchanged: footer bottom is 42 below the icons, Figma frame shows 53. Not pushed (summary `11-24 v1 – Footer credit, Next on its own line`).

- 2026-12-15: Fandom "online brand assets" → https://www.fandom.com/brand/ (the address the guide itself uses); "brand guide" → /assets/fandom-brand/fandom-brand-guidelines.pdf (Max's Brand_guidelines_V2-0.pdf, Dec 2023, recompressed 26.2→12.6 MB, look unchanged; its 3 links to a Fandom Google Drive motion folder KEPT: Max 12-15, they need a Fandom sign-in, as intended). Both open in a new tab.
- 2026-12-15: Overlay menu hover lag fixed: the entrance stagger delays (.10-.25s) were also delaying the hover color; now delays apply to opacity/transform only (measured in Chromium: color starts within 2-16 ms on all 4 items). Tags restamped; only the styles.css tag line changed per page, script counts unchanged.
- 2026-12-15: Full link check (script ~/lc/check.py, reruns on any build): 84 links on the 7 live pages OK, all image/video/font files present, all 26 _redirects land on real pages and anchors; alex.com and fandom.com/brand live; LinkedIn blocks bots (check by hand). Rule: run the link check before every push.
Pending push `12-15 v1 – Fandom brand guide links, faster menu hover`.

- 2026-12-15 (later): Max sent 2 images (app-shrunk to 2576 wide, still above slot sizes). Carousel: assets/home/carousel/fandom-fan-journey.jpg/.avif (2400x1349), [stated] Max: added as a 9th slide, caption Presentation / Fandom; Claude placed it 5th (after Verve, away from the other Fandom slides), links to /fandom-brand.html#presentation-design. Fandom: assets/fandom-brand/pres-fan-journey-laptop.jpg/.avif (1826x1204, full frame), [stated] Max: full width at the END of Presentation Design. [stated] Max: carousel back/forward arrows move from the edges into the top-left row (Figma 166:2472): label, 18, cluster 54x18 (chevron 6, 12, play 18, 12, chevron 6), 18, progress bar; measured exact in Chromium at 1440 and 390; same on phones (no phone frame; Max to review). Old edge arrows + js/slide-arrows.js removed from index.html (file left in repo, unused). Hover now coral on the dark-label slide too (also fixed for play). Full pre-push check run: B/C rules/D pass; every STOP explained. Push together with the other session's pre-push check files as `12-15 v2 – Fan Journey images, carousel arrows up top, pre-push check`.

- 2026-12-16: Max sent updated Fan Journey images (lighter screen content). New names so browsers skip the cached old ones: assets/home/carousel/fandom-fan-journey-2.jpg/.avif (2400x1349, 350/139 KB) and assets/fandom-brand/pres-fan-journey-laptop-2.jpg/.avif (1826x1204, 282/115 KB). Old -1 files left unused. Full pre-push check passed (only the screen area changed). Pending push `12-16 v1 – Updated Fan Journey images`.

- 2026-12-16: [stated] Max: carousel pause kept the zoom moving and play restarted the bar; asked if good UX → Claude: no (WCAG 2.2.2, resume should continue). [stated] Max: build it. Zoom is now @keyframes hcZoom (also on .leaving), paused via `.home .hc .paused .slide.active img` (must outrank the zoom rule); bar pauses via animation-play-state; setPlaying resumes the running bar, arrows still start fresh. Measured in Chromium: paused 5s, zoom 1.0254 and bar 0.467 unchanged; play continues from there.
- 2026-12-16: [stated] Max: State of Fandom carousel slide looked soft; all repo copies of that mockup were equally soft (upscaled source). Max sent SoF_keynote_mockup_04.jpg (3680x2494, app-shrunk to 2576). Same framing as the approved slide (full width, rows 155-1601 of the upload) → assets/home/carousel/fandom-sof-keynote-2.jpg (q84) + .avif at q78 (q60 lost visible detail; q78 keeps 4.17 of 4.35 edge detail, 137 KB). Full pre-push check passed. Pending push `12-16 v2 – Carousel pause freezes motion, sharper State of Fandom slide`.
