---
title: "Macropad"
github: ""
description: "Just a macropad designed to work alongside the split keyboard i made a while ago"
created_at: "2026-11-22"
total_time: "19h"
---

# November 24, 2026: Made the PCB

![](https://fabricate.hackclub-assets.com/dbd1930888449b0813ea44c77948f1909b5c275d49d66dbbe680d96a12a19c5f/image-png/image.png)
Carpal tunnel speedrun
I landed on 22 switches with a rotary encoder along with using a ProMicro for the MCU
So i just made the PCB in ergogen and wired the PCB is kicad, next i will probably make the schematic for referencing. also i again forgot about having to wire both the sides of the diodes and keys, so i had to move all the wires and rewire the b.cu wires.

**Total time spent: 3h 30m**

# November 26, 2026: Made the schematic

I have decided to try and speedrun making the macropad because why not.
![](https://fabricate.hackclub-assets.com/444155a5e475ebc223d3a298e3e01c70b760d93bb1ad58467258fdba89c4445d/image-png/image.png)
So i decided to use 2 01x12 Connectors as symbols for the Promicro and just simple switches, diodes and rotary encoders (it took me wayyy too long to figure out how to wire the rotary encoder, actually pretty proud of myself for figuring it out)
![](https://fabricate.hackclub-assets.com/633f69c016ff6a4887e9c3d445e464f30c22b9714ca5d1c28a3e3175a76bef4f/image-png/image.png)

**Total time spent: 3h 30m**

# November 27, 2026: Made the case and assembled model

SO i got to making the case, making it using ergogen isnt that hard actually
![](https://fabricate.hackclub-assets.com/a3092b26de82a1c87809e5c708a97cda168de33bae05a66ed6a225f39adda1d0/image-png/image.png)
Making the switchplate was easy, for the bottom half i just offset the PCB edge by 0.4 mm For the 3d printer clearance and 3 mm for the walls along with making Mounting Holes for 2.2mm M.2 screws
![](https://fabricate.hackclub-assets.com/9238ffe0231a42286774e3443a84883cbacd84b7f76b9a9a894423fec8de9b3a/image-png/image.png)
Here's a screenshot of the assembled macropad design
![](https://fabricate.hackclub-assets.com/7c00473bcfaa270c5b9acb1fc13d967c3d3f1d76d2d40645c86881840f433331/image-png/image.png)
Well it was pretty easy to make the assembled design as i already had the 3D models from  my old scrappyKB project

Next i will probably make a github repository for it

**Total time spent: 4h**

# November 28, 2026: Added on/off switch and Battery Terminals

![](https://fabricate.hackclub-assets.com/40e8e41e2538ca333bbbc967d4c279b2b52a19660767ccbfc0267471bbc63f47/image-png/image.png)
![](https://fabricate.hackclub-assets.com/12157bc58959dc3b2e7de8e456d93ab8570de79de05b7886e075c99dc97d19bf/image-png/image.png)
added an on/off switch, and while rechecking my design i somehow made gemini 4 neon and gemini 4 hydrogen fight each other TT, kind of proud of myself for that
PS: ai was used in rechecking my final PCB design because i didnt trust myself anymore after forgetting to add a switch T.T
Here is a model of how the case looks like right now
![](https://fabricate.hackclub-assets.com/7118ec1606bd6c51f9eb2e25b78bbd370b3d1000d1eef2213505118abf6824d0/image-png/image.png)
After doing a few more final checks and writing a placeholder firmware i will probably ship it soon

**Total time spent: 3h**

# November 30, 2026: Wrote the firmware

![](https://fabricate.hackclub-assets.com/b7e29ebab45961130a4e2b95493279643626d29fa4b140912f14b74c8782918b/image-png/image.png)
So i wrote basic firmware for it (Just a numpad format for now, gonna add different layers later) 
All thats left is polishing it up and making the CAD files
PS: i used AI to confirm if my code was right
Life update: I have exams going on right now, fingers crossed i dont lose my streak TT

**Total time spent: 3h**

# December 1, 2026: Just added some filets and finishing touches

![](https://fabricate.hackclub-assets.com/d95974336d9728eaf7a5c330a92aee1cba96adb94429fde60becf88d8d9016d2/image-png/image.png)
Added filets around the USB plug and on/off switches and the edges of the case, i planned to make a graphic intrusion/extrusion but i dont think any printer will be able to make this much detail
![](https://fabricate.hackclub-assets.com/c4cb027b42bd499459e11d3a1169cfcedfd43265130d30ea89367680434d53db/image-png/image.png)
So i just went with an evangelion refrence:
![](https://fabricate.hackclub-assets.com/533b9d2f0d69a826c53f7b7c7b41de5e2637699035911dc41771e8bc472caa5f/image-png/image.png)

**Total time spent: 2h**
