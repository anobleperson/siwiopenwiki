#Team Results
Calculates team results — distinct from [Point tables](../Extra/Point-tables.md), which only defines the scoring formulas team results are calculated with.

##Layout

- Previous/current/next navigation across defined team results (same style as the Point Tables editor).
- **Title:** a title field for this team result.
- A checkbox tree for selecting which competitions/classes feed into this team result, with a **Select All** button that checks every competition/class in the tree in one click. Checking a parent node also checks all of its children.
- **Reports** dropdown (right-aligned toolbar item) → **Print Team Result**.

##Calculation options
A sentence-style row of settings that together define how the team result is built:

"**Use** [`All` / `Best`] **[count]** **of each** [`Country` / `Club` / `Country+Club`] **and build** [`Average` / `Sum` / `Average but remove best and worst` / `Sum but remove best and worst`] **using** [`Times` / `Points Table:` *(point table selector)*] **based on** [`Overall Result` / `Category Result`] **order** [`Ascending, order teams with required Number of members first` / `Ascending, order regardless of number of team members` / `Descending, order teams with required Number of members first` / `Descending, order regardless of number of team members`]."

In other words: choose whether to use all competitors from each country/club/country+club group or only the best N of them, how to combine their individual results into a team score (average or sum, optionally dropping the best and worst), whether to combine raw times or points-table points (and if points, which [point table](../Extra/Point-tables.md)), whether the individual results feeding the calculation come from the overall result or a category result, and how ties/incomplete teams should be ordered.

##Buttons

- **Calculate** — clears any previously calculated team results/members and rebuilds them from the checked competitions and the calculation options above.
- **Save Rank as Ranking in Team Ranking** (labelled "Save to Ranking" in the earlier pass — corrected caption) — per its tooltip, a function to build the start order for team runs using the individual-run results; the ECA (European Canoe Association) uses this mode for their championships. Not a generic "publish the team result" action as previously assumed.
