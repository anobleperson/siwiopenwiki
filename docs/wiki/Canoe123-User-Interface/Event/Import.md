#Import
A spreadsheet-style grid for pasting in and cleaning up entry data from an external source (e.g. a federation's own spreadsheet) before it becomes real Participants/Start List data. Includes a column-chooser to map pasted columns to Canoe123 fields.

##Toolbar
|**control**|**description**|
|--|--|
|**Delete**|Delete selected row(s).|
|**Paste Clipboard**|Pastes spreadsheet data from the clipboard into the grid.|
|**Column Tools** ▾|Dropdown: **Add Empty Column**, **Transform to UPPER case**, **Transform to Mixed Case**, **Fill Empty Cells with last value**, **Split on Space Character**.|
|**Add Row**|Adds a blank row.|
|**2nd C2 Name in 2nd row**|Toggle — for C2 (doubles) crews where the second paddler's name is on the row below rather than alongside.|
|**Save to Participants**|Saves the import to Participants only — the Start List will be generated later.|
|**Save to Start List**|Saves the import to Participants **and** generates the Start List directly.|

##Column labels you can assign
After pasting, click each column header to assign it a meaning from the dropdown. Available labels:

|**label**|**required**|**notes**|
|--|--|--|
|Family Name|**Yes**|Save is blocked if this or Class isn't assigned.|
|G.Name|No||
|2nd Family Name / 2nd G. Name|No|Second crew member, for C2/K2 boats.|
|Ctry.|No|Nation code.|
|Birthdate|No|Parsed leniently; if it doesn't parse, it's silently left blank rather than blocking the import.|
|Year of Birth|No|Alternative to Birthdate; used for category calculation if Birthdate is absent.|
|Club|No||
|Class|**Yes**|See C2 auto-detection below.|
|Category|No|If left unassigned, computed automatically from Class + birth year.|
|Id|No|Only used if the event's ID handling isn't set to internal/auto; otherwise an ID is generated automatically.|
|Bib\No.|No|Also becomes the Start List bib if saving to Start List.|
|Ranking|No||
|Start\Order|No|Only relevant when using "Save to Start List".|
|Group1–Group4|No|Offered in the list, but the values are read and then discarded. They are not saved anywhere, and they do **not** group boats into teams.|

##C2 (two-person crew) rows
If a row's Class value contains "C2", "C 2", or "C-2" **and** the **2nd C2 Name in 2nd row** toggle is on, the importer reads the *next* row's Family Name/Given Name as the second crew member and advances two source rows for that entry. The toggle is a prerequisite — set it before pasting data laid out this way.

##Paste format notes

- No header row is expected or auto-detected — every pasted row is treated as data; column meaning is assigned manually via the column choosers after pasting.
- Field delimiter: tab is always respected; semicolon is auto-converted to tab only if no tab is present anywhere in the pasted text; comma is only used if neither tab nor semicolon appears anywhere in the text. Don't mix delimiters within one paste.
- No CSV quoting is supported — a delimiter character embedded in a field will still split it.
- Malformed cells (e.g. an unparseable date) are silently left blank rather than blocking the row.
- Duplicate participants (matching Family Name + Given Name + Class) are skipped on save, not overwritten.

##Teams can't be imported here
The Import tab only creates individual boats (and C2 crews). There is no team column label and no Member 1–3 label, and nothing pasted here is marked as a team. A pasted entry can't be turned into a team afterwards either. To get teams in, use the ODF import, the PCE file import, or the Teams screen. See [Import Teams](../../How-To-Guides/Import-Teams.md).

##Other ways to import entries
|**import**|**where**|**file**|**teams?**|
|--|--|--|--|
|Import tab (this page)|Event → Import|Pasted from the clipboard|No|
|ODF import|Event → [Participants](Participants.md) → **Import Entries from ICF**|Two ODF XML files from SDP: `DT_PARTIC` and `DT_PARTIC_TEAMS`|Yes|
|PCE file import|Event → [Data exchange](Data-exchange.md) → **Import PCE File**|`*.pce` (FFCanoe format)|Yes|
|Swiss Timing start list|Event → [Data exchange](Data-exchange.md)|Swiss Timing start-list file|No|
|Archive|Event → [Participants](Participants.md) → **Archive** panel|Athlete archive (`.csv`/`.xml`) or ICF download|No|

The Import tab, ODF import and PCE import never overwrite an existing entry; duplicates are skipped. See [Import Teams](../../How-To-Guides/Import-Teams.md) for how the ODF and PCE imports handle existing entries and re-imports.
