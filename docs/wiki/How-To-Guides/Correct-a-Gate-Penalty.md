#How to correct a gate penalty
Use this whenever a judge's gate-by-gate penalty call needs entering or fixing, instead of typing a single total penalty number.

[[_TOC_]]

##1. Open the Gate Editor
In the [Class Work Area](../Canoe123-User-Interface/Race-&-Results/Class-Work-Area.md) results grid, start editing the competitor's **Pen** (total penalty), **Last clean gate**, or **NrFlt** (number of faulted gates) cell — editing any of these three columns pops the Gate Editor open automatically, positioned under the cell, with the cursor already on the first empty gate. (It won't open if the unit is locked/read-only — check the unit's status first.)

##2. Enter penalties gate by gate
Type left to right, one code per gate:

|**type**|**meaning**|
|--|--|
|`0` or `O`|clean, no penalty|
|`2`, `4`, `6`, or `N`|touch-type penalty|
|anything else|missed/major penalty (typically scored as 50)|

Use **Left/Right arrow** to move between gate cells. Column headers are colour-coded to the course — green for upstream gates, red for downstream gates — so you can cross-check against the judge's paper sheet as you go.

##3. Team races
For a team entry, the editor shows four rows: a combined **Team total** plus one row per team member. Enter each member's gates in their own row — the team total updates automatically as you go, you don't edit it directly.

##4. Close it out
Press **Escape**, or click away, to close the editor. There's no separate save step — the results grid's Pen/Last clean gate/NrFlt/Gates fields are rewritten live as you type, so once you close the editor the correction is already applied.
