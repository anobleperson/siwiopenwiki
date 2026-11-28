Here you can see the currently active license.
![image.png](../../../../attachments/image-62fff69e-056e-4ca9-ab9c-9da836436fb8.png)

This information is also shown after the startup of canoe123 (a separate, parallel set of controls showing the same data).
![image.png](../../../../attachments/image-caf66416-ae36-41ad-8875-14024195be16.png)

##Fields
|**field**|**description**|
|--|--|
|Customer Code|Your customer code (the account the active token was activated with).|
|Token|The active license token.|
|Event|The event description the token was created for.|
|Validity|The date range the license is valid for.|
|Licensed Features|The comma-separated list of features this token includes (see [Create New Event License](Create-New-Event-License.md) for what the feature codes mean).|
|Live Internet SessionKey|The event's live-results session key.|
|Live Internet URI|The event's live-results URL (`https://siwidata.com/canoe123/live?SessionKey=...`) — built directly from the SessionKey above. This value also feeds the [Live Internet settings tab](../Settings/Live-Internet.md)'s display automatically.|

A red warning line appears above these fields (hidden the rest of the time) if there's a problem:

- **"!!! NOT LICENSED FOR TODAY !!!"** — the current date falls outside the license's validity window.
- **"!!! INCORRECT SYSTEM DATE !!!"** — the PC's system clock looks wrong/invalid, so validity can't be properly checked.
