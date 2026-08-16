#How progression formats work
Canoe123 doesn't hardcode "Heat → Semifinal → Final" as a single fixed pipeline. Understanding the general model makes it much easier to read the per-discipline format tables on the Schedule sub-pages, and to bend a standard format to an unusual event.

[[_TOC_]]

##The core idea: each phase looks backward for its startlist
When you generate a start list for a phase (say, a Final), Canoe123 searches for the most recent existing phase result for the same class — a Semifinal, or a Heat run, whichever applies — and builds the new start list from whoever qualified out of it. This is why the order you build things in matters: a later phase's start list generation depends on an earlier phase already having a result.

##Qualifier numbers control how many advance
Where a phase's table (on the discipline-specific Schedule sub-pages) shows a "Qualifier number to be set on" column, that's the number of competitors who advance out of that phase and into the next one. It's set on the phase itself, not calculated automatically — so it's your responsibility to set it correctly for the field size and the next phase's capacity.

##Every discipline has its own supported paths
The exact sequence of phases differs by discipline — see the relevant Schedule sub-page for the full table of supported combinations, top to bottom in progression order:
- [Canoe Slalom](../Canoe123-User-Interface/Event/Schedule/Canoe-Slalom.md) — several supported paths, from the simple current ICF Heat+Final format up through older two-run, direct-qualification, and team-run formats.
- [Kayak Cross](../Canoe123-User-Interface/Event/Schedule/Kayak-Cross.md) — Time Trial → Heats → Quarterfinals → Semifinals → Final, or a French variant with two Time Trial runs.
- [Wild Water](../Canoe123-User-Interface/Event/Schedule/Wild-Water.md) — its own Heat1+Heat2+Final format, plus a classic single-run race and team sprint; Canoe Slalom's formats can also be reused here.
- [Rafting](../Canoe123-User-Interface/Event/Schedule/Rafting.md) — Qualification+1/8+1/4+Semifinal+Final, or a separate Head-to-Head bracket format.

##Bending a format with custom titles
Every schedule row can have a custom title — a text field that overrides the auto-generated name from class and discipline. Because Canoe123 identifies phases by their discipline code, not their display name, you can rename a phase to make one supported progression format effectively serve as a different one: renaming a Semifinal as "Heat run" turns a Semifinal+Final progression into what looks like a Heat+Final format to spectators and reports, or vice versa. This is a deliberate, supported workaround, not a bug — but it means the on-screen title and the underlying progression logic can diverge, which is worth knowing before you go looking for why a "Heat" is behaving like a Semifinal.

##When there's no clean path
Not every format anyone might want is directly supported. A Final B (for athletes who didn't qualify from the main path) generally isn't generated automatically — you build its start list by hand, which is much easier if bibs are assigned event-wide rather than per-startlist, since then typing a name into the Final B list picks up the correct bib automatically.
