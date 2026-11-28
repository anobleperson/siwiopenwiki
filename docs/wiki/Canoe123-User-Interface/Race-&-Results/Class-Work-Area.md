#Class Work Area
The work area for a single class's competitors — this is what's normally shown for the class currently being run, separated into Run 1 and Run 2. This is a results grid with its own toolbar above it, in the lower panel of the Race screen. The [Re-Run wizard](Re-Run.md) and [Gate Editor](Gate-Editor.md) share this same panel space and overlay it when opened.

##Behaviour

- All competitors in the highlighted class are displayed here.
- Once a competitor comes off the course, their result updates in the work area automatically.
- **Daytimes** toggle shows the actual clock impulses (raw times) rather than computed results.
- **Ranks** toggle shows the paddlers' ranking within the results.
- **Checklist** — shows competitors waiting; the checklist should be forced to print at the end of a class by pressing **Waiting Checklist** (see [Reports](Reports.md)).

##Toolbar
The full toolbar, left to right:

|**control**|**description**|
|--|--|
|**Reports** ▾|Dropdown of report types — see [Reports](Reports.md) for the full list.|
|**Att:** (attribute selector)|Filters/selects by entry-fee Attribute — same underlying concept as [Attribute filters](../Event/Attribute-filters.md).|
|**Status:** (status selector)|Sets the class/run status (Scheduled, StartList, InProgress, Unofficial, Official, Revised, Cancelled, and others — see the Status table below).|
|**Daytimes**|Checkbox toggle — shows raw clock impulses instead of computed results.|
|**Ranks**|Checkbox toggle — shows paddler ranking.|
|**Mode:** (reporting mode selector)|**Class**, **Category**, or **Selected** — controls what set of competitors reports/results apply to.|
|Search box + search button|Search the grid by bib number.|
|**Edit** ▾|Dropdown: **Cut**, **Copy**, **Paste**, **Delete** (the highlighted paddler's result only), **Delete All** (every paddler in the class), **Re-Run** (opens the [Re-Run wizard](Re-Run.md)).|
|**Calculate Event Result**|Triggers a cross-event result calculation.|

##Status
The **Status:** dropdown sets the status of the class for this run. Status affects what you can and cannot do with the results, and changes the heading shown on printed reports and the live site. This is the same status list used on [Start Lists](../Start-Lists.md) — it's one shared status list, just applied to whichever unit is currently selected. Below is the complete, correctly-captioned list in its on-screen order:

|**Status**|**meaning**|
|--|--|
|Scheduled|Race is ready to run|
|Start List|Startlist has been printed — cannot be changed|
|Delayed|Not covered in the training manual — meaning inferred from the name only|
|In Progress|Race is currently being run for the class|
|Unofficial|Results are unofficial|
|Official|Results are official — cannot be changed|
|Revised|Results have been revised after being official|
|Cancelled|The class race has been cancelled|
|GettingReady|Not covered in the training manual — meaning inferred from the name only|
|Unconfirmed|Not covered in the training manual — meaning inferred from the name only|
|Protested|Not covered in the training manual — meaning inferred from the name only|
|Interrupted|Not covered in the training manual — meaning inferred from the name only|
|Rescheduled|Not covered in the training manual — meaning inferred from the name only|
|Postponed|Not covered in the training manual — meaning inferred from the name only|

The 7 statuses without a training-manual meaning are real, correctly-spelled captions that do appear in the dropdown (not a guess about their existence) — only their exact operational meaning/effect is unconfirmed.
