#Kayak Cross timing
A dedicated panel for running Kayak Cross (head-to-head, multi-boat heat racing) — separate from the standard [On-Course](On-Course.md) panel used for individually-timed runs, and not covered anywhere else in the existing docs. It appears automatically in place of the normal race-timing panel whenever the selected unit's discipline is one of the Kayak Cross heat formats (1/8 Finals, 1/4 Finals, Semifinals, Finals — see [Schedule → Kayak Cross](../Event/Schedule/Kayak-Cross.md)).

##Heat selector
**Heat:** dropdown at the top selects which heat within the unit you're running. The list of heats offered depends on the discipline: 8 heats for 1/8 Finals, 4 for 1/4 Finals, 2 for Semifinals, and "Final"/"Small Final" for the Finals unit. Switching heats reloads the four lane indicators and the finish counter below for that heat.

##On-course grid
The same style of gate-by-gate on-course grid used elsewhere ([On-Course](On-Course.md)) — one row per boat, one column per gate, plus a **FIN** column/button to end that boat's run — bound to the current heat's boats.

##Lane indicators and finish order
Four coloured panels — **Red / Green / Blue / Yellow**, corresponding to lanes 1–4 — each display the Bib number racing in that lane for the selected heat. A lane panel is a brighter shade while that boat is still on course, and switches to a darker shade once it has finished. The small **1 / 2 / 3 / 4** labels above the DSQ/DNF buttons line up with lanes Red/Green/Blue/Yellow respectively.

Clicking a lane panel records that boat as finishing in the next finish position (1st, 2nd, 3rd, 4th, in click order — this is a place-order click, not a stopwatch time). A counter below the lane panels shows how many of the four boats have finished so far (0–4); it stops accepting clicks once all 4 have finished.

##Per-lane buttons
For each lane (Red/Green/Blue/Yellow) there is one **RAL** button and one **DNF** button:

- **RAL** — marks that lane's boat with status `RAL` (a Kayak Cross relegation-style penalty status, distinct from a full disqualification).
- **DNF** — marks that lane's boat as Did Not Finish.

`RAL` also gets set **automatically**: while gate-scoring data streams in during the heat, any gate score other than a clean pass or a normal fault (i.e. an irregularity) immediately sets that boat's status to `RAL` — you don't have to click the button yourself for the system to catch it, though you still can to flag it manually.

In final ranking, `RAL` boats are placed **after** everyone with a valid finish time, but **ahead of** `DNF`/`DSQ`/`DNS` — reflecting the ICF rule that a fouling crew is sent to the back of the finishers rather than disqualified outright, so it still ranks ahead of boats that didn't finish or start.

##Heat controls

- **Set Heat to Course** — loads the selected heat's boats onto the on-course grid in start order and resets the finish counter, ready to time the heat.
- **Reset Heat Result** — clears the entire heat's results (status, time, rank, penalties, gates, qualified flag) and resets the finish counter back to 0, so the heat can be re-run from scratch.
- **Clear Course** — clears the on-course grid entirely (shared with the standard On-Course panel's clear function).
