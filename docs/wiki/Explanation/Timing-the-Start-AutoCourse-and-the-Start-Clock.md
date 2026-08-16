#Timing the start: AutoCourse and the start clock
How competitors actually get "put on course" at the start line, and how the different start-clock-related settings relate to each other.

[[_TOC_]]

##There's one AutoCourse setting, surfaced in three places
Canoe123 has a single checkbox, labelled **AutoCourse**, controlling whether the next competitor is put on course automatically as their start time approaches. It shows up, and can be toggled, from more than one screen — but it's the same underlying setting everywhere:
- The **AutoCourse** toggle on the [On-Course](../Canoe123-User-Interface/Race-&-Results/On-Course.md) panel.
- The **Autocourse** row of the Advanced Startclock panel on the [Race & Results](../Canoe123-User-Interface/Race-&-Results.md) page.
- The underlying option surfaced on [Config → Settings → Race & Results](../Canoe123-User-Interface/Config/Settings/Race-&-Results.md).

When it's on, the next paddler is put on course **10 seconds** before their scheduled start time, automatically — you don't need to manually add them.

##The Advanced Startclock is a display device, not a separate feature
"Advanced Startclock" isn't a distinct subsystem — it's what you get when a **display** of type ALGE ASC2, ALGE ASC3, or ST Start Clock is configured under [Config → Displays](../Canoe123-User-Interface/Config/Displays.md), combined with **Use advanced Start Clock in Race** being enabled under Settings. Once both are true, the panel shows the current bib to start, their name, a countdown, and the next two bibs due — reading from the same schedule/start-list data as everything else, just with a purpose-built display for it.

##Stopping and adjusting the clock
If a race needs to pause — an incident on course, a jury decision, weather — use **Start/Stop** to halt the countdown, then **Delay** to add time to the next competitor's scheduled start. The delay is applied on top of the existing schedule rather than rewriting it, which is what lets you resume cleanly afterwards: the start list itself isn't touched, only the effective start time shown to the clock. **Reset** re-reads all the underlying data if the display and the actual schedule ever look out of sync.

This same delay mechanism is why [Re-Run](../Canoe123-User-Interface/Race-&-Results/Re-Run.md) scheduling automatically adjusts the start time you enter for a re-run competitor — it accounts for whatever delay is currently active, rather than making you calculate the adjustment yourself.

##Auto Remove is a separate, related setting
Once a competitor finishes and all their data (times, penalties) is in, **Auto Remove** (on [On-Course](../Canoe123-User-Interface/Race-&-Results/On-Course.md), configurable delay under Settings → Race & Results) takes them off the on-course list automatically after a configurable delay. It's a natural pairing with AutoCourse — one setting brings competitors onto the course automatically as their start approaches, the other clears them off it automatically once they're done — but the two are independent toggles, not one feature.
