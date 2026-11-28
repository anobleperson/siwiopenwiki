#Displays
Configuration screen for physical scoreboard/display devices (LED boards, TV graphics, etc.) — this is where a display is added and set up, distinct from [Timing/Scoring hardware](Timing_Scoring-hardware.md) which covers timing and scoring device connections.

##Toolbar

- **Delete Display** — deletes the currently-selected display's configuration.
- **◀ / slot number / ▶** — navigates between configured display slots. Up to 16 displays can be configured (slots 1–16); navigating to an empty slot creates a new blank display entry there — this is how a new display is added, there's no separate "Add" button.
- **Export** / **Import** — saves/loads the whole device configuration (all configured displays) to/from an XML file, for backing up or copying a hardware setup to another installation.

##Layout

- A list of configured displays (add/select via the toolbar's slot navigator above)
- **Port** — the connection (serial/network) for the selected display
- **Settings** — a property grid bound directly to the selected display's driver object, so the fields shown depend entirely on which display type is selected — there's no single fixed field list. See the device list below for what's selectable.
- **Preview** — shows what the selected display is currently outputting

##Display types
The dropdown for selecting a display's type offers the following on-screen captions (a few entries in the underlying list have no caption text at all and appear blank):

|**caption**|
|--|
|ALGE GAZ Display|
|ALGE LED Display|
|ALGE RTNM Display(s)|
|Penrith LED Display|
|Resultboard with default Protocoll|
|AGLA Alphanumeric Line|
|SIWIDATA Matrix Display|
|Swiss Timing Gemini|
|Venus RTD Output|
|Swiss Timing OVR Interface|
|TV Running Time|
|ST TV Output|
|Resultboard with Venus E-RTD Protocol|
|ZST Matrix Display|
|SIWIDATA Start Display (12x2)|
|ST GAZ30 Display|
|(no caption)|
|Microgate uGraph Display(s)|
|Microgate uTab Display|
|Alge ASC2 Start Clock|
|(no caption)|
|Leurocom Display (Augsburg)|
|Plasma Screen (via CanoeScreen)|
|Result Board with ST Custom Protocol|
|ST Start Clock|
|(no caption)|
|REITBERGER|

The Advanced Startclock covered on the top-level [Race & Results](../Race-&-Results.md) page is configured here as one of the display types above (Alge ASC2 Start Clock and ST Start Clock, among others).
