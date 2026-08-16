#Licensing and activation model
How Canoe123's licensing actually works under the hood, and why it behaves the way it does on screen.

[[_TOC_]]

##A licence is a token, scoped to one event
Creating a licence (**Config → Licensing → Create New Event License**) produces a **token** tied to a specific event description, place, and date window. The window is always the same shape: it opens 10 days before the first competition day and closes 2 days after the last, with a maximum of 6 competition days. This is why the event description and dates matter so much when creating a token — get them wrong and the licence covers the wrong window, or the wrong event entirely (each event needs a unique description).

See [Create New Event License](../Canoe123-User-Interface/Config/Licensing/Create-New-Event-License.md) for the field-by-field detail, and note that the "Licensed Features" checklist on that screen is cosmetic — it doesn't change what's actually requested. The token always comes back with the same fixed feature set regardless of what's checked.

##Activation is per computer, not per install
A token allows up to 10 **activations**. Activating (**Config → Licensing → Activate Event License**) binds the token to the specific computer it's run on — when you activate, the software reads a hardware identifier from the computer and ties the token to that, not to the Canoe123 installation itself. That's why reinstalling Canoe123 on the same computer doesn't need a fresh activation (the same machine still counts as already activated), but activating on a different computer — even a spare or backup machine — always uses up one of the 10 slots. Each successful activation writes a license token file into the computer's Documents\Canoe123 folder; that file is what Canoe123 checks on startup to know it's licensed.

This has a practical consequence for event planning: if you're running Main + Backup + several judge terminals, count how many separate computers actually need Canoe123 itself running (not Canoe123 Terminal, which is a separate, unlicensed client) before you start activating, so you don't run out of slots partway through setup.

##What "Current Event License" shows you
[Current Event License](../Canoe123-User-Interface/Config/Licensing/Current-Event-License.md) reads back the token currently activated on this computer: customer code, token, event, validity window, licensed features, and (if configured) the Live Internet session key and URL — the same URL that automatically feeds the Live Internet settings tab, so you don't need to enter it twice. If the licence has expired, or the computer's system date is wrong, this screen shows a clear warning — worth checking first if Canoe123 is behaving as though it isn't licensed and you're sure the token should still be valid.

##What actually breaks without a valid licence
Running without an active licence (never activated, or expired) doesn't stop Canoe123 outright — but it quietly disables the features that matter most on race day:
- Provisional start lists can still be generated.
- Athlete names are hidden in reports.
- Timing devices won't filter photocells.
- Display devices won't connect.
- Scoring terminals won't work.
- CIS/Web publishing is disabled.

If any of these are unexpectedly not working, check [Current Event License](../Canoe123-User-Interface/Config/Licensing/Current-Event-License.md) first — a missing or expired licence (or a wrong system clock, which reads the same as expired) is a common cause.

##Getting access in the first place
Everything above assumes you already have a SIWIDATA customer code. If you don't, [New Customer](../Canoe123-User-Interface/Config/Licensing/New-Customer.md) is a manual, human process — you email SIWIDATA describing your organisation and intended use, there's no self-service signup screen.
