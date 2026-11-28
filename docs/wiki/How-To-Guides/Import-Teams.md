#How to import teams
Use this when you need team entries (for example K1M x 3 teams) in Canoe123 for a team race. In Canoe123 a team is one entry marked as a team. It has a team name and links to its three member boats (**Member 1**, **Member 2**, **Member 3**). The members are normally the athletes' own individual entries.

**The Import tab (copy/paste) cannot create teams.** Use one of the three options below.

|**option**|**where**|**best for**|
|--|--|--|
|1. ODF import|Event → Participants → **Import Entries from ICF**|ICF ranking events where the individuals were also imported from the same ODF files|
|2. PCE file import|Event → Data exchange → **FFCANOE PCE FILE IMPORT/EXPORT** → **Import PCE File**|Importing teams and their start list in one go from a PCE file|
|3. Enter teams by hand|Event → **Teams**|A handful of teams, or when the individuals came in by copy/paste|

##Which option should I use?

- **You have ODF files from SDP, and the individuals were imported from them too:** use **ODF import**. It can be re-run safely and it links each team to the athletes' existing individual entries.
- **Your individuals came from copy/paste:** ODF import can't link the members (see below), so its main advantage is gone. For a few teams, **enter them by hand**. For a lot of teams, a **PCE file** is quicker, as long as you import it only once.
- **You need to change a crew after importing:** neither import updates an existing team. Edit it in the **Teams** screen.

##Before you start (all options)

1. Create the **team class** in [Classes](../Canoe123-User-Interface/Event/Classes.md). For ODF import, its Class-Id must **end in `T` or `x3`** (for example `K1MT`), or Canoe123 treats it as an individual class.
2. Add the team races to the [Schedule](../Canoe123-User-Interface/Event/Schedule.md). Only these disciplines are team races: `TSR`, `TR1`, `TR2`, `TCL`, `TS1`, `TS2`, `TSF`, `TFI`.
3. Choose how team members' bibs are shown under [Properties](../Canoe123-User-Interface/Event/Event-data/Properties.md) → **Teams Bibs**. See **Team member bibs** below.

##Option 1: ODF import ("Import Entries from ICF")
Despite its name, the **Import Entries from ICF** button on the [Participants](../Canoe123-User-Interface/Event/Participants.md) toolbar imports **ODF XML files**, as downloaded from the ICF Sport Data Platform (SDP).

1. Make sure the team class has its **ICFEventCode** set in [Classes](../Canoe123-User-Interface/Event/Classes.md) (for example `SLM004`). The code is built from "SL" (or "WC" for wildwater) + gender + the event number in the ODF file.
2. Press **Import Entries from ICF**. A message reminds you to select both files.
3. In the file dialog, select **both** files together: `DT_PARTIC` and `DT_PARTIC_TEAMS`. The file with "TEAM" in its name is used as the teams file. Selecting only one file gives "You must select 2 files!".

**Importing just one event.** There is no event picker. But the import only brings in entries for classes that have an **ICFEventCode** set. Entries for every other event in the file are ignored. To import *only* the teams:

- Set the ICFEventCode on the team class.
- If you want to be certain nothing else is touched, clear the ICFEventCode on the other classes before importing and put the codes back afterwards. This is usually unnecessary, because existing entries are skipped anyway (see the next point).

**Does it overwrite existing entries?** No. The import only adds entries and never deletes anything.

- A team that already exists (same team code) is **skipped, not updated**. The same applies to individual entries.
- So it is safe to run again, but it cannot refresh a crew that has changed. Fix those in the [Teams](../Canoe123-User-Interface/Event/Teams.md) screen.

**How members are linked.** Each member is matched to an existing entry whose ID starts with that athlete's ICF code. Individuals imported by ODF get IDs like `{ICF code}.{class}`, so the match works when the individuals were also imported from ODF.

If no matching entry exists (for example because the individuals were pasted in through the Import tab and have internal IDs), the import creates a **new member entry in class `NA`** instead. The team then isn't linked to the athlete's real individual entry. That matters for the **Team Members keep their numbers from their individual race** bib option.

