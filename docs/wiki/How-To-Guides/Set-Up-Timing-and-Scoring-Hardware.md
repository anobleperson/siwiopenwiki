#How to set up timing and scoring hardware
Use this before race day to get Canoe123 talking to your timing device (start/finish beam) and your scoring input device (how gate penalties get into the system), and, if you're using them, physical scoreboards.

[[_TOC_]]

##1. Configure the timing device
Go to **Config → Timing/Scoring hardware**, **Timing** section. Set the **Port** for the connection, and pick your **Timer type** from the device list (ALGE TIMER S4, ALGE TDC 4000/800x, MICROGATE REI2, Tag Heuer models, and others — see [Timing/Scoring hardware](../Canoe123-User-Interface/Config/Timing_Scoring-hardware.md) for the full list of supported devices). If you're using a Timy, use the **Sync (Timy)** panel to synchronise its clock before racing starts. Set up the **Channels grid** to map your physical start/finish beams to their function — this is what lets the [On-Course](../Canoe123-User-Interface/Race-&-Results/On-Course.md) timing log make sense of incoming impulses.

##2. Configure the scoring input
In the same screen's **Scoring** section, set the **Port** and pick your **Terminals** device type (Manual Input, Canoe123 Terminal on a networked PC, Networked Pocket PC, ALGE TIMY Terminal, SIWIDATA CanoePads, or Android App). Press **Init Scoring Devices** to connect. The fields available below the device picker depend entirely on which device you chose, since they come straight from that device's own driver.

If you're using a SmartPush-capable device, its on/off toggles live on the [On-Course](../Canoe123-User-Interface/Race-&-Results/On-Course.md) screen instead of here, and only work while a race session is active.

If you're deploying satellite tablets/laptops running **Canoe123 Terminal** for judges to enter penalties from trackside, see [Canoe123 Terminal](../Canoe123-Terminal.md) for how to configure both ends (a UDP or TCP interface has to be enabled under **Config → Settings → Viewer** on the Canoe123 side).

##3. Configure displays (optional)
If you're feeding physical scoreboards or TV graphics, go to **Config → Displays**. Use the slot navigator (**◀ / slot number / ▶**) to move to an empty slot — this creates a new display entry, there's no separate "Add" button. Set the **Port** and pick the device type from the list (see [Displays](../Canoe123-User-Interface/Config/Displays.md) for the full 26-device list). Use **Export**/**Import** to back up or copy a whole display configuration between installations.

If you're using the Advanced Startclock (ALGE ASC2/ASC3 or an ST start clock), it's configured here as a display type, and separately needs **Use advanced Start Clock in Race** enabled under [Config → Settings → Race & Results](../Canoe123-User-Interface/Config/Settings/Race-&-Results.md).

##4. Test before you rely on it
Once devices are connected, put a test bib on-course and confirm impulses show up correctly in the [On-Course](../Canoe123-User-Interface/Race-&-Results/On-Course.md) timing log, and that penalties entered on your scoring device land in the results grid. It's much easier to fix a channel mapping or device-type mismatch now than mid-competition.
