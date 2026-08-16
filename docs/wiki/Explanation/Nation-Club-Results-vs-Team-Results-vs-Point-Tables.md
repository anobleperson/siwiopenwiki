#Nation/Club results vs. Team Results vs. Point tables
Three screens that all sound like they're about "team scoring," and are genuinely related, but answer different questions.

[[_TOC_]]

##Point tables: the shared conversion mechanism, not a result
[Point tables](../Canoe123-User-Interface/Extra/Point-tables.md) are editable, formula-based scoring tables — each has a description, a type, and a formula that converts a result (typically a time) into points. A point table isn't a result by itself; it's a building block that other calculations can optionally use, selected via a point table assigned to the competitor.

##Team Results: rosters you define
[Team Results](../Canoe123-User-Interface/Race-&-Results/Team-Results.md) calculates a result for actual team entries — you check which competitions/classes feed into it, then choose how to combine each team's members' individual results: use all members or just the best N, average or sum them (optionally dropping the best and worst), and score using either raw times or a point table. Use this when your event has real team classes/rosters and you're producing an official team result from them.

##Nation/Club results: an aggregate you calculate on the fly
[Nation/Club results](../Canoe123-User-Interface/Extra/Nation_Club-results.md) is a separate calculation, grouped by **nation or club** rather than by a defined team roster — you pick which competitions feed in, whether to group by nation or club, and how many of each group's best individual results count (**Number Best**). This is what you'd use for something like a nations cup standing, where there's no formal "team" entry, just an aggregate across however many individuals from the same country happened to compete. It has its own **Calc Nation Result** / **Save Nation Result to Team Ranking** actions, distinct from Team Results' Calculate/Save-to-Ranking — but note both ultimately write to the same Team Ranking destination.

##How they fit together
A typical setup: individual results feed into Point Tables (to get comparable scores across classes/disciplines), which then feed into either Team Results (for real team entries) or Nation/Club results (for an aggregate by country/club) — or both, if your event needs both a team competition and a nations cup. The separate **"Nations Only"**/**"Nations and Clubs"** report types are the printed-report side of the Nation/Club concept, not the calculation screen itself.
