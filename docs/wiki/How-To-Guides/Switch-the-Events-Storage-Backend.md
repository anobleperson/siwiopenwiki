#How to switch the event's storage backend
Use this if you need to move an event's data off the default XML file and onto a shared SQL database server (or back again).

[[_TOC_]]

##1. Know what you're choosing between
Go to **Config → Customization**, **Storage** group. Two options:
- **In Event files (*.xml)** — the default. The event's data lives in its own XML file, same as any normal Canoe123 event.
- **On a Database Server** — the event's data is kept on a SQL database server instead, reached over the network.

##2. If you're switching to a database server
Fill in **Server**, **Database**, **Username**, and **Password** to point Canoe123 at the SQL server. Get these from whoever administers that server ahead of time — there's no discovery/browse option on this screen.

##3. Confirm the change took effect
This setting lives on the same **Customization** tab as the UI language setting, which explicitly requires restarting Canoe123 to take effect — restart Canoe123 after changing the storage backend too, and confirm the event still opens correctly before relying on the new backend for a live event.

##4. Think about who else needs to know
If you're running [Main/Backup/Offline instances](Run-Main-Backup-Offline-in-Parallel.md) or [Canoe123 Terminal](Set-Up-and-Use-Canoe123-Terminal.md) clients, they all need to be pointed at the same storage — this isn't a per-installation setting you can mix and match within one event.
