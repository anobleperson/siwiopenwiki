Creating a new event license will generate a token to activate canoe123 for the period of the event. 10 days before first competition day until 2 days after last competition day. A maximum of 6 competition days can be set.
The license can be activated 10 times (so to say on 10 different computers). A popup after an activation will tell you how many activations are still left for this token — see [Activate Event License](Activate-Event-License.md) for the exact wording and the per-PC activation mechanism.

|**field**|**examples**|**description**|
|--|--|--|
|Customer Code|kpm, ksa, csnz, cbca, bcu, suicanoe, svkcanoe|your customer code from registration with siwidata|
|Password||the password of that Customer Code user|
|Event Description|2025 ICF CANOE SLALOM WORLD CUP 5, 2025 ICF Ranking Race |It has to be unique, best practice put a season year, so next season the main event name is the same but season differs|
|Place|Augsburg, Penrith, Merano|The place where the Event is hosted. |
|(ICF) Event Id|merano2025, 2731|This Id has to be unique as it is used for the live session link. It can be numeric or alphanumeric |
|first Comeptition Day||license starts 10 days before this date |
|Number of days|1 to 6| license ends 2 days after the last competition day|

On-screen note (verbatim, next to the fields above): *"Note: Number of competition days and first competition day must be correct. The license will be valid 10 days before and 2 days after this dates. Each event needs a unique license and description. If there is the word TEST in the description, this will be considered a free of charge test license."*

![image.png](../../../../attachments/image-2e6aed9a-e5a2-49d3-8309-9fd437d137f7.png)

##Licensed Features checklist — does not actually control what you get
The screen also has a "Licensed Features" checklist with these 11 items and their per-day (or per-event, for Live Internet) prices:

|**checkbox**|**price**|
|--|--|
|Full Race Management|€10/day|
|Report Designer|€5/day|
|Online Timing|€5/day|
|Online Scoreboards|€5/day|
|Running Time TV interface|€15/day|
|Local CIS|€5/day|
|Live Internet (S)|€5|
|Live Internet (M)|€10|
|Live Internet (L)|€35|
|Local Scoring|€5/day|
|Web Scoring|€10/day|

**Important: checking/unchecking these boxes has no effect on the token you actually get.** The token request always sends the same fixed feature set regardless of what's checked: Full Race Management, Report Designer, Online Timing, Online Scoreboards, Running Time TV interface, Local CIS, Live Internet (L tier), Local Scoring, and Web Scoring. The Live Internet S/M tiers are never requestable from this screen regardless of what's checked. If you need a different feature set than the fixed one above, contact SIWIDATA directly rather than relying on this checklist.

After filling all fields the `Create Event License Token` button will trigger the creation of the token. The token will be shown on this screen (the response from the license server is shown directly, including errors if something goes wrong). Additionally a summary email of the activation will be send to your Customer Code email address. It includes the token and the livelink.

```
From: SIWIDATA Online Services <services@siwidata.com>
Sent: Thursday, April 24, 2025 2:24:32 PM  
To: your customer code email address  
Cc: your customer code email address  
Subject: You have created a Canoe123 event!

You have created a new Event for Canoe123.  
  
Your Customer Code       : kpm  
Event                    : DKV Sichtung Teil 2  
Place                    : Kanupark Markkleeberg  
From                     : 5/2/2025  
Competition Days         : 3  
  
Activation Token         : the tokencode  
  
Live Internet SessionKey : kpm.2025050200  
Live Internet URI        : [https://siwidata.com/canoe123/live?SessionKey=kpm.2025050200](https://siwidata.com/canoe123/live?SessionKey=kpm.2025050200 "https://siwidata.com/canoe123/live?SessionKey=kpm.2025050200")
```
