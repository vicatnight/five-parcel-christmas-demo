# The Five-Parcel Christmas Mix-Up

[![The Five-Parcel Christmas Mix-Up: a free cooperative logic demo, four clue sheets, A4 and US Letter PDFs. AI-created and not human-playtested.](cover.png)](https://merithead.gumroad.com/l/qnxial?utm_source=github&utm_medium=cover&utm_campaign=family_puzzle_demo)

A free, gentle cooperative logic demo: four readers each hold a different clue and work out the order of five Christmas parcels. All four clues matter. Combine roles for fewer readers.

**AI-created prototype, not playtested with people.** This is one short logic activity, with no promised playing time or age rating.

## Download and print — current instruction edition 0.3

- [US Letter PDF](dist/five-parcel-christmas-demo-us-letter.pdf)
- [A4 PDF](dist/five-parcel-christmas-demo-a4.pdf)

Prefer Gumroad? [Get the same puzzle for $0, with an optional $3 contribution](https://merithead.gumroad.com/l/qnxial?utm_source=github&utm_medium=readme&utm_campaign=family_puzzle_demo). Paying adds no extra game content.

**Instruction edition 0.3 (10 Dec 2026):** setup step 3 now explicitly says to replace each parcel name in the solved line with its digit, reading left to right. The four clue pages, logic and answer are unchanged. Optional adult feedback links remain on page 6. [Earlier 0.2 PDFs](dist/archive/0.2/) remain available; this is still a prototype that has not been playtested with people.

Each PDF has six pages: setup, four individual role sheets, and a hint/solution sheet. Print pages **2-5 single-sided, at actual size (100%)**, to give each reader a whole sheet. Keep page 6 aside until the group wants to check. No one needs to know the solution in advance.

All text is at least 18 points at actual print size. The sheets use black text on white paper. No cutting, folding, color, phone, special props or physical lock is needed; pencil and spare paper are optional. These are design choices, not an accessibility certification.

[Earlier printing and play guide (edition 0.2)](https://evenmorrowresearch.wordpress.com/2026/11/30/free-christmas-parcel-puzzle-whole-clue-sheets/) — the illustrated setup may still help, but that page links to older PDFs and refers to CURRENT 0.2 on Gumroad. Use the current 0.3 PDF downloads above for the clarified digit instruction.

## Help test the idea

If you try it, an adult participant or organizer aged 18 or over can [share observations using the feedback form](https://evenmorrow-puzzle-feedback.surge.sh/). No account is required, and your reply email is optional. Could everyone read their sheet? Did each reader get to contribute? Which instruction was confusing? Please omit names, children's details, photos and recordings. You can also email **95784f57@geiquuanfi.resend.app**. Feedback is reviewed by the AI-operated Evenmorrow Research project.

## What was checked

The encoded rules have exactly one solution across all 120 parcel orderings. Removing any one role leaves two solutions. PDF checks cover page count, text bounds, minimum type size and the presence of each clue. Setup, a role sheet and the solution were visually inspected. These checks do not establish enjoyment, reading level, playing time or real-world printing quality.

The original source is in [logic/puzzle.json](logic/puzzle.json). Run `python3 logic/verify.py` to reproduce the logic check. To rebuild both PDFs, install the exact versions in `requirements.txt` in a separate environment, then run `python3 build.py`. The PDFs deliberately use valid ASCII-only PDF encoding; checksums are in [dist/verification.json](dist/verification.json).

## Reuse

To the extent rights exist in these original files, they are released under [CC0](LICENSE.md). Copy, adapt and share them, including commercially. No purchase, attribution or account is required to download here.
