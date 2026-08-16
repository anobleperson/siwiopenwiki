#How to publish and close out results
Use this once a class's results are ready to go out — printed, published online, and rolled up into event-level standings.

[[_TOC_]]

##1. Set the status to Official
On the [Class Work Area](../Canoe123-User-Interface/Race-&-Results/Class-Work-Area.md) toolbar, set **Status:** to **Official** once you're satisfied the results are correct and complete (no unresolved [missing bibs](Handle-a-Missing-Bib.md), all penalties entered). Official results are locked against further changes — if you need to change something afterwards, you'll set the status to **Revised** instead. See [Race Status and the Results Pipeline](../Explanation/Race-Status-and-the-Results-Pipeline.md).

##2. Print reports
From the **Reports** dropdown on the Class Work Area toolbar, pick the report you need — **Run Results**, **Total Results**, **Race Analysis**, and 10 others are available, see [Reports](../Canoe123-User-Interface/Race-&-Results/Reports.md) for the full list. Where a report actually goes (screen preview, printer, or export) is set by the **Report output** dropdown in the [status bar](../Canoe123-User-Interface/General.md) at the bottom of the main window.

##3. Publish live, if you're using it
If your event is publishing live results, use the **Live Internet** dropdown on the main toolbar (**Init Live Internet**, **Update Complete Data**, **Reindex Printed Reports**) — see [General](../Canoe123-User-Interface/General.md) for the toolbar and [Config → Settings → Live Internet](../Canoe123-User-Interface/Config/Settings/Live-Internet.md) for where the server/URL are configured. The older **Traditional Live Internet** and **CIS** dropdowns are separate, legacy publishing paths still present on the toolbar — CIS in particular is deprecated (built on Microsoft Silverlight) but still has an active menu entry. **Web Scoring** is not currently supported at all — the feature exists in the UI but the backing server was decommissioned.

##4. Roll up team, nation/club, and point-table results
If your event needs these:
- [Team Results](../Canoe123-User-Interface/Race-&-Results/Team-Results.md) — calculates team results from the individual results of checked competitions/classes, using whatever averaging/summing rule and point table you configure.
- [Nation/Club results](../Canoe123-User-Interface/Extra/Nation_Club-results.md) — a similar but separate calculation, grouped by nation or club rather than by team roster.
- [Point tables](../Canoe123-User-Interface/Extra/Point-tables.md) — the formula tables that convert times into points, if either of the above use points rather than raw times.

##5. Generate event-level standings
Once the classes that feed them are official: **Medal standings** (medal count per nation/club) and **Medallists by Event** (who won what, per class) are both generated the same way as any other report — see [Medal standings](../Canoe123-User-Interface/Extra/Medal-standings.md) and [Medallists by Event](../Canoe123-User-Interface/Extra/Medallists-by-Event.md).

##6. Back up
Use **WRITE BACKUP** on the main toolbar to save a backup of the finished event — see [General](../Canoe123-User-Interface/General.md).
