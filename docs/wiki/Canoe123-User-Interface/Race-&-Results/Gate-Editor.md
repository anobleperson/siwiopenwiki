#Gate Editor
A popup grid for entering or correcting a competitor's penalty gate-by-gate, instead of typing a single total into the results grid. It opens automatically over the [Results](Class-Work-Area.md) grid — it is not a permanently visible panel.

##When it appears
The Gate Editor pops up only when you start editing one of three columns in the results grid: **Pen** (total penalty), **Last clean gate**, or **NrFlt** (number of missed/faulted gates). Editing any other column edits that cell normally. It will not open at all if the unit (heat/run) is locked/read-only.

It appears positioned directly under the cell you were editing, sized to fit its rows, and takes focus immediately with the cursor placed on the first empty gate cell (so you can just start typing penalty codes left to right).

##Layout

- **Individual race:** one row, one column per gate on the course (up to 30 gate columns exist in the grid, but only as many are shown/unhidden as the course actually has — see [Course Data](../Event/Event-data/Course-Data.md)).
- **Team race:** four rows — a combined **Team total** row plus one row each for the three team members. Editing a member's gate automatically sums that gate across the three members back into the team row, so the combined total stays correct without having to edit it directly.

Column headers show the gate numbers/labels from the course setup, colour-coded to match how the gate is set on the course: **green header = upstream gate**, **red header = downstream gate**.

##Entering penalties
Each gate cell takes a short code; the cell's background colour reflects what you entered:
|**you enter**|**colour**|**meaning**|
|--|--|--|
|`0` or `O`|green-yellow|clean, no penalty|
|`2`, `4`, `6`, or `N`|yellow|touch-type penalty|
|anything else (non-blank)|light coral|missed/major penalty (typically scored as 50)|

##Closing / writing back
Press **Escape**, or click away to deactivate the results cell, to close the editor — it hides itself and returns focus to the results grid. **Left/Right arrow** move between gate cells within the editor. As you edit gate cells, the corresponding results-grid fields are rewritten live, and — depending on whether you originally opened the editor from Pen, Last clean gate, or NrFlt — that originating cell (and the other two, plus the list of faulted gates) is recalculated and pushed back automatically. There's no separate "save" step; the results grid is updated as you type.
