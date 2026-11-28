#Data exchange
Import/export with two specific external timing systems — not a generic data-exchange concept:

|**system**|**direction**|**what it does**|
|--|--|--|
|Swiss Timing|Import|Import a startlist from a Swiss Timing-format file|
|FFCanoe (French Canoe Federation)|Import & Export|Import/export entries or results in the FFCanoe exchange format, with a file-header field shown on screen|

##FFCanoe PCE file import
**Where:** the **FFCANOE PCE FILE IMPORT/EXPORT** box → **Import PCE File**.

- Reads a `*.pce` file (semicolon-delimited). Only the lines under the `[resultats]` header are read.
- Asks **Import also 2nd Run** and **Import Class and Sub-Categories** (Yes/No) first.
- Imports **every** line in the file; there is no event picker.
- A crew-size column of `3` makes a K1/C1 **team** and `6` makes a C2 team. The team name is taken from the club, and three new member entries are created (`{id}-1/-2/-3`). These are not linked to the athletes' existing individual entries.
- Also adds each entry to the start list of the first scheduled race for its class (and the 2nd run if chosen), with the bib and start time from the file.
- Only adds; never overwrites. **Don't import the same file twice**: a duplicate member entry stops the import partway through. See [Import Teams](../../How-To-Guides/Import-Teams.md).

##Swiss Timing start-list import
Imports individual entries only. It has no team support.
