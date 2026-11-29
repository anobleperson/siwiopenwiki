Best practise is to add all schedule item in their cronological order, although there exist a functionality for moving items around later to keep the order ascending.
Before adding single items the [Classes](../Classes.md) to be used have to be defined first.

#Menuitems
|**Menuitem**|**description**|**caveats**|
|--|--|--|
|![image.png](../../../../attachments/image-feae0bd6-c287-4738-8386-98ada66194fc.png)| delete a row|if the row is not moved first at the end a hole in the order will be created|
|![image.png](../../../../attachments/image-672cc8ff-df73-49bb-a9cf-51c2a21aa3fd.png)|Tools to assist in adding scheduleitems|neglected, not really used at the moment|
|![image.png](../../../../attachments/image-e036ac1c-0a1b-43ea-a40a-d08d6d0dc0d7.png)|move a row up or down|recalculations of starttimes / Bibs etc have to be triggered, takes some time|
|![image.png](../../../../attachments/image-9aa4ca8f-c19a-47e6-a51c-8e616b7b25fd.png)| rows are reordered by starttime|not possibile when +times ![image.png](../../../../attachments/image-31d4e657-5954-43ec-8b70-0a81be5efbdd.png){: .inline-icon } are used for continous starttimes|
|![image.png](../../../../attachments/image-3cc2895f-e09b-43c3-b817-152d1f6892f0.png)|toogle button to show additional columns|was used for worldcup TVS video creations and to handle streams|
|![image.png](../../../../attachments/image-76961860-c9af-4fa9-ac53-a23e053ca0f4.png)|A report from the dropdown can be selected to be generated.|A competitionschedule is the only available report at the moment ![image.png](../../../../attachments/image-79d83ba8-5147-4682-8095-62458c5c3f6c.png){: .inline-icon }|

#Filter row
![image.png](../../../../attachments/image-d8eee43b-d2bb-420e-a846-32b607910aea.png)
With the filter row you can filter on existing values in columns or `custom` values along `Blanks` and `NonBlanks`.
![image.png](../../../../attachments/image-34e18907-a798-4f1a-b0e8-2fba1e364031.png)

#Columns
With clicking on a column title you can sort by that column ![image.png](../../../../attachments/image-5a566061-68ce-4863-8cad-60934ef15b33.png){: .inline-icon } or ![image.png](../../../../attachments/image-8b4c63fc-9639-42ee-9d11-3f7f1fcc1849.png){: .inline-icon }

