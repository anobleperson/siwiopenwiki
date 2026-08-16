#How to run Main, Backup, and Offline Canoe123 instances in parallel
Use this for larger events where you want a backup machine ready to take over, and/or a separate machine generating reports without touching the live race operation.

[[_TOC_]]

##1. Understand the three roles
Each Canoe123 installation runs as one of **Main**, **Backup**, or **Offline** — shown in the [main screen's status bar](../Canoe123-User-Interface/General.md). Main is the instance actually running the race (timing/scoring devices connected to it). Backup and Offline both pick up Main's data through the same shared-file mechanism described in steps 2–4 below — Offline is for generating reports/printouts without touching the live event; Backup is intended to be ready to take over.

**Important: this is not a live mirror.** Backup does not automatically receive Main's live on-course/results activity as it happens — there is no real-time link between instances for that. What actually reaches Backup/Offline is whatever was written out at the last **Automatically save event after [interval]** (step 3), same as Offline. If you need a Backup machine to take over mid-race with the current on-course state intact, this setup alone won't provide that — the on-course view on Backup will only be as current as the last automatic save, not truly live. Plan your save interval and failover expectations accordingly.

##2. Decide where the shared folder lives
Go to **Config → Settings → Main/Offline Storage**. The **Shared folder on "Offline" system** setting can point either way: the folder can live on the Main Canoe123 PC and be shared out over the network (so the Offline system doesn't need to be available for Main to keep working), or it can live on the Offline system's PC and be shared and connected to from Main. Pick based on which machine you trust to stay up. See [Main_Offline Storage](../Canoe123-User-Interface/Config/Settings/Main_Offline-Storage.md).

##3. Set the save interval
Still on that screen, set **Automatically save event after [interval]**. This is what actually hands data over to the offline/backup system, and also gives you crash protection — the event file is written out on this schedule regardless.

##4. Enable reload on the Offline instance
On the Offline system's own Canoe123 installation, enable **Reload event file when modified/replaced externally**. This makes it reread the event file whenever Main writes a fresh copy (either the automatic save from step 3, or a manual save that Main triggers when a race status changes to Unofficial/Official) — so the Offline system can print current reports without you doing anything by hand, and without it ever writing back to the live event.

##5. Keep an eye on the status bar
On every instance, the [status bar](../Canoe123-User-Interface/General.md)'s **System** indicator confirms which role it's running as, and the **Network** section confirms it can actually see the network the shared folder lives on. If Offline reports look stale, check both of these first.
