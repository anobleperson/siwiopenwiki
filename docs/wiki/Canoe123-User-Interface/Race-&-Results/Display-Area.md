#Display Area
Shows what's currently being sent out to the physical scoreboards/displays in the field of play, from the Race & Results screen. This area is built dynamically at event start, with one panel per display device configured in Config → Devices, so exactly which fields appear depends on what's configured (GAZ boards, ALGE LED, TV graphics, plasma screens, etc. are all different device types with their own panel).

For the common ALGE GAZ scoreboard device, the fields are:

|**element**|**meaning**|
|--|--|
|Race Time (GAZ)|The race time currently being sent to the GAZ display board|
|Bib at Finish + Rank|Sent to the GAZ board|
|Bib at Start|Sent to the GAZ board|
|Total Time (run time + penalty)|Sent to the GAZ board|
|Start Clock|Shows the countdown and race time|

##About the "yellow on black" colour question
This page's fields are always shown in **yellow text**; only the background darkens slightly when the device is online vs offline — it's not a black/grey text distinction here.

The actual **"yellow text on black = connected, black text on grey = not connected"** convention lives on the [main screen's status bar](../General.md), for the **Official Time** clock specifically — yellow-on-black means the official time is synchronised to the timing source, not (directly) about this Display Area panel. See the main screen page for the authoritative source.
