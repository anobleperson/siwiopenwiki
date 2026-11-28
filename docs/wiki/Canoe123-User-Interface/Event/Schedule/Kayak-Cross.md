For Kayak Cross certain disciplines are related to each other.
To be very flexible the algorithm searches for related disciplines of the same class. Imagine you want to generate a Final Startlist, so the program looks for a existing phase result before, in this case a Semifinal etc. The number of qualifiers depending on the discipline can be set either on the phase itself or before, depends on the specific case.
There are supported progression paths, but still some other combinations could still run with some workarounds (cfreating a startlist of a heat phase manually etc.).
Setting a custom title at the Time Trials a Kayak Cross Individual race is obtained. 

> **Note:** the Time Trial only marks qualifiers if a Heats, Quarterfinals or Semifinals row exists for the **same class**. A Time Trial followed directly by a Final qualifies nobody. Generating the first bracket round also gives every qualifier a **new bib equal to their seed**. See [Set Up a Kayak Cross Event](../../../How-To-Guides/Set-Up-a-Kayak-Cross-Event.md).

Here the supported paths of the discipline combinations, top to bottom is progression order.

#**info**, for schedulereport informations
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|info|inserts a information line on the printed schedule, can be used to show for example indicating a lunch break, coursesetting times etc.|||

#**TimeTrial+Heats+QF+SF+FI**, official ICF format as of 2025
The elimination phase starts either with Heats or Quarterfinals. If it should start at Semifinals set 16 Qualified in TimeTrials.
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Time Trial (Kayak Cross)|Qualification run|32/24/16||
|Heats (Kayak Cross)|Heats heat runs|||
|Quarterfinals (Kayak Cross)|QF heat runs|||
|Semifinals (Kayak Cross)|SF heat runs|||
|Final (Kayak Cross)|Final heat run|||
|Event Result (Kayak Cross)|Event Result is build out of Time Trials, Heats, QF, SF and Final results|||

#French special format **TimeTrial1+TimeTrial2+Heats+QF+SF+FI**, better TT run qualifies.
The elimination phase starts either with Heats or Quarterfinals. If it should start at Semifinals set 16 Qualified in TimeTrials.
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Time Trial 1 (Kayak Cross)|Qualification run1|32/24/16||
|Time Trial 2 (Kayak Cross)|Qualification run1|32/24/16||
