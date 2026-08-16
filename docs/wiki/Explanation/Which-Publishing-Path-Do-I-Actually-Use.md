#Which publishing path do I actually use?
The main toolbar has four different-looking ways to get results out of Canoe123: **Live Internet**, **Traditional Live Internet**, **CIS**, and **Web Scoring**. They sound similar, but they're in four very different states.

[[_TOC_]]

##Live Internet — current
This is the live publishing path to use for a new event. It's tied to your [licence](../Canoe123-User-Interface/Config/Licensing/Current-Event-License.md) (Live Internet is a licensed feature), configured under [Config → Settings → Live Internet](../Canoe123-User-Interface/Config/Settings/Live-Internet.md), and started/stopped from the **Live Internet ▾** dropdown on the [main toolbar](../Canoe123-User-Interface/General.md) (Init Live Internet / Shutdown Live Internet / Update Complete Data / Reindex Printed Reports). See [Publish Results Live](../How-To-Guides/Publish-Results-Live.md) for the steps.

##Traditional Live Internet — legacy, still present
A separate, older publishing path with its own toolbar dropdown (**Publish Event to Webserver (Init Live Results)** / **Shut down Live Results**). It's still on the toolbar and still works, but it's the previous generation of the same idea that Live Internet now covers. Unless your event specifically still relies on this path, use Live Internet instead.

##CIS — deprecated
The Commentator Information System is built on Microsoft Silverlight, which is itself deprecated technology. Canoe123's CIS toolbar entry (**Init Event to Commentator Information System** / **Shut Down Commentator Information System**) and its [settings page](../Canoe123-User-Interface/Config/Settings/CIS.md) are both still present and functional, but this is legacy — don't build a new event's commentary/info-display workflow around it if you have another option.

##Web Scoring — not supported at all
Unlike the other three, this one doesn't work regardless of configuration. It needed a webserver running on the internet to exchange data with the local Canoe123 installation, and that server was decommissioned because the feature wasn't used. The toolbar/settings entries are still visible, but there's nothing on the other end.

##Practical guidance
For a new event, use **Live Internet** and ignore the other three unless something specific about your event (an existing CIS-based commentary setup, for instance) requires them. If you're inheriting an older event configuration and see Traditional Live Internet or CIS actually in use, that's a sign it predates the current Live Internet system rather than a sign you should adopt it going forward.
