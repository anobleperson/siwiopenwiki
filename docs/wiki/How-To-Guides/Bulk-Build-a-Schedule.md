#How to bulk-build a schedule
Use this to add races for every class in one go, instead of adding each race unit to the [Schedule](../Canoe123-User-Interface/Event/Schedule.md) by hand.

[[_TOC_]]

##1. Define your classes first
Bulk schedule-building works from your class list, so make sure [Classes](../Canoe123-User-Interface/Event/Classes.md) is set up first — either entered by hand or seeded with **Menu → Add ICF Classes**.

##2. Pick the bulk action that matches your format
Go to **Event → Schedule**, and use the **Tools ▾** dropdown:
- **Add Heats + Finals for all Classes** — the current (2025-on) ICF Ranking race format: one heat run plus a final, for every class at once.
- **Add 2 Runs for all Classes** — two independent runs per class.
- **Add 2nd Run for all selected races** / **Add 2nd Run for all races** — adds a second run to races that already exist, either just the ones you've selected or all of them.

If your event uses a progression format not covered by these bulk actions (Semifinals, Quarterfinals, Kayak Cross's Time Trial stages, etc.), add those phases individually — see [How Progression Formats Work](../Explanation/How-Progression-Formats-Work.md) for the supported paths per discipline.

##3. Get the order right
After a bulk add, use **Up**/**Down** to reorder rows by hand, or **Reorder by Start Times** to sort the whole schedule by absolute start time in one action (this won't work if you're using relative `+time` start times for continuous scheduling — see [Fixed vs. Relative Bibs and Start Times](../Explanation/Fixed-vs-Relative-Bibs-and-Start-Times.md)).

##4. Fine-tune individual races
Bulk actions get you the right rows quickly, but you'll still want to check each one's start time, bib numbers, and course assignment — see [Schedule → General](../Canoe123-User-Interface/Event/Schedule/General.md) for the full column reference.
