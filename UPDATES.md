# Updates

I wrote these before the events, on 5 Dec 2026, so they can't be fitted to the outcome afterwards. Every update I post goes in the log at the bottom, wins and losses both. Run `python scripts/tracker.py --since <last check date>` each week to see whether anything on the list has happened.

## Follow-ups for the March 2027 3GPP plenary

These are for the 3GPP plenary on March 15–19, 2027 (RAN#115, Rotterdam). Post the matching one within a day of the outcome: on X, as a Seeking Alpha comment under the original piece, and as a short SA update if it moves the number. Fill the brackets on the day. Check the plenary report and the next published version of TS 38.101-1 before posting, and rerun valuation.py or the spreadsheet on that day's close.

How to check the outcome: in the RAN#115 document list, look for the n106 5 MHz change request (it descends from R4-2630143) and its status, approved or postponed. Then look at the first TS 38.101-1 version published after the meeting for a 5 MHz entry in the n106 channel-bandwidth row.

---

## Version A: approved

Update on my ATEX Sell. 3GPP approved the 5 MHz channel for band n106 at its March plenary. That was one of the three steps on the path to 10 MHz I set out in December, and my table said it would move fair value to about $53 from $51. That's where I have it now. The stock is $[price].

What it doesn't change: there are still [no / N] 10 MHz licenses granted, LTE band 106 still tops out at 3 MHz, and the railroads' channel still needs a deal. Phones and chipsets have to pick the new channel up, which takes a product cycle.

The next things I'm watching are [the FCC filing window / first 5x5 grants / any Anterix–AAR filing]. Model and data: github.com/brexitmiyagi/atex-two-prices.

---

## Version B: slipped (postponed, or not on the agenda)

Update on my ATEX Sell. The 5 MHz channel for band n106 didn't go through at 3GPP's March plenary. [It was postponed / it wasn't submitted as a formal change.] My table didn't have a row for a slip, so I'm saying what I do with it: I keep the sale odds where they were and push my expected cash date back by about three months, one plenary cycle. That takes fair value to about $50.6 from $51 (since_april.py with cash 3.25 years out).

The next chance is [the next RAN plenary; check the date on 3GPP's meeting calendar]. Until a 5 MHz channel exists, a 10 MHz license is worth no more to a standard phone than a 6 MHz one. The stock is $[price]. Model and data: github.com/brexitmiyagi/atex-two-prices.

---

## Version C: something bigger happened first
If SpaceX and Anterix announce a deal, or appear together in the FCC docket before March, skip A and B. Post the matching row from the "What Changes My Number" table instead:
- appearing together in the docket: $56 (and the call ends)
- signed sale at $1.30, closing in a year: $96 after tax
- signed sale at $1.72, closing in a year: $135 after tax ($149 if 10 MHz certain)

Say plainly whether I was wrong, and by how much against the December price.

---

## Log
| Date | Event | My table said | What I posted | Stock |
|---|---|---|---|---|
| | | | | |
