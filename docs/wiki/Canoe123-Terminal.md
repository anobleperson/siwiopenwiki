#Overview

The **Canoe123 Terminal** can be used to view/enter/change penalties on course or in a race.
![image.png](../attachments/image-31c5b642-3d50-4101-bc47-c835ec4b4ca9.png)

#Download and Setup
https://siwidata.com/#/software
The zip archive has to be unpacked in a folder. Make sure that files are not blocked if coming from an internet source.

#Userinterface
![image.png](../attachments/image-97e8ce6c-e210-432d-aeed-ac100695077d.png)

The menu button row varies depending on the functionalty set in the program. The settings butoon is always available.
![image.png](../attachments/image-52ed0abc-e52c-4f10-a6cd-796f9e3eacb2.png)

The status bar shows informations if the **Canoe123 Terminal** is connected to the `Main` or `Backup` system (it can also be changed here), shows if there is a connection or not with Canoe123.
![image.png](../attachments/image-ce82e5f5-6a3e-4f3a-9e43-bb621ee5e6fb.png)

![image.png](../attachments/image-74036938-41f0-4bbe-a708-a43602e22f49.png)

#Configuration
**Canoe123** has to be configured ![image.png](../attachments/image-d17bc49b-176a-4fc9-bece-3954598eb5c1.png){: .inline-icon } so that data is send out (to Canoe123 Terminals). Depending on the configuration of **Canoe123 Terminal** the appearance may vary to allow different functions (Menu buttons, data panes etc.)
![image.png](../attachments/image-077a25c0-8506-44d4-9637-b262de5ea85c.png)

##Canoe123
In Canoe123 under `Settings` a interface has to be set, either UDP or TCP. This starts the sending of data. see also the Canoe123 Wiki page for the [Viewer](Canoe123-User-Interface/Config/Settings/Viewer.md) setting.
![image.png](../attachments/image-1ba9ac02-fd9a-4376-b229-78386edd46d6.png)

##Canoe123 Terminal
In the **Canoe123 Terminal** itself different options can be set to change the behaviour of the Canoe123 Terminal. Depending on the behaviour User interface elements are added/removed.

###Communication settings
The communication parts handles how the data is retrieved from Canoe123. 
![image.png](../attachments/image-10672f03-4e30-4e29-a134-3e05ef5e6693.png)

You to define the network adapter in use (especially if there are different conenctions set (WiFi, cabled network etc...))

There is an option to use `UDP Broadcasts` (not routeable), PCs running Canoe123 and Canoe123 Terminal have to be in the same physical network segement. Canoe123 Viewer setting has to be set accordingly.
The other option is to use `TCP` to connect to specific Canoe123 instances. One for Main one for Backup. Canoe123 Viewer setting (TCP Server) has to be set.

see [Canoe123 settings](Canoe123-Terminal.md#canoe123)

###Functionality settings
![image.png](../attachments/image-af6d68d8-6ca9-42c5-aaff-591e025e0060.png)

|**Feature**|**description**||
|--|--|--|
|`On Course Penalty Input`|On course Penalties can be entered, the input method/device in Canoe123 has to be set to ![image.png](../attachments/image-18b2e8d3-d323-41fa-a76b-5b13f6f55cde.png){: .inline-icon } Port 27334 as to be open in the firewall|![image.png](../attachments/image-264ef467-010b-4ed7-a5dd-0c61e91eb56d.png)|
|`Timing Controls and adding..`|The timing controls as in Canoe123 are added. Competitors can be put on course, removed and taken off from course, impluses can be cleared, see also next feature|![image.png](../attachments/image-9de8ef4b-c7f6-45d5-a826-87c96bd3ac32.png)|
|`Show Timing Impulses History`|Additionally to the previous feature you see also the timing impluse history and those impluses can be (re)assigned to competitors on course|![image.png](../attachments/image-e4750881-31eb-4711-8e62-e68f845423b5.png)|
|`Penalty Control Screen`|This feature shows all races not yet official and all penalties of the competitors of a selected race. see also next feature|![image.png](../attachments/image-bdd0936d-45cf-4f27-88ff-2a059c5eaa23.png)|
|`Allow unrestricted Penalty Editing`|In combination with the previous feature also editing of the penalties already in the system are allowed.||

