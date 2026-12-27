# Levels chart, Jumps article + publishing rules (22–23.12.2026)

This doc continues claude/seo-growth-2026-12.md. Its plan line below replaces the plan line in that doc.

## Owner rules
- **Upload each image only once** (22.12).
  - Upload it to the Asset Library once.
  - To reuse it, choose "Select from library": in an image block via Add an Image / REPLACE; for a Featured Image via Options → SEARCH FOR IMAGE → My Library.
  - No duplicates.
  - A Featured Image taken from the library does not create a new file in Assets. Its og:image URL has the form static1/…/<itemId>/<timestamp>/, which is normal.
- **Schedule articles, don't publish them immediately** (23.12).
  - After approval, set the post status to Scheduled. The status is at the bottom of the post editor: Scheduled → pick the date → time.
  - Time field: click directly on the HOUR digits, type the hour, then press Tab. Otherwise the input goes into the minutes.
  - Before saving, check the line "Publish in N days at 9:00 AM". If it says "today", the post will be published immediately.
  - At most one article every 3 days. The pace follows the content plan; the goal is quality targeted traffic.

## Figure Skating for Beginners: duplicate cleanup (22.12.2026)
- The image block and the Featured Image both use asset U7SF (1797973043952-U7SF58SPF6GGYM).
- 2 copies were moved to Trash: 058ad039… and b4018db7…. They can be restored for 30 days.
- The alt text was restored and checked live.

## /blog/figure-skating-levels-chart — SCHEDULED for 26.12.2026 09:00
- It was published on 23.12 at 01:32 by mistake. The same night, per the owner's rule, it was moved to Scheduled for Sat 26.12 at 09:00 (4 days after Beginners; 25.12 is Christmas). The URL returns 404 until then.
- Preview: https://claude.ai/artifact/8WzG7bNapZLEoP4CDJ7cF3.
- Blocks: build/blog-levels/.
- Category: Competition & Testing.
- Cover: asset 7244a160-1341-4ed6-82a8-6f5d9fbf9914.
- Alt text: «Illustration: skaters of different ages climb eight ice steps labeled Pre-Preliminary to Senior while a coach watches at an indoor ice rink».
- Structure:
  - code nav;
  - image;
  - code body (.ks-lv: 5 tables, 9 H2);
  - code FAQ (6 details) + CTA + signature + Related + FAQPage (6).
- The FAQ is built in a code block, not in an Accordion as in Beginners. Convert it if the owner asks.
- Sources: USFS Rulebook rules 5011 (p.151), 6211 (p.165), 6400 (p.170), 7400 (p.185), 8400 (p.221).
- After 26.12 09:00, check it live: JSON-LD, links, home-page cards.

## /blog/figure-skating-jumps-explained: SCHEDULED for 30.12.2026 09:00 (owner approved 23.12)
- Preview: https://claude.ai/artifact/Ack3K3zSJp34UwSkL4JuTq (build/site-system/jumps-preview.html). Blocks are in build/blog-jumps/ (nav.html, body.html, end.html, faq.json); commit 2ca32aa.
- Title: «Figure Skating Jumps Explained: The Six Jumps and How to Tell Them Apart».
- SEO description = excerpt: «The six figure skating jumps (toe loop, Salchow, loop, flip, Lutz, Axel), how to tell them apart from the takeoff, and their 2026–27 base values.»
- Category: Skating Fundamentals. Author: Igor Lukanin.
- Cover: «Figure Skating Jumps Explained.webp» (asset 3660a0e7-9293-4a1e-acd1-90af7c437028). Uploaded once and used for both the image block and the Featured Image.
- Alt text: «Illustration: a skater shown in six phases of a jump above six tracings on the ice labeled Toe Loop, Salchow, Loop, Flip, Lutz and Axel, with a coach watching at an indoor rink».
- Blocks: code nav → image → code body (.ks-jp: 9 H2, 3 tables) → code FAQ (6 details) + CTA «Working on a new jump?» + signature + Related reading (Levels, Scoring, Glossary, Programs) + FAQPage (6). The code blocks match the files exactly (hash).
- Sources:
  - USFS Rulebook 2026–27: rule 6921 (p.173) and «List of Jumps» (p.175).
  - ISU Communication 2786, SOV 2026/27: pp.2–4. 3A = 8.00 was checked visually because its row label is not extracted as text.
  - ISU Technical Panel Handbook Singles 2026–27: pp.28–30.

  All three are at cloudfront usafs; on the VPS they are /tmp/sov.pdf and /tmp/tph.pdf, with text in /tmp/*.txt.
- Practical coaching wording (entries into the jumps, free-leg positions, waltz jump first, flutz/lip): flagged in the preview for Igor/Kristen; the owner approved the article.
- Checked in the draft preview: URL, title, description, all JSON-LD parses, FAQPage 6, alt present, category Skating Fundamentals. Public URL returns 404 until 30.12.
- The scoring article (/blog/figure-skating-scoring-explained-goe-pcs-ijs) still cites SOV 2025-26 (ISU 2707). Values for clean jumps did not change; update the source line to 2786 later.

## Publishing schedule
- 22.12 — Figure Skating for Beginners (published)
- Sat 26.12 09:00 — Figure Skating Levels Explained (scheduled)
- Wed 30.12 09:00 — Figure Skating Jumps Explained (scheduled)
- Next: spins. No more often than one article every 3 days.

## Plan (Jan–Mar 2027)
~~adult lessons~~ (22.12) → ~~ice dance + what is ice dance~~ (22.12) → ~~update Cost Breakdown + calculator~~ (22.12) → ~~for beginners~~ (22.12) → ~~levels chart~~ (26.12) → ~~jumps~~ (30.12) → spins → update How to Choose Your First Figure Skates → private coach → partner search → adult skills tests.