|**column**|**description**|**caveats**|
|--|--|--|
|![image.png](../../../../attachments/image-bb3fb8cf-70a8-45a9-9495-91a8213455ed.png)|number to order rows|can not be modified|
|![image.png](../../../../attachments/image-e9521a5d-cb09-4321-b559-188dcdd61919.png)|Date||
|![image.png](../../../../attachments/image-c76c26dd-2bd7-44bc-8538-3e5aee0b8893.png)|Starttime of the unit, either fixed ![image.png](../../../../attachments/image-764f6fb5-0c8c-4df5-b3ee-2ad907a79ada.png){: .inline-icon } or relative ![image.png](../../../../attachments/image-c2503548-8d25-4f23-93c9-bef54e4a0cae.png){: .inline-icon } `hh:mm:ss` or `+m:ss`| with +times the startlists have to be created in chronological order to get valid starttimes for the next races. Also on changes in a startlist (adding/removing competitors) the starttimes have to be recalculated see [Start Lists](../../Start-Lists.md). It is easy to mess up/forget about this.|
|![image.png](../../../../attachments/image-2deb88d6-50ab-4750-86c4-dfb2c7a67488.png)|Class in use |This is a grouping factor (heat run, semifinal, final, event result)|
|![image.png](../../../../attachments/image-1e4d44ec-77bc-48ae-8727-ff25bcd0bc83.png)|The race type in use|eg. Heat run 1 , Semifinal, Final, etc. see sub sections under [Schedule](../Schedule.md) for a specific Discipline as Canoe Slalom, Cross, etc.|
|![image.png](../../../../attachments/image-afac2034-b8d5-4f16-aa8c-2457b9a25d7b.png)|The first Bib number of the unit, either fixed ![image.png](../../../../attachments/image-4937c8bb-5d0f-4853-a9c1-abfcf39a3fdb.png){: .inline-icon } or relative ![image.png](../../../../attachments/image-2c81c9a7-a2de-4fb4-af4a-e46966432281.png){: .inline-icon }|with +bibs the startlists have to be created in chronological order to get valid Bibs for the next races. Also on changes in a startlist (adding/removing competitors) the Bibs have to be reassigned see [Start Lists](../../Start-Lists.md). It is easy to mess up/forget about this.|
|![image.png](../../../../attachments/image-ea8337ce-16d4-44e2-b337-99146217af63.png)|The startinterval is set in `m:ss` ![image.png](../../../../attachments/image-b134455c-cadc-4897-aa3d-e3230e33d3c8.png){: .inline-icon }|additional time to single startintervals can be added in the Startlist itself. see [Start Lists](../../Start-Lists.md). For example for a break after the 6th in Finals of 12 starters.|
|![image.png](../../../../attachments/image-e7bdcdbe-a364-4e9d-869f-122ec346b68d.png)|Number of the jury|A Jury is normally only the chiefjudge, which is printed in a box on official reports. see [Jury & Officials](../Event-data/Jury-&-Officials.md)|
|![image.png](../../../../attachments/image-d77945e0-015e-4746-990e-5d349accdc5a.png)|Number of the course for this unit|Defaults to `1`. When the event has more than one course (e.g. slalom and Kayak Cross), set this to the course the unit runs on. See [Course Data](../Event-data/Course-Data.md#multiple-courses-and-which-race-uses-which)|
|![image.png](../../../../attachments/image-76e43ee6-889b-4b7c-b998-3b9bf73652f3.png)|The status of the unit ,`Scheduled`, `Startlist`, `Unofficial`, `Official` etc.|The status is set manually and should be used accordingly. As for example the Status Startlist locks a unit's startlist so it can not be changed accidentally (automatic Bibs, starttimes etc.)|
|![image.png](../../../../attachments/image-366b5f2b-b524-49ac-b287-6a16263497c7.png)|Number of athletes Qualified|Depending on the discipline it can be interpreted differently. Either as qualifying in this unit for the next phase (Heat1 (direct qualifi..) and Heat2 (direct qualifi...) to Semifinal or Qualified from previous phase to this unit.|
|![image.png](../../../../attachments/image-65088194-7fe4-43c3-a7ae-e6b90cee84ac.png)|Attribute Id in use|not really used anymore|
|![image.png](../../../../attachments/image-6feb6a81-6cc7-4134-bbdd-1bd69913dd86.png)|Number of the Point table in use|This allwos to print Points on a result list (either static or calculated points (ICF Ranking). see [Point tables](../../Extra/Point-tables.md)|
|![image.png](../../../../attachments/image-71aba168-6a68-4277-b9e5-e5ef26818b18.png)|A Text field to give the unit a fixed title instead of a generated one out from class and discipline in use.|Can be used to hide a Semifinal as Final for a heat+final race format.|

#Advanced columns
Hidden by default — revealed with the toggle button described above (see menu items). These are legacy columns with no on-screen caption, tied to the deprecated World Cup video workflow (see [Config → Settings → Session](../../Config/Settings/Session.md), also deprecated):

|**column**|**description**|
|--|--|
|Odd-start video ID|Video identifier for odd-numbered bibs/starts, used by the deprecated video workflow.|
|Even-start video ID|Video identifier for even-numbered bibs/starts.|
|Odd-start video time|Video start time for odd-numbered bibs/starts.|
|Even-start video time|Video start time for even-numbered bibs/starts.|
|Qualification info|Free-text qualification note for the unit — not confirmed against a live screenshot.|
|Unlabeled column|Not confirmed against a live screenshot; likely a race/schedule/course code of some kind.|
