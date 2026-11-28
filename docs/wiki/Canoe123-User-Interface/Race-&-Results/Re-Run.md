#Re-Run
A wizard for deleting a competitor's current result and scheduling a re-run for them (e.g. after a technical fault or interruption during their run). It docks at the top of the [Results](Class-Work-Area.md) grid.

##Opening it
Opened from the **Re-Run** item on the Results toolbar (see [Class Work Area](Class-Work-Area.md)), with exactly one competitor selected in the results grid, and only while the unit's status is earlier than "Official" in the status sequence. Selecting it immediately creates the next-run schedule slot for that competitor before the wizard panel appears — this happens even if you then click Close without scheduling.

##Fields

- **Re-Run Start Time:** the clock time (`hh:mm:ss`) the re-run should start at.
- **Use TVS Channel:** `1 Odd` / `2 Even` — a legacy World Cup TVS video-channel assignment for the re-run, feeding the same deprecated video workflow as [Config → Settings → Session](../Config/Settings/Session.md). Defaults to `1 Odd`.
- **DELETE EXISTING RESULT AND SCHEDULE RE-RUN** — confirms with a "CONFIRM RESULT DELETE AND SCHEDULING OF THE RE-RUN" Yes/No prompt, then: deletes the competitor's current result data, applies the entered start time (adjusted for the current start-clock delay, if a start clock session is active) and TVS channel to their re-run entry, recalculates the unit's results, and rebuilds the start clock's start list. Answering No to the confirmation still closes the wizard without making changes.
- **CLOSE** — closes the wizard without scheduling (the next-run schedule slot created when the wizard opened is left in place either way).
