#How to set up and use Canoe123 Terminal
Use this to let judges or officials enter/view penalties from trackside on a tablet or laptop, instead of everyone working from the main Canoe123 machine.

[[_TOC_]]

##1. Enable an interface on the Canoe123 side
Go to **Config → Settings → Viewer** and choose an interface: **UDP Broadcast** (not routable — Canoe123 and every terminal have to be on the same physical network segment) or **TCP Server** (Canoe123 acts as a server, terminals connect to it directly — you'd typically run one for Main and one for Backup). This is what actually starts Canoe123 sending data out. See [Viewer](../Canoe123-User-Interface/Config/Settings/Viewer.md).

##2. Install Canoe123 Terminal
Download it from [siwidata.com/#/software](https://siwidata.com/#/software) on the tablet/laptop, unpack the zip into a folder, and make sure the files aren't blocked (Windows sometimes blocks executables downloaded from the internet — unblock them before running).

##3. Match the communication settings
In Canoe123 Terminal's communication settings, pick the same connection type you enabled in step 1 — **UDP Broadcasts** if Canoe123 is set to UDP Broadcast, or **TCP** (connecting to a specific Main or Backup instance) if Canoe123 is set to TCP Server. Set the correct network adapter if the device has more than one (Wi-Fi vs. cabled).

##4. Choose which functionality this terminal offers
Under the terminal's functionality settings, turn on whichever of these this particular device/judge needs:
- **On Course Penalty Input** — lets penalties be entered on course. Requires the scoring input method in Canoe123 to be set accordingly (see [Set Up Timing and Scoring Hardware](Set-Up-Timing-and-Scoring-Hardware.md)), and port **27334** open in the firewall.
- **Timing Controls and adding...** — adds the same on-course controls as Canoe123 itself: put a competitor on/off course, clear impulses.
- **Show Timing Impulses History** — additionally shows the impulse history, with the ability to (re)assign impulses to competitors.
- **Penalty Control Screen** — shows all not-yet-official races and their competitors' penalties.
- **Allow unrestricted Penalty Editing** — combined with Penalty Control Screen, allows editing penalties already in the system, not just entering new ones.

##5. Check the connection
The terminal's status bar shows whether it's connected to Canoe123 (and which system — Main or Backup — it's talking to; this can be changed from the terminal itself). Confirm this shows connected before relying on it during a race.
