#Your First Event, Start to Finish

A guided walkthrough for running your first competition in Canoe123, from installing the software to publishing final results. Each step links to the [Reference](../Canoe123-User-Interface.md) page for that screen (every field, every button) and to a [How-To Guide](../How-To-Guides.md) where one exists for that specific task. This tutorial only tells you what to do and in what order — it doesn't repeat the full field-by-field detail those other pages already cover.

If you get stuck partway through, [About This Wiki](../Explanation/About-This-Wiki.md) explains how the four sections of this wiki fit together, so you know where to look next.

[[_TOC_]]

#1. Install Canoe123
Download the installer from [siwidata.com/#/software](https://siwidata.com/#/software), install it, then apply the latest patch. See [Release Notes](../Release-Notes.md) for what's changed recently — you can install and explore the software before activating a licence, but you'll need one before you can run a real competition (timing devices, most reports, and other features are licence-gated).

#2. Get a customer account and a licence
If you don't already have a SIWIDATA customer code, follow [New Customer](../Canoe123-User-Interface/Config/Licensing/New-Customer.md) to request one by email.

Once you have a customer code, follow the how-to guide [Activate Canoe123 on a New Computer](../How-To-Guides/Activate-Canoe123-on-a-New-Computer.md), which covers both getting a token for your event and activating it on the computer(s) you'll be using. Remember: a licence covers a *window* around your competition dates (10 days before the first competition day to 2 days after the last, up to 6 competition days), and each computer you activate on uses up one of the token's 10 activations — see [Licensing and Activation](../Explanation/Licensing-and-Activation-Model.md) if you want the full mechanics before you commit a token to specific computers.

#3. Create your event
From the [main screen](../Canoe123-User-Interface/General.md)'s toolbar, use **New Event** to start from a template, or **Open Event** if someone has already prepared an event file for you. See [New Event](../Canoe123-User-Interface/New-Event.md) for the template picker.

#4. Fill in event data
Under **Event → Event Data**, work through the five sub-tabs:
- [Description](../Canoe123-User-Interface/Event/Event-data/Description.md) — title, location, ODF codes if you're feeding Olympic Data Feed exports.
- [Properties](../Canoe123-User-Interface/Event/Event-data/Properties.md) — discipline, nation/club usage, bib handling, time format. Get these right early: several (Bib Handling, Clubs usage) shape how later screens behave.
- [Jury & Officials](../Canoe123-User-Interface/Event/Event-data/Jury-&-Officials.md) — your chief judge, for report headers.
- [Course Data](../Canoe123-User-Interface/Event/Event-data/Course-Data.md) — build your course(s): gates, sectors, splits. Every section must end with a sector hut.

#5. Define your classes
Under **Event → Classes**, either add classes by hand or use **Menu → Add ICF Classes** to seed the standard ICF set in one go (individual, Kayak Cross, and team classes, added in stages with a couple of yes/no prompts — see [Classes → Tools](../Canoe123-User-Interface/Event/Classes/Tools.md) for the exact sequence). If you open a brand-new event with no classes defined yet, Canoe123 will offer to do this for you automatically.

#6. Build your schedule
Under **Event → Schedule**, add one row per race unit (heat, semifinal, final, etc.) for each class, in chronological order. The **Tools** dropdown can bulk-add runs/heats+finals for every class at once. Which progression formats are available depends on your discipline — see [Schedule → Canoe Slalom](../Canoe123-User-Interface/Event/Schedule/Canoe-Slalom.md), [Kayak Cross](../Canoe123-User-Interface/Event/Schedule/Kayak-Cross.md), [Wild Water](../Canoe123-User-Interface/Event/Schedule/Wild-Water.md), or [Rafting](../Canoe123-User-Interface/Event/Schedule/Rafting.md) for the supported paths for your discipline.

#7. Enter participants and build start lists
Follow the how-to guide [Build a Start List](../How-To-Guides/Build-a-Start-List.md) — it covers entering participants directly, importing them from a spreadsheet or ICF, and generating the actual per-race start lists from the schedule you just built.

#8. Set up your timing and scoring hardware
Follow the how-to guide [Set Up Timing and Scoring Hardware](../How-To-Guides/Set-Up-Timing-and-Scoring-Hardware.md) before race day — do this with time to spare, since it involves physically connecting and testing devices. If you're feeding physical scoreboards, also configure them under [Config → Displays](../Canoe123-User-Interface/Config/Displays.md).

#9. Run your first race
With hardware connected and a start list built, open **Race & Results** for the unit you're about to run. Athletes appear in [On-Course](../Canoe123-User-Interface/Race-&-Results/On-Course.md) as they start, and their results build up in the [Class Work Area](../Canoe123-User-Interface/Race-&-Results/Class-Work-Area.md) as they finish. Two things will come up on almost every race day:
- A judge's penalty needs entering or correcting gate-by-gate — see [Correct a Gate Penalty](../How-To-Guides/Correct-a-Gate-Penalty.md).
- A competitor needs a re-run after a fault or interruption — see [Schedule a Re-Run](../How-To-Guides/Schedule-a-Re-Run.md).

If you're running Kayak Cross heats, they use a different, multi-boat timing panel — see [Run a Kayak Cross Heat](../How-To-Guides/Run-a-Kayak-Cross-Heat.md) instead of the standard On-Course flow.

If a bib never produces a result, [Handle a Missing Bib](../How-To-Guides/Handle-a-Missing-Bib.md) walks through tracking it down before you finalise results.

For how a race actually moves from Scheduled through to Official (and what each status locks or unlocks), see [Race Status and the Results Pipeline](../Explanation/Race-Status-and-the-Results-Pipeline.md).

#10. Publish and close out
Once a class's results are official, follow [Publish and Close Out Results](../How-To-Guides/Publish-and-Close-Out-Results.md) — printed reports, Live Internet publishing, and the standings/medallist reports that summarise the event.

#Where to go from here
- Something went wrong with a device or the software itself: check the [Log](../Canoe123-User-Interface/Log.md), or [log a reproducible software issue](../Logging-software-issues.md).
- Running a satellite Canoe123 Terminal for on-course judges: see [Canoe123 Terminal](../Canoe123-Terminal.md).
- Want to understand *why* something behaves the way it does, not just how to do it: see the [Explanation](../Explanation.md) section.
