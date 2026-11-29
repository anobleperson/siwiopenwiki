The Course Data pane allows the management of different courses.
![image.png](../../../../attachments/image-6defe6b5-10c9-4767-b152-f8bb3b742760.png)

#General information
The course is used first of all to keep track of penalties an athlete does. Furthermore the course is also triggering timing relevant things (split times). The course section setup is the configuration for Scoring devices as Android App, networked pocket PC etc.).
One important thing is that all sections must end with a sector hut (![image.png](../../../../attachments/image-11eb3efe-6e8f-422a-b61b-69402e89770c.png)). 

#Multiple courses and which race uses which
An event can hold more than one course, for example a slalom course and a Kayak Cross course on the same water. Each course has its own number (Course 1, Course 2, ...).

- **Create or switch courses** with the Course # paging in the editor toolbar (previous/current/next). Paging to a number that doesn't exist yet creates a new, empty course with that number.
- **Assign a course to a race** in the [Schedule](../Schedule/General.md): every schedule row (unit) has a course number column. Enter the number of the course that unit runs on. The course itself doesn't list its races — the link is only made from the schedule side.
- **Default:** a new schedule row uses course `1`. If you only have one course, you don't need to touch the column.
- **Which course the editor opens on:** the course of the race that's currently running, or otherwise the next race that hasn't finished yet.
- **Editing a course** changes it for every unit whose course number matches, so make sure races on different layouts point to different course numbers before changing gates.

Example: slalom heats and finals use course `1`, the Kayak Cross time trial and heats use course `2`. Set the course number to `2` on all the Kayak Cross rows in the schedule.

#Course editor elements
Summary of a course to verify the setup:
![image.png](../../../../attachments/image-8fd3bbce-ba78-4183-bc9d-e5b32ed08183.png)

|**Editor Elements**|**description**|
|--|--|
|![image.png](../../../../attachments/image-648e44d7-0348-4225-aa37-cb7c96105ba9.png)|Select the course to work on (Course #, with previous/current/next paging)|
|![image.png](../../../../attachments/image-0b3aabc8-0ef2-4ab8-b1e4-30cc23f082f0.png)|Selector of a element to work on|
|![image.png](../../../../attachments/image-80f29d28-792a-4cda-95a6-65981b0a360b.png)|Remove the selected element|
|![image.png](../../../../attachments/image-83429591-048d-4d88-9bbc-89df63dd7147.png)|Add a green gate at the actual selected position, else at the end (the tooltip calls this a **downstream** gate)|
|![image.png](../../../../attachments/image-449cf8ce-95da-4228-9e2f-0ff22bb2b5d7.png)|Add a red gate at the actual selected position, else at the end (the tooltip calls this an **upstream** gate)|
|![image.png](../../../../attachments/image-974f37b9-0166-4c57-abc4-b10a5330e87a.png)|Add a split time at the actual selected position, else at the end|
|![image.png](../../../../attachments/image-11eb3efe-6e8f-422a-b61b-69402e89770c.png)|Add a sector hut (end of section) at the actual selected position, else at the end|
|![image.png](../../../../attachments/image-0ff60169-3d08-4cf2-9d84-25958436b3f3.png)|Move a selected element up or down|
|![image.png](../../../../attachments/image-46be60d7-919b-4582-b175-63d8c11b6b44.png)|Add a kayak cross roll zone at the actual selected position, else at the end|
|![image.png](../../../../attachments/image-73b97d8c-1df1-4a09-9453-eb7c7d3edea4.png)|Add a kayak cross start at the actual selected position, else at the end|
|![image.png](../../../../attachments/image-adedfae8-ff7d-4d21-8b5b-42c6193c6ad6.png)|Create a "standard" Cross course for quicker setup, this is longest course the rules allow. Move elements up and down, or add and delete, as there are only green gates added by default|
|(status text, no dedicated icon)|A small status/validation message area at the end of the toolbar (blank until there's something to report).|

The created Kayak Cross course:
![image.png](../../../../attachments/image-873fc982-82f5-40f9-834d-12c82082d725.png)

An example of a Slalom course:
![image.png](../../../../attachments/image-1dbe8ab7-d673-4339-9511-c7be5a4affe9.png)
