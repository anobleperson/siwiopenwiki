#How to handle a missing bib
Use this when a bib number that should have produced a result hasn't — a boat that never registered a finish (still on course, retired without telling anyone, or a timing miss) — before you finalise a class's results.

[[_TOC_]]

##1. Check the Missing Bibs list
Go to **Extra → Missing bibs**. This grid lists bib numbers Canoe123 expects a result for but hasn't gotten one — see [Missing bibs](../Canoe123-User-Interface/Extra/Missing-bibs.md).

##2. Investigate before you touch anything
For each missing bib, check the [On-Course](../Canoe123-User-Interface/Race-&-Results/On-Course.md) timing log and the [Class Work Area](../Canoe123-User-Interface/Race-&-Results/Class-Work-Area.md) grid:
- Is the boat still shown as on-course, waiting for a finish impulse? It may genuinely still be on the water, or a finish impulse was missed.
- Did a double-touch on a beam produce two impulses, with the wrong one assigned? Use **Recover Impulse** in the timing log to reassign the correct one to the paddler.
- Was the paddler never put on course at all (a start impulse was missed or a manual start entry wasn't made)?

##3. Resolve it
Depending on what you find: reassign the correct impulse, manually enter/correct a start or finish time, or mark the competitor DNS/DNF/DSQ as appropriate for the class's discipline. Once the bib has a proper result (or a proper non-finish status), it should drop off the missing-bibs list on its own.

##4. Clean up the list
Once you've confirmed a missing-bib entry no longer needs attention, select it and press **Delete** to remove it from the list — this only removes the tracking entry, it doesn't touch the athlete's actual result.

##5. Do this before going Official
Check the Missing Bibs list is empty (or that every remaining entry is genuinely accounted for) before setting a class's status to Official — see [Race Status and the Results Pipeline](../Explanation/Race-Status-and-the-Results-Pipeline.md) for why status matters here.
