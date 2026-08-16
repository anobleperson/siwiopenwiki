#Race status and the results pipeline
Why race status matters, and how it ties together the Schedule, Start Lists, and Race & Results screens.

[[_TOC_]]

##One status value, used in three places
Canoe123 has a single status value that's applied to whichever race unit you're currently looking at — it's the same dropdown, with the same values, whether you're looking at it on the [Schedule](../Canoe123-User-Interface/Event/Schedule/General.md), on [Start Lists](../Canoe123-User-Interface/Start-Lists.md), or on the [Class Work Area](../Canoe123-User-Interface/Race-&-Results/Class-Work-Area.md). It isn't three separate concepts that happen to look similar — it's one piece of data, moved forward as the unit progresses through its life.

##The full list of values
In order:

|**status**|**meaning**|
|--|--|
|Scheduled|The race is on the schedule and ready to run.|
|Start List|The start list has been printed/finalised — it's locked against accidental changes (automatic bib/time recalculation stops touching it).|
|Delayed|The unit has been delayed.|
|In Progress|The race is currently being run for this class.|
|Unofficial|Results are in but not yet finalised.|
|Official|Results are finalised — locked against further changes.|
|Revised|Results were changed after having been Official.|
|Cancelled|The class race has been cancelled.|
|GettingReady, Unconfirmed, Protested, Interrupted, Rescheduled, Postponed|Additional real status values available in the dropdown, for less common situations.|

##Why it matters operationally
Status isn't just a label — it changes what you're allowed to do:
- **Start List** status locks the start list itself. This is why, if you need to add or remove a competitor from an already-locked start list, you may need to step the status back before Canoe123 will let automatic recalculation touch it again.
- Below **Official**, results can still be edited — this is also the precondition for the [Re-Run](../Canoe123-User-Interface/Race-&-Results/Re-Run.md) wizard, which refuses to open once a unit is Official.
- **Official** locks results. If you discover a genuine mistake afterwards, the way back in is **Revised**, not editing an Official result directly.

##How a typical race unit moves through this
Scheduled → Start List (once the start list is built and locked) → In Progress (once racing begins — competitors flow through [On-Course](../Canoe123-User-Interface/Race-&-Results/On-Course.md), get penalties recorded, potentially get sent through the [Gate Editor](../Canoe123-User-Interface/Race-&-Results/Gate-Editor.md) or a [Re-Run](../Canoe123-User-Interface/Race-&-Results/Re-Run.md)) → Unofficial (results are in, pending sign-off) → Official (published, locked) → occasionally Revised, if something needs fixing after the fact.

Practically, this means: don't rush to Official. Everything from missing bibs to a mis-entered gate penalty is far easier to fix while a unit is still Unofficial than after.
