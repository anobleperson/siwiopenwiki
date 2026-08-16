#How to schedule a re-run
Use this when a competitor needs to re-do their run — after a technical fault, an interruption, or an equipment failure that isn't their responsibility.

[[_TOC_]]

##1. Check the unit's status first
Re-Run is only available while the unit's status is **before Official** (Scheduled, Start List, Delayed, In Progress, or Unofficial — not Official). If results have already gone Official, you'll need to revise the status first — see [Race Status and the Results Pipeline](../Explanation/Race-Status-and-the-Results-Pipeline.md).

##2. Open the Re-Run wizard
In the [Class Work Area](../Canoe123-User-Interface/Race-&-Results/Class-Work-Area.md) results grid, select exactly one competitor, then choose **Re-Run** from the **Edit** dropdown. This immediately reserves a next-run schedule slot for them, even before you fill anything in — so opening the wizard is not fully undo-free, even if you don't schedule anything.

##3. Fill in the re-run details
- **Re-Run Start Time** — the clock time (`hh:mm:ss`) their re-run should start at.
- **Use TVS Channel** — leave this on the default (`1 Odd`) unless your event still uses the legacy TVS video workflow; most events today don't.

##4. Confirm
Press **DELETE EXISTING RESULT AND SCHEDULE RE-RUN**. You'll be asked to confirm — saying Yes deletes the competitor's current result, applies your entered start time (adjusted for any active start-clock delay), recalculates the unit's results, and rebuilds the start clock's start list. Saying No closes the wizard without making changes.

If you decide not to schedule anything at all, press **CLOSE** instead — the reserved next-run slot from step 2 is left in place either way, so you can always come back and use it.
