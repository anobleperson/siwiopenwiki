#On-Course
The on-course work space, where paddlers currently on the course are tracked between start and finish.

##Adding/removing paddlers

- Manual entry point for putting a paddler on-course by hand.
- Remove the highlighted paddler from the course.
- **Out** — a drop-down list of ways to remove a paddler from the course.
- **Auto Remove** — takes a paddler off the course automatically once we have a start/finish time and all penalties recorded. The delay before this happens is configured in [Config → Settings → Race & Results](../Config/Settings/Race-&-Results.md).

##Timing log
Access to the timing log of all impulses recorded from the Timy (timing device) — this log and its grid are reached from this screen rather than being a separate one. Two actions on a selected impulse:

- **Recover Impulse** — reassign a raw impulse to a paddler's on-course record (e.g. picking the correct one when a double-touch on the beam produced two impulses and the wrong one was used).
- **Delete Impulse** — remove a timing impulse from a paddler on course.

##Start clock / AutoCourse

- **AutoCourse** — when checked, the next paddler is automatically put on course 10 seconds before their scheduled start time. (This is the same setting surfaced in [Config → Settings → Race & Results](../Config/Settings/Race-&-Results.md).)
- Shows the next paddler due to start (bib, name, country, countdown), plus the next two paddlers to follow.
- **Start/Stop** — checked stops the countdown for the current paddler; unchecked restarts it from the scheduled time.
- **Delay** — inserts a delay (e.g. `5:00`) to the scheduled time; works together with Start/Stop.

##What's shown for paddlers on course

- Paddlers currently paddling on course, with start time recorded.
- Paddlers still waiting for impulses (clock running).
- Penalties, as they come in from the field of play via scoring devices.
- Time elapsed, and time elapsed + penalties.

##Warning column — overwrite protection
When you type a bib into a course position (or change which race it's assigned to), Canoe123 checks whether that bib already has a recorded result for that race. If it does, the **Warning** column shows **"OVERWRITING RESULTS!"** in a red highlight, alerting you that finishing this run will overwrite the existing result. This is the common mistake of re-sending an already-scored bib down the course.

This is **advisory only** — nothing blocks the run, save, or timing process based on this warning; it's a visual flag for the timekeeper, not a lock. It clears automatically as soon as that course position's bib is reassigned, and it isn't part of the saved result record.

##Other toolbar actions
The full set of toolbar buttons — not all covered in the training manual:

- **Reset Terminals** — resets connected scoring terminals.
- **Checklist** — print/access the checklist (same feature referenced in [Class Work Area](Class-Work-Area.md)).
- **Trigger Reviews (REV)**, **SmartPush Triggers (TRIG)**, **SmartPush (SMARTPUSH)** — three toggles that only do anything when the event's configured scoring device is a SmartPush unit; they're silently ignored otherwise. **SmartPush** turns on accepting scores pushed directly from the device (it will only switch on while a race session is Active — otherwise it logs "SmartPush can be only enabled if Session is ACTIVE" and un-checks itself). **SmartPush Triggers** and **Trigger Reviews** each toggle a related device setting — exact on-device behaviour of those two isn't fully documented, only that they're passed straight through to the SmartPush driver.

The toolbar's **Auto Remove** toggle is the same control already covered above under [Adding/removing paddlers](#addingremoving-paddlers) — it isn't a second, separate feature.

##Not standard-race: Kayak Cross
This On-Course panel is for individually-timed runs. Kayak Cross (multi-boat heat racing) has its own separate panel — see [Kayak Cross timing](Kayak-Cross-Timing.md). There's also a [Re-Run wizard](Re-Run.md) and a [Gate Editor](Gate-Editor.md) alongside this screen.

---
_Source: Canoe123 Training Manual (Russell Bassett, 2019)._
