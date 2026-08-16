For Canoe Slalom certain disciplines are related to each other.
To be very flexible the algorithm searches for related disciplines of the same class. Imagine you want to generate a Final Startlist, so the program looks for a existing phase result before, either a Semifinal, or a heat run etc. The number of qualifiers depending on the discipline can be set either on the phase itself or before, depends on the specific case.
There are supported progression paths, but still some other combinations could still run with some workarounds (Final B without Semifinal B etc.)
Setting a custom title a certain format could be used hiddenly, so a Heat+semifinal could be used for a Heat+Final format, renaming the semifinal, with the progression format of Heat+semifinal. Another example is , to use a semifinal+final progression format, renaming the semifinal as Heat run.

Here the supported paths of the discipline combinations, top to bottom is progression order.

[[_TOC_]]

#info, for schedulereport informations
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|info|inserts a information line on the printed schedule, can be used to show for example indicating a lunch break, coursesetting times etc.|||

#**Heat+Final**, new ICF Ranking race format from 2025 on.

|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Heats (Single Run)|Single Heat run|||
|Final|Final run|12||
|Event Result (Canoe Slalom)|Event Result is build out of Heats and Final results, used for cup calculations etc.|||

Workaround if a Final B is needed (all not qualified athletes):
The Final B start list has to be created manually. Helpful in this case is to have Bibs set eventwide and not on startlist. So typing Bibs in the startlist picks the right names.

#**Heat1+Heat2+Semifinal+Final (direct qualification)** 
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Heats 1st Run (direct Qual.)|First Heat run, number of direct qualifiers to Semifinal |20||
|Heats 2nd Run (direct Qual.,new startlist)|Second Heat run, number of qualifiers to fill up Semifinal|10|create startlist with or without DNS, same startorder as run 1|
|Semifinal|Semifinal run|||
|Final|Final run|10||
|Event Result (Canoe Slalom)|Event Result is build out of Heats, Semifinal and Final results, used for cup calculations etc.|||

#**Heat1+Heat2+Semifinal+Final (traditional 2 run in heats, better run qualifies)** 
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Elimination - 1st Run|Optional, elimination run1+run2 in tradtional format, better run progresses. Used to cut for Olympic progression numbers in Olympic Test Events, number of qualifiers to be set on|34||
|Elimination - 2nd Run|see 1st run above|||
|Heats 1st Run (trad. Format all 2 Runs)|First Heat run|||
|Heats 2nd Run (trad. Format all 2 Runs)|Second Heat run|||
|Semifinal|Semifinal run|30||
|Final|Final run|10||
|Event Result (Canoe Slalom)|Event Result is build out of Heats and Final results, used for cup calculations etc.|||

#**single run**, used for Forerunners for example
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Single Run|A single run with no connection to other phases.|||

#**Team runs**, for Worldchampionships
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Teams - Semi-final|Semifinal run in team format (3 athletes)||not used anymore|
|Teams - Final|Final run in team format (3 athletes)|5||

#**Single Team run**, used for Forerunners for example
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Teams (Single Run)|Semifinal run in team format (3 athletes)|||

#formats aside of ICF standards, **heat-semifinal-final**
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Heats 1st Run (trad. Format all 2 Runs)|First Heat run|||
|Heats 2nd Run (trad. Format all 2 Runs)|Second Heat run|||
|Semifinal|Semifinal run|30||
|Semifinal B|Semifinal B run, rest of not qualified from Heats1+Heats2|xx||
|Final|Final run|10||
|Final B|Final B run, qualified from Semifinal B|10||
|Event Result (Canoe Slalom)|Event Result is build out of Heats and Final results, used for cup calculations etc. main event only|||

#**single run**, used for Forerunners for example
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Single Run|A single run with no connection to other phases.|||

#**2 runs added**, old format to have 2 runs, with time added as overall result
There is only one startlist (same startorder for second run), the 2 runs have their own result with the 2nd run showing the overall result with added times of run1 and run2.
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|1st Run (Added runs)|A single run, which result is incorporated into run 2|||
|2nd Run (Added runs)|A single run, calculating a overall result adding run1 and run 2|||

#**2 runs better one counts**, old format to have 2 runs, with the better run as overall result
There is only one startlist (same startorder for second run), the 2 runs have their own result with the 2nd run showing the overall result with scoring the better run of run1 and run2.
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|1st Run (Better Run Scored)|A single run, which result is incorporated into run 2|||
|2nd Run (Better Run Scored)|A single run, calculating a overall result selecting the better run of run1 and run 2|||

#**2 Team runs better one counts**, old format to have 2 runs, with the better run as overall result
|**discipline**|**description**|**Qualifier number to be set on**|**options**|
|--|--|--|--|
|Teams 1st Run|A single run, which result is incorporated into run 2|||
|Teams 2nd Run|A single run, calculating a overall result selecting the better run of run1 and run 2|||


