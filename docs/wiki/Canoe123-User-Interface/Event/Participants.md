#Participants
The list of individual entries for the event, shown in the Participants tab. This same grid is also used for [Teams](Teams.md) (just filtered differently) and for the [Import](Import.md) workflow's final destination.

##Layout

- Main grid of participants, with a details/properties sub-grid for the highlighted entry.
- An **Archive** side-panel — not a holding area for removed participants, but a tool for importing athlete records from an external archive file, either downloaded from the ICF web service or opened from a local file; toggled open with the **Archive** button. See **Archive panel** below.

##Archive panel
Distinct from the [Import tab](Import.md) (paste-from-clipboard) and from **Export CSV** below (which has no matching import).

- **Open Archive** — loads athlete records from a local file (`.csv` or `.xml`).
- **Get ICF Archive** — downloads the current athlete archive from the ICF web service (requires internet) and reloads it.
- **Add selected items to Participants** — brings the highlighted archive row(s) into the event's Participants list.

If no archive is loaded yet, the panel shows a message prompting you to use "Open Archive" or the ICF Online Synchronisation first.

##Toolbar
|**control**|**description**|
|--|--|
|**Reports** ▾|Dropdown: **List of Countries/Clubs**, **Entry List by Classes**, **Entry List by Countries**, **Entry List by Clubs**, **Entries Summary**.|
|**Delete**|Delete the selected participant(s).|
|Status label|Shows participant status/count.|
|**Archive**|Shows/hides the Archive side-panel — see **Archive panel** above.|
|**Tools** ▾|Dropdown: **Build Team Ranking by Average of Member's Ranking**, **Export CSV** — a one-way report export (see note below).|
|**Import Entries from ICF**|Despite the name, imports **ODF XML files** (as downloaded from the ICF Sport Data Platform), not a live database. Select both `DT_PARTIC` and `DT_PARTIC_TEAMS` together. It imports individuals and teams for classes that have an ICFEventCode set; existing entries are skipped, not updated. See [Import Teams](../../How-To-Guides/Import-Teams.md).|
|**Search World Ranking**|Looks up a participant's ICF world ranking.|

##Export CSV has no matching import
**Export CSV** (under **Tools**) produces a reporting-oriented CSV (e.g. for opening in Excel) — it is not a backup or round-trip format. There is no import anywhere in Canoe123 that reads this file back in. If you need to get participant/entry data back into Canoe123, use the [Import](Import.md) tab, the ODF import (**Import Entries from ICF**) or another supported import path instead — don't rely on this export as a way to save and restore participant data.
