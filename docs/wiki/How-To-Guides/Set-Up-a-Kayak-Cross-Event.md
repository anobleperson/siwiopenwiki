#How to set up a Kayak Cross event
Use this before race day to build a Kayak Cross schedule that qualifies the right athletes out of the Time Trial and seeds the bracket. Once the schedule is working, see [Run a Kayak Cross Heat](Run-a-Kayak-Cross-Heat.md) for timing the heats themselves.

##1. Choose the Time Trial discipline
In [Schedule](../Canoe123-User-Interface/Event/Schedule.md) there are three Time Trial disciplines for Kayak Cross. They are not interchangeable:

|**Discipline**|**Use it when**|**Qualified flags**|
|--|--|--|
|**Time Trial (Kayak Cross)**|There is **one** qualification run (official ICF format).|Canoe123 marks the top N as **Q** using the **Qual.** number on the Time Trial row, plus any extra places from the per-nation quota.|
|**Time Trial 1 / Time Trial 2 (Kayak Cross)**|There are **two** qualification runs and the better run counts (French format). Always use them as a pair.|The individual runs are not flagged by the Time Trial qualification logic. The bracket is seeded from the combined (best-of-two) result when the first bracket round's start list is generated.|

Don't mix **Time Trial** with **Time Trial 1/2** for the same class.

##2. Add the next round for the same class
Canoe123 has no "next phase" field to fill in. It works out which round follows the Time Trial by looking for another schedule row with the **same Class**, in this order:

1. **Heats (Kayak Cross)** (1/8 finals), if one exists for that class
2. otherwise **Quarterfinals (Kayak Cross)**, if one exists
3. otherwise **Semifinals (Kayak Cross)**

> **⚠ No next round means nobody qualifies**
>
> If none of those rows exists for the class, for example a schedule of only *Time Trial → Final → Event Result*, the Time Trial has no next phase. Canoe123 then silently skips qualification and **no one is marked Q**, whatever is in **Qual.** The Final is never picked as the Time Trial's next round, even when it's the only other round.
>
> For a small test with one heat of 4, schedule *Time Trial → Semifinals → Final → Event Result*.

Check the **Class** column carefully. A next-round row with a blank or different class is not found.

##3. Set Qual. on the Time Trial
Enter the number of athletes who go through to the bracket in **Qual.** on the **Time Trial** row (typically 32, 24 or 16, or 4 for a one-heat test). See [Schedule → Kayak Cross](../Canoe123-User-Interface/Event/Schedule/Kayak-Cross.md) for the supported progression paths.

How the flags appear during the Time Trial:

- The **Q** flags are recalculated every time a result is saved. If you change the schedule after results exist, re-save a result to refresh them.
- Athletes who haven't run yet are counted as possible qualifiers. Athletes just inside the cut-off stay unflagged until enough of the field has finished that their place is certain, so few or no **Q**s may show early in the run.
- If several nations are entered, the per-nation quota can add qualifiers beyond the **Qual.** number.

##4. Plan for bib renumbering at the first bracket round
> **⚠ Athletes get new bibs when the bracket is generated**
>
> When you generate the start list for the **first** bracket round (Heats, Quarterfinals or Semifinals) from the Time Trial, Canoe123 **assigns every qualifier a new bib equal to their seed**:
>
> `new bib = (First on the bracket round's row − 1) + Time Trial seed`
>
> - With **First** blank on that row, the Time Trial winner gets bib **1**, second gets bib **2**, and so on.
> - With **First** set to e.g. **101**, the bibs become **101, 102, 103, …** in seed order.
> - The same happens with Time Trial 1/2.
> - **Later rounds keep their bibs.** Generating Semifinals from Quarterfinals, or the Final from Semifinals, copies the bibs from the previous round. Only the first bracket round renumbers.
>
> There is no option to keep the Time Trial bibs. Plan for it:
>
> - Hand out bibs (or bib covers) by **seed** after the Time Trial and before the first bracket round. Alternatively, set **First** on that round so the new numbers can't be confused with the Time Trial bibs.
> - Tell the start, finish and judging teams before the bracket starts that bibs change after the Time Trial.
> - Print the bracket start list (**Cross Bracket** report) after generating it, so officials can match names to the new bibs.

##5. Generate the bracket start list
After the Time Trial is complete and the **Q** flags are correct, build the first bracket round's start list as described in [Build a Start List](Build-a-Start-List.md). Qualifiers are placed into heats of four using standard bracket seeding (for example 1, 4, 5, 8 / 2, 3, 6, 7 for an 8-athlete bracket), and each athlete's lane colour (Red/Green/Blue/Yellow) is set from that seeding.

---
_Related: [Schedule → Kayak Cross](../Canoe123-User-Interface/Event/Schedule/Kayak-Cross.md) · [Run a Kayak Cross Heat](Run-a-Kayak-Cross-Heat.md) · [Kayak Cross timing](../Canoe123-User-Interface/Race-&-Results/Kayak-Cross-Timing.md)_
