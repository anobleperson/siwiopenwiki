#How to publish results live
Use this to get results flowing to the current Live Internet publishing system while your event is running. If you're not sure whether Live Internet is the right publishing path for your event, read [Which Publishing Path Do I Actually Use](../Explanation/Which-Publishing-Path-Do-I-Actually-Use.md) first.

[[_TOC_]]

##1. Confirm your licence covers it
Live Internet is a licensed feature. Check **Config → Licensing → Current Event License** — if it's included, you'll also see a **Live Internet SessionKey** and **Live Internet URI** listed there. See [Current Event License](../Canoe123-User-Interface/Config/Licensing/Current-Event-License.md).

##2. Check the server/URL
Go to **Config → Settings → Live Internet**. The **Live Internet Server** and **Live Internet URI** fields should already be filled in — they're populated automatically from your licence's session key, so you shouldn't normally need to type anything here. See [Live Internet](../Canoe123-User-Interface/Config/Settings/Live-Internet.md).

##3. Start publishing
From the main toolbar, use the **Live Internet ▾** dropdown and choose **Init Live Internet**. The button turns yellow while the service is active. See [General](../Canoe123-User-Interface/General.md) for the full toolbar.

##4. Keep it current
If results seem to be lagging on the live site, use **Update Complete Data** from the same dropdown to force a full resync, rather than waiting for incremental updates to catch up. If published PDF reports (see [Printed Reports](../Canoe123-User-Interface/Config/Settings/Printed-Reports.md) for the PDF-publishing toggle) aren't showing up correctly, use **Reindex Printed Reports**.

##5. Shut it down when you're done
Use **Shutdown Live Internet** from the same dropdown at the end of the event or session.
