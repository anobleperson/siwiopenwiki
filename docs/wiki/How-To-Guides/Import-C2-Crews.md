#How to import C2 crews
Use this when you have C2 (two-person canoe) entries in a spreadsheet or an ICF entries file and want them in Canoe123 as crews. A C2 crew is one participant with a second crew member, so each crew needs both paddlers' names.

##Option 1: Paste from a spreadsheet (Event → Import)
This is the most flexible route. Lay your data out in one of two ways:

- **One row per crew.** Put the second paddler's name in extra columns on the same row. After pasting, assign those columns as **2nd Family Name** and **2nd G. Name**.
- **Two rows per crew.** Put the second paddler on the row directly below the first. Turn on the **2nd C2 Name in 2nd row** toggle on the Import toolbar *before* pasting. The first row's **Class** must contain "C2", "C 2" or "C-2" for the second row to be recognised as the partner.

Then:

1. Paste the data with **Paste Clipboard**.
2. Click each column header and assign its meaning. **Family Name** and **Class** are required.
3. Use **Column Tools** to tidy the data if needed (case, splitting on spaces, filling empty cells).
4. Press **Save to Participants** (start list generated later) or **Save to Start List** (generates it immediately, using Bib and Start Order if you assigned them).

Class names should match the classes in your event, for example MC2, WC2 and XC2. If **Category** isn't assigned, it is worked out from the class and birth year.

See [Import](../Canoe123-User-Interface/Event/Import.md) for the full list of column labels and paste-format rules.

##Option 2: Import from ICF
Press **Import Entries from ICF** on the Participants toolbar. Despite its name, this imports **ODF XML files** from the ICF Sport Data Platform: select both `DT_PARTIC` and `DT_PARTIC_TEAMS` together. Only classes with an **ICFEventCode** set in [Classes](../Canoe123-User-Interface/Event/Classes.md) are imported, and any C2 class (Class-Id containing "C2") comes in as crews. Columns are fixed by the ODF format, so there is nothing to map. Entries that already exist are skipped, not updated.

##Option 3: Swiss Timing start list
If your start list comes from Swiss Timing, use the Swiss Timing import under [Data exchange](../Canoe123-User-Interface/Event/Data-exchange.md). Check the imported C2 crews afterwards to confirm both paddlers came through.

##Things to know
- Entries exported with **Export Entries to CSV File** (Participants → Athlete Tools) are a report for Excel and **cannot be imported back** into Canoe123. To reuse the data, copy it from Excel and paste it into the Import tab.
- Duplicates (same family name, given name and class) are skipped on save, not overwritten.
- After importing, check the crews under [Participants](../Canoe123-User-Interface/Event/Participants.md) before building the start list — see [Build a Start List](Build-a-Start-List.md).
