For Wild Water certain disciplines are related to each other.
To be very flexible the algorithm searches for related disciplines of the same class. Imagine you want to generate a Final Startlist, so the program looks for a existing phase result before, either a Semifinal, or a heat run etc. The number of qualifiers depending on the discipline can be set either on the phase itself or before, depends on the specific case.
There are supported progression paths, but still some other combinations could still run with some workarounds (Final B without Semifinal B etc.).
Setting a custom title a certain format could be used hiddenly, so a Heat+semifinal could be used for a Heat+Final format, renaming the semifinal, with the progression format of Heat+semifinal. Another example is , to use a semifinal+final progression system, renaming the semifinal as Heat run. 

Here the supported paths of the discipline combinations, top to bottom is progression order.

#info, for schedulereport informations
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|info|inserts a information line on the printed schedule, can be used to show for example indicating a lunch break, coursesetting times etc.|||

#**Heat1+Heat2+Final**, official ICF format as of 2025 
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Heat 1 (WW Sprint Qualification Run 1)|First Heat run, number of direct qualifiers to Final|5||
|Heat 2 (WW Sprint Qualification Run 2)|Second Heat run, number of qualifiers to fill up Final|10/7/5|create startlist with or without DNS, same startorder as run 1|
|Final (WW Sprint)|Final run|15/12/10||
|Event Result (WW Sprint)|Event Result is build out of Heats and Final results|||

#**classic race**, official ICF format as of 2025
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Classic Race|A single run|||

#**Team sprint**
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Teams Sprint - 1st Run|standalone run|||
|Teams Sprint - 2nd Run|standalone run|||

Also Canoe Slalom disciplines with their progression format can be used for Wild Water events. For Forerunner races a `Single Run` for example.

#Other Wild Water disciplines — not previously documented, lower confidence
Three more disciplines exist that appear to be Wild Water-related (they're associated with Classic Race, 1st Run, and 2nd Run (Better Run Scored) rather than with any Canoe Slalom or Rafting discipline), but no operational documentation was found for them. Not confirmed against a live screenshot or a rules document:

|**discipline**|**description**|
|--|--|
|Non Stop|Likely a non-stop race variant of Classic Race (name only, not confirmed).|
|Superfinal|Associated with "2nd Run (Better Run Scored)" — likely a decisive final run in a two-run format (name only, not confirmed).|
|(unlabeled)|Has no caption anywhere in the app. Associated with Classic Race — possibly a "Team Classic" variant, but this is a guess, not a confirmed fact.|

#Classes for Wild Water races
**Add ICF default classes** ([Tools](../Classes/Tools.md)) does not add any Wild Water classes, so add them yourself on [Classes](../Classes.md). The Class-Id can be anything; the convention used in the Siwi event templates is:

|**Class-Id**|**Class**|**Long Title**|**categories**|
|--|--|--|--|
|MWC|Men's Wildwater|Men's Wildwater|none|
|WWC|Women's Wildwater|Women's Wildwater|none|

- No age categories are defined, so every paddler races in the open class and the Category is left blank on import. Add categories on [Classes](../Classes.md) if an event needs age results.
- The same templates also carry `MC2`/`WC2` (same-gender C2) alongside `XC2` (mixed C2), which the ICF default classes don't include.

##Importing Wild Water entries from JustGo
The Siwi importer (JustGo attendee CSV → Canoe123 participants import) maps a JustGo event entry of **Wildwater Event** (or **Wildwater**) to `MWC`/`WWC` by gender, and **Kayak Cross** to `MX1`/`WX1`. Team events (**K1 Teams Event**, **C1 Teams Event**) are not imported — the team member answers on the JustGo form are free text, so build those teams by hand (see [Import Teams](../../../How-To-Guides/Import-Teams.md)).
