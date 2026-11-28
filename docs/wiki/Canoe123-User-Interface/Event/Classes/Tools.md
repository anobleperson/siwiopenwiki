Via the tool menu entry `Add ICF default classes` ![image.png](../../../../attachments/image-40a3017e-a79d-4980-a974-662335cf6f69.png){: .inline-icon } you can add default ICF classes in 3 blocks:
1) for indivdual races (`MK1`, `WK1`, `MC1`, `WC1`,`XC2`,`FR`)
2) for team races (`MK1x3`,`WK1x3`,`MC1x3`,`WC1x3`,`XC2x3`)
3) for Kayak Cross (`MX1`,`WX1`)

##Detail
The actual sequence:

- The 5 individual-race classes (`MK1`, `WK1`, `MC1`, `WC1`, `XC2`) are added unconditionally, no prompt.
- You're asked **"Add Classes for Kayak Cross Events?"** — Yes adds `MX1`, `WX1`.
- You're asked **"Add Classes for Teams Events?"** — Yes adds `MK1x3`, `WK1x3`, `MC1x3`, `WC1x3`, `XC2x3`.
- Two more classes are then added unconditionally, not previously documented here: **`FR`** (Forerunners) and **`NA`** (Not entered/assigned).

This same "Add ICF default classes?" prompt also appears automatically when opening a new event that has no classes defined yet (message: "No classes defined. Should I add the ICF default classes to your Event") — not only when triggered manually from this menu.
