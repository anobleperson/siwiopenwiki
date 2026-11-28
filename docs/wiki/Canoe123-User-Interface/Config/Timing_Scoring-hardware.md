#Timing/Scoring hardware
This screen (Config → Timing/Scoring hardware) has two sections: **Scoring** and **Timing**.

##Scoring

- **Port** — the connection for the scoring input (serial or network).
- **Properties grid** — a property grid bound directly to the selected scoring device's driver object, so the fields shown are whatever that specific device type exposes — there's no single fixed field list. See the device list below for what's selectable.
- **Init Scoring Devices** button — (re)initializes the connected scoring device(s).
- **Terminals** — selects which scoring input device type is in use. This dropdown offers every scoring device type except SmartPush, which is handled separately (see [On-Course](../Race-&-Results/On-Course.md)'s SmartPush toggles). The on-screen options are:

|**caption**|
|--|
|Manual Input in Canoe123|
|Canoe123 Terminal on Networked PC|
|Networked Pocket PC|
|ALGE TIMY Terminal|
|SIWIDATA CanoePads|
|Android App|

This is where the choice referenced in the terminal how-to guide (see [Canoe123 Terminal](../../Canoe123-Terminal.md)) — normally "Canoe123 Terminal on Networked PC" — is set.

##Timing

- **Port** — the connection for the timing device.
- **Timer type** — selects which timing device/brand is in use. The on-screen options are:

|**caption**|
|--|
|ALGE TIMER S4|
|ALGE TDC 4000|
|ALGE TDC 800x|
|ALGE TDC800x as Timebase only|
|ALGE TIMY (PCTIMER)|
|ALGE TIMY (STOPWATCH)|
|MICROGATE REI2|
|ST Sportservice Timer|
|TIMY with Remote GPRS|
|Tag Heuer Splitmaster 650|
|Tag Heuer CP520|
|Tag Heuer CP540/HL440|

One further entry in the list has no caption text and appears blank.

- **Sync (Timy)** panel — synchronizes the Timy timing device's clock. This is the "Set Time, Send Sync, Press Start on Timy" step from the *SiWi Set Up rough guide* (not part of this wiki — external doc from Vic state, c/o Chris Runting).
- **Channels grid** — maps physical timing channels (e.g. start beam, finish beam) to their function. This is what the [On-Course](../Race-&-Results/On-Course.md) screen's timing log entries reference by channel number.
- **Filter Fotocell** — toggles photocell filtering (noise/double-trigger filtering on beam impulses). This is also tied to the licensed Online Timing feature.
- **Report to Timing Printer** — sends timing output to a printer.
