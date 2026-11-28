Classes are the base of a race or more races (Heats, Semifinal, Final), results of single races can be further calculated/divided into categories. Race results can be produced in full class mode or split by categories. 
![image.png](../../../attachments/image-69a5307a-4553-463e-9dde-469c702512d1.png)

#User interface
|**option**|**description**|
|--|--|
|![image.png](../../../attachments/image-896d1b24-7d5c-4538-b220-027380757a74.png)|Selected class to work on|
|![image.png](../../../attachments/image-70fe6eaf-c0f1-41a0-bb94-23d59f7824f9.png)|Delete the selected class|
|![image.png](../../../attachments/image-54af1fcc-c7fd-4214-accf-d6312f8abc53.png)|Un/collapse for sub array for category management|

##Toolbar
|**control**|**description**|
|--|--|
|Delete|Delete the selected class (same as the icon above).|
|Menu ▾|Dropdown with **Add ICF Classes** — adds the default ICF classes referenced below under "class definition" ([Tools](Classes/Tools.md)).|
|Class Archive (dropdown, top-right of the tab)|A dropdown for archived/removed classes — same idea as the Archive panel on [Participants](Participants.md). Purpose inferred from name/position only; not confirmed against a live screenshot.|

#class definition
|**columns**|**description**|
|--|--|
|Class-Id|A unique Id of the class, can be anything, ICF Ranking races import depends on the proper definition (as seen in the example on this page and the default ICF classes ([Tools](Classes/Tools.md))|
|Class|A unique Id/Text used as short description on reports|
|Long Title|A Text used on reports where it fits|
|Entry Fee|A entry fee, used on the participants report `Entries Summary` to calculate the entries fee per country/club|
|Bib Deposit|A bib deposit, used on the startlist report `Bibs by Country/Club` to calculate the deposit amount per country/club|
|ICFEventCode|The ICF Event Code setting is needed to be able to import the entries downloaded from SDP. Examples `SLM001`, `SLW002`. The codes can be found in the SDP download in the file `[dateTime]_COMMONCODES_EVENT_[ICFId].txt`. Pay attention that the assignment in SDP is based on the order the classes were added in SDP to the event, and are not hard encoded.|

#category definition
|**columns**|**description**|
|--|--|
|Category-Id|A unique Id of the category, can be anything.|
|Category|A Text used as short description on reports|
|Starting Age|The age the category starts, inclusive|
|Ending Age|The age the category ends, inclusive|
|Entry Fee|not used at the moment|

An example for a working classes setup and categories, suitable for import from SDP for a ICF Ranking Event.
![image.png](../../../attachments/image-ddfbe8f4-ca66-4407-aab9-9c6f73ecd835.png)
