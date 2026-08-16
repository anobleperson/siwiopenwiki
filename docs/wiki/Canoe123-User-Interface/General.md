#Main Screen
The main Canoe123 window is the central screen used to run an event — the Config, Event and Extra menus (and most other screens) are reached from here. Two parts of this window are always visible no matter which screen/tab is open: the **main toolbar** at the top and the **status bar** at the very bottom.

##Welcome tab
The tab shown when Canoe123 starts (before/alongside opening an event):

- Canoe123 logo.
- **Software Version** — shown in red text.
- **Licence** — the licensing/activation panel — see [Licensing](Config/Licensing.md).

##Main toolbar (always visible, top of window)
|**button**|**what it does**|
|--|--|
|New Event|Creates a new event.|
|Open Event|Opens an existing event.|
|Save Event|Saves the current event.|
|Save Options ▾|Dropdown: **Save Event As**, **Save as Template**.|
|Show Help|Opens help.|
|Session ▾|Dropdown: **Init**, **Synch Full Session**, **Start of Day (Cleanup)**, **Disconnect**, **Delete and Init**. Only shown in certain (e.g. multi-station/online) configurations — hidden by default.|
|Automatic Start List|Toggle. Tooltip: "Bib numbers and start times are only automatically recalculated if this option is active!"|
|SR|Button, labelled "SR" only — purpose not confirmed (no handler found in this build).|
|LM|Checkbox-style toggle, labelled "LM" only — purpose not confirmed beyond the name ("Live Mode"?).|
|CIS ▾|Dropdown: **Init Event to Commentator Information System**, **Shut Down Commentator Information System** — see [CIS](Config/Settings/CIS.md).|
|Traditional Live Internet ▾|Dropdown: **Publish Event to Webserver (Init Live Results)**, **Shut down Live Results**.|
|Live Internet ▾|Dropdown: **Init Live Internet**, **Shutdown Live Internet**, **Update Complete Data**, **Reindex Printed Reports**.|
|RESTORE FROM BACKUP|Right-aligned. Restores the event from a backup.|
|WRITE BACKUP|Right-aligned. Writes a backup of the event.|

The CIS/Live Internet buttons use a traffic-light background to show connection state: **yellow** while initializing, **light green** once successfully connected/running, **red** on a start error, and **orange** on a temporary error. Don't read yellow as "up and running" — it's the transient in-between state; light green is the normal, healthy "running" look.

##Status bar (always visible, bottom of window)
This is the row referred to when asking "what do the different colours at the bottom of the page mean" — it has 8 sections, left to right:

|**section**|**shows**|
|--|--|
|Network|"Network available" or "No Network connected".|
|System|An icon showing which system mode this installation is running as: **Main**, **Backup**, or **Offline**.|
|Current Bib|The bib number associated with the most recently processed timing impulse.|
|**Official Time**|The event's official time-of-day clock. **Yellow text on black** = the time is synchronised (to the timing source). **Black text on grey** = not synchronised.|
|Last Timing Impulse|The most recent raw impulse from the timing device, shown as `(impulse#) channel -> value`. Text turns **red** if the impulse came in on a channel Canoe123 doesn't recognise as a normal start/finish/split channel.|
|GPRS|Only relevant when using a Timy-with-GPRS timing device: shows **Connected** (light green background) when linked, or an error (red background) otherwise.|
|Report output|Dropdown choosing where reports go when printed: **Preview** (default), **Printer**, **Export**. Same setting referred to elsewhere as "Printer output".|
|Event file name|The event's underlying data file name.|
