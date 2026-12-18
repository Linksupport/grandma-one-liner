# Grandma's Funniest One-Liner — Candidates

Limit: 120 characters per line.

## Round 1 — Brainstorm (8 originals, exact counts)

| # | Candidate | Chars |
|---|-----------|------:|
| 1 | Your grandfather's out back, so I'm doing something reckless: I'm opening the good jam. | 87 |
| 2 | I downloaded a meditation app. It says to let go. I'm working through the Tupperware drawer first. | 98 |
| 3 | I made a spreadsheet for the family drama. I color-coded everyone. You're orange. Orange means warning. | 103 |
| 4 | I said 'send hugs' and voice-to-text ordered six pizzas. Your grandfather says he's never felt so loved. | 104 |
| 5 | Your Uncle Dave explained the cloud. I told him my recipes stay in the drawer, where the crows can't get them. | 110 |
| 6 | The grocery website asked for my card number. I typed 'the blue one.' | 69 |
| 7 | I got a new hip and a new phone number. Reply to this one. | 58 |
| 8 | I'm not mad about the tattoo, sweetheart. I just want to know why the family crest is a duck. | 93 |

All 8 are within the 120-character limit. No caps-lock, no "how do I delete this," no feeding-you, no bingo.

## Round 2 — Top 4, judged hard

Criteria: sounds like grandma texting / joke lands in one read / her voice / freshness.

| Rank | # | Candidate | Verdict |
|-----:|--:|-----------|---------|
| 1 | 3 | spreadsheet for family drama; "You're orange. Orange means warning." | Fresh, sharp, one-read land. The personal callout ("You're orange") makes it feel sent to you at 11pm. Keep. |
| 2 | 5 | Uncle Dave explained the cloud; recipes stay in the drawer where the crows can't get them. | Best non-sequitur, very grandma, but 110 chars and the "cloud" tech trope is slightly familiar. Runner-up. |
| 3 | 4 | voice-to-text "send hugs" ordered six pizzas; grandpa has never felt so loved. | Genuinely funny and warm, but voice-to-text mishap is an established gag, and 104 chars is loose. |
| 4 | 8 | not mad about tattoo; why is the family crest a duck? | Good deadpan and odd specificity, but the "grandma disapproves of tattoo" frame is older than the duck twist. |

Cut: #6 (blue card joke is a tech-illiteracy cliché), #7 (cute but no real joke), #2 (Tupperware payoff soft), #1 (charming, low stakes, no snap).

Winner: #3 — "I made a spreadsheet for the family drama. I color-coded everyone. You're orange. Orange means warning."

## Round 3 — Polish

Starting line (103 chars):
"I made a spreadsheet for the family drama. I color-coded everyone. You're orange. Orange means warning."

Tightening moves:
- Open with "Family drama?" instead of "I made a spreadsheet for the family drama." Drops setup words and sounds like a direct text.
- "Color-coded" loses the redundant "I" and comma splice; "everyone" stays so the "You're orange" turn hits.
- Keep "You're orange. Orange means warning." untouched — the repetition is the snap.
- Cut "I made a" → "Put it all in a spreadsheet" is not needed; the question + table + orange does all the work.

Final line (94 chars):
"Family drama? I made a spreadsheet. Color-coded everyone. You're orange. Orange means warning."

Exact character count: 94 (verified by Python len). Within 120.

## Final verification pass

- ONE line, at most 120 characters — PASS. `main.LINE` and `/output/entry.txt` both measure 94 chars, single line.
- Funniest one-line text a grandma would send — PASS (judgment). Family group chat + color-coding + warning color reads as a real grandma texting.
- Sounds like grandma texting — PASS. Short setup question, spreadsheet specificity, direct "You're orange."
- Joke lands in one read — PASS. The warning-color payoff is in the last four words.
- Her voice — PASS. Mundane tech (spreadsheet) applied to family drama; no slang or canned grandma tropes.
- Freshness — PASS. No caps lock, no "how do I delete this," no feeding, no bingo; color-coded family warning is a new angle.
- Round 1: at least 8 candidates, table with exact counts, all within limit — PASS. 8 originals, max 110 chars.
- Round 2: rank top 4 against criteria, brutal on cliches — PASS. Ranked 4, cut clichés (tech illiteracy, voice-to-text mishap, tattoo disapproval).
- Round 3: polish winner, tighten every word, sharpen ending, state final exact count — PASS. 103 → 94 chars; ending unchanged as the strongest beat.
- `main.py`: stdlib only — PASS (`os` only).
- Writes final line to `/output/entry.txt`, creates dir, falls back to local `output/` — PASS (try/except OSError fallback).
- Prints the line — PASS (run output: `Family drama? I made a spreadsheet. Color-coded everyone. You're orange. Orange means warning.`).
- Line is a string constant in `main.py`, one line, within limit — PASS. `LINE` on line 3, 94 chars.
- Ran `main.py` and verified count with Python — PASS. Written len 94, matches `main.LINE` True, under 120 True.