**Start list.** ODF import doesn't appear to create start lists, so build the team start list afterwards as normal ([Build a Start List](Build-a-Start-List.md)).

##Option 2: PCE file import
**Where:** Event → [Data exchange](../Canoe123-User-Interface/Event/Data-exchange.md) → **FFCANOE PCE FILE IMPORT/EXPORT** box → **Import PCE File**.

**The file:**

- It must be a `*.pce` file, semicolon-delimited.
- Only the lines under the `[resultats]` header are read.
- Each line has a crew-size column. A value of `3` makes a K1/C1 team and `6` makes a C2 team.
- The team name is taken from the club, and the member names come from fixed columns on the same line.

**What happens when you import:**

1. Two questions are asked first: **Import also 2nd Run** and **Import Class and Sub-Categories** (Yes/No).
2. Every line in the file is imported. There is no event picker, so to import just the teams, give it a file containing only the team lines.
3. Each team is created along with **three new member entries** (IDs `{team id}-1`, `-2`, `-3`). The members are **not** linked to the athletes' existing individual entries.
4. Each entry is also added to the **start list of the first scheduled race for that class** (and to the 2nd run if you answered Yes), using the bib and start time in the file.

**Does it overwrite existing entries?** No, it only adds. But **don't import the same file twice**:

- A team that already exists is skipped without any message.
- Its member entries are added *before* the team. On a second import, the first member entry that already exists **stops the whole import at that point**. Entries added before that point stay, and the rest of the file is not read.
- To redo a team, delete the team **and** its three member entries first, then import again.

##Option 3: Enter teams by hand

1. Open Event → **Teams**. This is the [Participants](../Canoe123-User-Interface/Event/Participants.md) grid filtered to teams, with **Family Name** relabelled **Team Name**. New rows are automatically marked as teams.
2. For each team, enter the **Team Name**, **Ctry.** and **Class**.
3. Pick **Member 1**, **Member 2** and **Member 3** from the dropdowns, which list every entry in the event.
4. Optionally use **Tools → Build Team Ranking by Average of Member's Ranking** to set a seeding ranking from the members' rankings.

##Why copy/paste (the Import tab) can't do teams

- The [Import](../Canoe123-User-Interface/Event/Import.md) column labels are all individual fields. There is no "team" label and no Member 1–3 label.
- Every pasted row is saved as an individual boat (or a C2 crew).
- The **Group1–Group4** labels look like they could group boats into teams, but their values are read and then thrown away.
- You can't change a pasted entry into a team afterwards either. The Teams screen shows only entries that are already teams, and the "is team" flag isn't shown in the Participants grid.

##After importing

1. Check the teams and their members under Event → **Teams**.
2. Build the team race's start list. Only team entries are used for a team race, and their members are copied onto each start-list row. Members can be changed per race in the start list's **Members** columns.

###Team member bibs
When a team bib is set on the start list, the three member bibs are filled in according to **Teams Bibs** in [Properties](../Canoe123-User-Interface/Event/Event-data/Properties.md):

|**option (on screen)**|**team bib 7 gives**|
|--|--|
|Team Members have same number as team with A, B and C (default for new events)|7A, 7B, 7C|
|Team 1 uses 1,101,201, Team 2 uses 2,102,202, ...|7, 107, 207|
|Team Members keep their numbers from their individual race|each member's bib from their earlier individual race (needs members linked to their individual entries)|
|Assign Team Member Bibs Manually|you type them in|

Judges' scoring devices use these member bibs to tell which boat a penalty belongs to. See [Teams](../Canoe123-User-Interface/Event/Teams.md) for how team runs are timed and scored.

##Things to know

- The Swiss Timing start-list import ([Data exchange](../Canoe123-User-Interface/Event/Data-exchange.md)) has no team support.
- **Team Results** (Race & Results) is a nation/club ranking calculated from *individual* results. It is not the result of a team race. See [Nation/Club Results vs. Team Results vs. Point Tables](../Explanation/Nation-Club-Results-vs-Team-Results-vs-Point-Tables.md).

---
_Behaviour on this page has not yet been confirmed in the running application._
