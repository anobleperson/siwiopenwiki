#Fixed vs. relative bibs and start times
Why the [Schedule](../Canoe123-User-Interface/Event/Schedule/General.md)'s warnings about build order exist, and what actually breaks if you ignore them.

[[_TOC_]]

##Two ways to express a start time or first bib
On the Schedule, each race's start time and first bib number can be set one of two ways:
- **Fixed** — an absolute value (`hh:mm:ss` for time, a specific number for bib). It doesn't depend on anything else.
- **Relative** — expressed as an offset (`+m:ss` for time, `+bib` for bib number) from whatever came immediately before it in the schedule.

##Why relative values require building in order
A relative start time or bib only means something once the thing before it has a concrete value. That's why, if any of your races use `+time` or `+bib`, you have to generate start lists in chronological schedule order — generating a later race's start list is literally what calculates its actual start time or first bib, by reading forward from the race before it. Generate them out of order, and a relative race can end up with a start time or bib based on stale or missing data.

##Why editing an earlier start list ripples forward
If you add or remove a competitor from an already-built start list, and later races use relative bibs or times, those later start lists are now built on outdated numbers — the addition/removal changes how many slots or how much time the earlier race actually used. Canoe123 doesn't automatically walk forward and fix every downstream start list for you; you need to regenerate or recalculate them yourself (**Recalculate Start Times**, **Reassign Bibs by Start Order** on the [Start Lists](../Canoe123-User-Interface/Start-Lists.md) toolbar). This is exactly the kind of thing that's easy to forget mid-event when you're focused on the race in front of you, not the ones after it.

##What this means practically
- Build your whole schedule's start lists once, in order, before racing starts, rather than generating them one at a time as each race approaches — a late addition to an early class won't retroactively fix itself in a later one.
- If you do need to change an already-built start list, immediately check (and likely regenerate) every downstream relative-start-time or relative-bib race that follows it.
- If a schedule doesn't need continuous timing (breaks between classes are fine, or bibs are assigned per-athlete for the whole event rather than per start list — see [Bib Handling](../Canoe123-User-Interface/Event/Event-data/Properties.md)), using fixed values instead of relative ones removes this whole category of risk, at the cost of having to set each value by hand.
