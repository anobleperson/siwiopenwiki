#How to build a start list
Use this once your classes and schedule exist, to get real competitors into a race unit with bibs and start times assigned.

[[_TOC_]]

##1. Get participants into the system
You have three options, and can mix them:
- **Enter them by hand** under **Event → Participants** — see [Participants](../Canoe123-User-Interface/Event/Participants.md).
- **Import from ICF** using the **Import Entries from ICF** button on the Participants toolbar.
- **Paste from a spreadsheet** under **Event → Import** — paste data from a federation's spreadsheet into the grid, use the **Column Tools** dropdown to clean it up (case transforms, splitting on spaces, filling empty cells), then either **Save to Participants** (start list generated later) or **Save to Start List** (generates it immediately). See [Import](../Canoe123-User-Interface/Event/Import.md).

Team entries use the same screen, filtered — see [Teams](../Canoe123-User-Interface/Event/Teams.md).

##2. Generate the start list
Under **StartList**, pick the class/race in the navigation tree, then press **Generate Start List**. If you need more control than the default, the **Tools** dropdown on that screen offers generating by category, by result view, reassigning bibs by start order, reversing start order, and recalculating start times — see [Start Lists](../Canoe123-User-Interface/Start-Lists.md) for the complete list.

##3. Mind fixed vs. relative start times and bibs
On the [Schedule](../Canoe123-User-Interface/Event/Schedule/General.md), each race's start time and first bib number are either **fixed** or **relative** (`+m:ss` / `+bib`). If they're relative, you must build start lists in chronological order — building a later race's start list before an earlier one's is what actually calculates a correct time/bib for it. If you later add or remove a competitor from an earlier start list, remember to recalculate downstream races too; this is an easy step to forget.

##4. Insert breaks or custom intervals
If you need a longer gap partway through a start list (a break after a particular starter, say), use the custom interval field at the bottom of the Start Lists toolbar — enter the interval and use **add**/**remove** at the selected point, rather than trying to edit individual start times by hand.

##5. Lock it in
When the start list is ready, set its **Status** to **Start List** — this locks it against accidental changes (automatic bib/time recalculation stops touching it). This is the same status value used on the [Class Work Area](../Canoe123-User-Interface/Race-&-Results/Class-Work-Area.md) — see [Race Status and the Results Pipeline](../Explanation/Race-Status-and-the-Results-Pipeline.md) for how that status value is used all the way through to Official results.
