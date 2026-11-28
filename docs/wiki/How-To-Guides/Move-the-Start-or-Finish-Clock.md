#How to move the start or finish clock to another paddler
Use this when the running clock for the start or finish impulse is sitting against the wrong paddler on the [On-Course](../Canoe123-User-Interface/Race-&-Results/On-Course.md) grid — after a false start, a retirement, a change to the running order, or a missed impulse.

##What the clock is
With channel-based timing hardware the timing device only tells Canoe123 "a start impulse happened" or "a finish impulse happened" — it doesn't know which boat. Canoe123 shows a small clock icon in the **Start**, **Split 1**, **Split 2**, or **Finish** column against the one boat that will receive the *next* impulse at that point. Only one boat can hold each clock at a time.

This applies when the event's timing device is an ALGE S4, ALGE TDC8000, TIMY PC (including TIMY PC with GPRS), ST TIMER, SPLITMASTER 650, CP520, or CP540. With any other timing setup there is no clock to move and the steps below do nothing.

This clock icon is a different thing from the start-line countdown described in [Timing the start: AutoCourse and the start clock](../Explanation/Timing-the-Start-AutoCourse-and-the-Start-Clock.md) — that one is about *when* a paddler is put on course; this one is about *which* on-course paddler gets the next impulse.

##Normally it moves itself
When an impulse comes in, the clock is consumed and automatically jumps to the next boat on course that still needs a time at that point — the next boat that isn't completed and doesn't already have a time there. You only need to move it by hand when that automatic choice is wrong.

##How to move it
1. On the On-Course grid, find the cell showing the clock icon (in the Start or Finish column).
2. Press and hold the **right** mouse button on that cell.
3. Drag to the correct paddler's row, staying in the same column, and release.

The clock disappears from the old boat and appears against the new one. Only the cell where you release matters — dragging is just a visual aid, so a plain right-click on the destination cell in the same column does exactly the same thing.

##Rules
- **Right button only.** A left-click on these cells just makes that boat the current bib; it doesn't move the clock.
- **Stay in the same column.** The start clock moves only among Start cells and the finish clock only among Finish cells. Right-clicking a Finish cell always controls the finish clock, wherever you began the drag. Split 1 and Split 2 clocks work the same way in their own columns.
- **Release on a real paddler row.**
- **It's a toggle.** Right-click the boat that already holds the clock to remove it altogether — then no boat is armed for that impulse until you place it again or the next automatic assignment happens.
- **No safety check on a manual move.** You can drop the clock on any boat, including one that has already finished. Double-check you've landed on the right row.

##Side effects
- Moving the **start** clock also sends that bib to the start clock display / scoreboard.
- Moving the **finish** clock makes that boat the current competitor on all output devices (finish display, graphics, scoreboard) if **Assign "Current Competitor" automatically** is switched on in [Config → Settings → Race & Results](../Canoe123-User-Interface/Config/Settings/Race-&-Results.md). If it's off, press **DSP** to activate the competitor manually.

##If you need to reassign a specific impulse
To pull a particular impulse that's already been logged onto a paddler — for example picking the correct one after a double-touch on the beam produced two — use **Recover Impulse** in the timing log instead. See [On-Course → Timing log](../Canoe123-User-Interface/Race-&-Results/On-Course.md#timing-log) and [Handle a Missing Bib](Handle-a-Missing-Bib.md).
