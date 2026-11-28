#Teams
Not a separate screen. Selecting **Teams** from the menu opens the same [Participants](Participants.md) grid, filtered to show team entries instead of individual entries. In this view:

- the "Family Name" column is relabelled **Team Name**
- the given-name, second-name, birthdate and year columns are hidden
- **Member 1**, **Member 2** and **Member 3** columns appear. Each is a dropdown listing every entry in the event.

New rows added here are automatically marked as teams. See [Participants](Participants.md) for the toolbar and layout, which are identical. **Tools → Build Team Ranking by Average of Member's Ranking** is offered in this view.

##What a team is
A team is one entry marked as a team, with a team name (usually the nation), a class and links to its three member boats. The members are normally the athletes' own individual entries, so a team doesn't hold its own copy of their names.

##Getting teams in
Teams can be entered here by hand, or imported with the ODF import (**Import Entries from ICF**) or the PCE file import. **The Import tab (copy/paste) cannot create teams.** See [Import Teams](../../How-To-Guides/Import-Teams.md) for the options, where the buttons are, and how each one handles existing entries.

##Team races
Only these schedule disciplines are team races: `TSR`, `TR1`, `TR2`, `TCL`, `TS1`, `TS2`, `TSF`, `TFI`.

- **Start list.** Only team entries are used to build a team race's start list, and each team's members are copied onto its start-list row. In later rounds the members carry forward from the previous round. The start list shows a **Members** column group for team races, so a crew can be changed for each race.
- **Member bibs.** When the team bib is set, the three member bibs are filled in according to **Teams Bibs** in [Properties](Event-data/Properties.md): `7A/7B/7C`, `7/107/207`, each member's bib from their individual race, or entered manually.

##How a team run is timed
The team is timed exactly like a single boat. There is no separate team timing mode.

- The whole team is **one** entry on course, under the team bib. The On-Course list shows the three boats separately (for example `7-1 7A`, `7-2 7B`, `7-3 7C`) for reference.
- The run has **one start time and one finish time**, and the run time is simply finish minus start.
- Every timing impulse is still written to the Impulses tab and the log, but only one start and one finish are used for the team:
  - **Photocell channel timing:** the first start impulse becomes the team's start, and the start channel moves straight on to the next bib waiting to start. The second and third boats' start impulses therefore go to the **next team in line**. Likewise, after the first finish impulse, later finish impulses go to the next team on course. The timekeeper must keep the extra boats' impulses off the channel, for example with manual triggering or the photocell filter (which only accepts a cell impulse within about 1 second of a manual button press), or reassign them afterwards in the Impulses grid.
  - **Bib-tagged timers** (TIMY stop, TDC8000, REI2, Splitmaster): the impulse goes to the bib it is tagged with, and a later impulse for the same bib overwrites the earlier one.
- Canoe123 doesn't record each boat's start or finish separately, and doesn't check the gap between the boats (for example a team finish-window penalty). Any such rule has to be applied manually.

##How team penalties are scored
- Judges score **each boat separately**. The scoring device works out the boat from the member bib: an `A`/`B`/`C` suffix means boat 1/2/3, and with the `1/101/201` scheme, under 100 is boat 1, 100–199 boat 2, and 200+ boat 3.
- The team's penalty at each gate is the **sum of the three boats' penalties** at that gate. If any boat is still unscored at a gate, the team's gate stays blank. That holds back the total until all three are in, unless "calculate rank if penalties incomplete" is turned on.
- The result keeps both the team totals and each boat's penalties. The [Gate Editor](../Race-&-Results/Gate-Editor.md) opens a team run as one row per boat plus a totals row.

##Not the same as Team Results
**Team Results** under Race & Results calculates nation/club standings from *individual* results. It is not the result of a team race. See [Nation/Club Results vs. Team Results vs. Point Tables](../../Explanation/Nation-Club-Results-vs-Team-Results-vs-Point-Tables.md).

---
_Team timing and scoring behaviour on this page has not yet been confirmed on timing hardware._
