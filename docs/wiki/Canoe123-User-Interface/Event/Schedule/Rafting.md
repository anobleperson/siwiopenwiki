The Rafting implementation resides from an event siwidata did a long time ago. Probably not complying to actual Rafting rules (Penalties etc...).

For Rafting certain disciplines are related to each other.
To be very flexible the algorithm searches for related disciplines of the same class. Imagine you want to generate a Final Startlist, so the program looks for a existing phase result before, in this case a Semifinal etc. The number of qualifiers depending on the discipline can be set either on the phase itself or before, depends on the specific case.
There are supported progression paths, but still some other combinations could still run with some workarounds (creating a startlist of a heat phase manually etc.).
Setting a custom title at the Time Trials a Kayak Cross Individual race is obtained. 

Here the supported paths of the discipline combinations, top to bottom is progression order.
[[_TOC_]]

#**info**, for schedulereport informations
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|info|inserts a information line on the printed schedule, can be used to show for example indicating a lunch break, coursesetting times etc.|||

#**Qualification+1/8+1/4+SF+FI**
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|RX Qualification|Qualification run|32/16||
|RX 1/8 Finals|1/8 heat runs|||
|RX 1/4 Finals|1/4 heat runs|||
|RX Semifinals|SF heat runs|||
|RX Finals|Final heat run|||
|RX Event Result|Event Result is build out of Qualification, 1/8, 1/4, SF and Final results|||

#**Head to Head (Rafting Slalom)** — not previously documented, lower confidence
A separate, head-to-head progression format exists in the application alongside the Qualification+1/8+1/4+SF+FI format above — its own captions explicitly label it "(Rafting Slalom)". Qualifier numbers and exact rules are not confirmed (no operational documentation found) — treat this section as a starting point, not a verified procedure:

|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Head 2 Head - Stage 1|First head-to-head stage|not confirmed||
|Head 2 Head - Stage 2|Second head-to-head stage|not confirmed||
|Head 2 Head - Semifinals|Semifinal stage|not confirmed||
|Head 2 Head - Finals|Final stage|not confirmed||
