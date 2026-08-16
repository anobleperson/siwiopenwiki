#How to activate Canoe123 on a new computer
Use this when you need Canoe123 licensed and running on a computer for an upcoming competition — either because it's a fresh install, or because a token has already been created for the event and you just need to add this computer to it.

[[_TOC_]]

##1. Do you already have a token for this event?
A single activation token covers one event (10 days before the first competition day to 2 days after the last, up to 6 competition days) and can be activated on up to 10 computers. Before creating a new one, check whether your organisation already has a token for this event — reusing it saves an activation slot.

##2. If not: create a new event licence
You need a SIWIDATA customer code first — see [New Customer](../Canoe123-User-Interface/Config/Licensing/New-Customer.md) if you don't have one.

With a customer code, go to **Config → Licensing → Create New Event License** and fill in the event details (description, place, ICF event ID, first competition day, number of days). Press **Create Event License Token**. See [Create New Event License](../Canoe123-User-Interface/Config/Licensing/Create-New-Event-License.md) for the full field reference —

**important:** the "Licensed Features" checkboxes on that screen don't actually control what you get. Whatever you check or uncheck, the token is always created with the same fixed feature set. If you need a non-standard feature set, contact SIWIDATA directly rather than relying on those checkboxes.

The new token, and a summary including the Live Internet session key/URL, will also be emailed to your customer code's address.

##3. Activate the token on this computer
Go to **Config → Licensing → Activate Event License**, enter the Customer Code and the Token, and press **Activate Token**. You'll be asked to confirm — the prompt tells you how many activations will be left afterwards, so you can see whether you're about to use your last one. Confirm, and the licence is bound to this computer.

Activation is tied to this computer's processor, not just to Canoe123 as software — that's why each computer you run Canoe123 on consumes one of the token's 10 activations, even if you reinstall Canoe123 later on the same machine. See [Licensing and Activation](../Explanation/Licensing-and-Activation-Model.md) for why.

##4. Check what you're now licensed for
Go to **Config → Licensing → Current Event License** to see the active licence: customer code, event, validity window, and licensed features. If the licence is expired or the computer's system date is wrong, this screen shows a prominent warning — fix the system clock first if you see the "INCORRECT SYSTEM DATE" message, since that will otherwise look identical to a genuinely expired licence.

##5. Forgot your password?
Go to **Config → Licensing → Forgotten Password**, enter your registered email, and press **Request Password** — see [Forgotten Password](../Canoe123-User-Interface/Config/Licensing/Forgotten-Password.md).
