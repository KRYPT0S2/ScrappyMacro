# Scrappy Macro

Wireless 22 key macropad with a rotary encoder.

I made this macropad to go with my Scrappy Keyboard build for shortcuts, and a volume knob. I used KiCad to wire the PCB, Fusion 360 to make the case and switchplate, and Ergogen to generate the base layout, keeping everything cheap and sourced locally.

---

**Layout:** 22 keys + 1 EC11 rotary encoder with push button (23 inputs)

**Microcontroller:** Pro Micro nRF52840 board with onboard USB-C charging

**Power:** 3.7V 300mAh Li-Po cell

**Key Switches:** Gateron KS-3X1 Milky Yellow Pro 5-pin linear switches

---

## Design & Verification

### Schematic and PCB
* 5×5 COL2ROW key matrix with 1N4148 diodes for each key
* Dedicated EC11 rotary encoder footprint with push switch
* B.Cu and F.Cu GND copper plane
  
<img width="934" height="662" alt="image" src="https://github.com/user-attachments/assets/583fa5df-b7f2-4a4e-b474-2bde5e52afd7" />

<img width="656" height="646" alt="image" src="https://github.com/user-attachments/assets/61a8209d-2249-4437-83d7-73f0944c6eeb" />

<img width="646" height="638" alt="image" src="https://github.com/user-attachments/assets/b35ec7ad-8257-47bf-aebf-5e54b2f15016" />

<img width="556" height="508" alt="image" src="https://github.com/user-attachments/assets/7849b28e-8f33-4d64-8ec5-efb6617d9e24" />

### Enclosure and Switch Plate
* Modeled in Fusion 360
* Precise cutouts for rear USB-C port, underside power switch actuator, and rotary encoder
* Proper filleting for optimized comfort

<img width="768" height="486" alt="image" src="https://github.com/user-attachments/assets/4a9ce4be-c93a-4812-b0c0-896f965ab37d" />
<img width="972" height="586" alt="image" src="https://github.com/user-attachments/assets/5ce9eb7c-cc54-42a6-9341-610674dc05b7" />
<img width="916" height="562" alt="image" src="https://github.com/user-attachments/assets/957b690a-54a7-4663-add7-fd89797f5972" />


---

## Bill of Materials (BOM)

(Exchange rate: ~₹92.56/USD - ~$49.72 USD total.)

| Sr.no | Name | Footprint | Amt | Source | Unit Price (INR) | Total (INR) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Pro Micro nRF52840 (Type-C / nice!nano v2 pinout, incl. headers) | 24-Pin ProMicro THT | 1 | [Robu.in](https://robu.in/product/promicro-nrf52840-development-board/) | ₹889.00 | ₹889.00 |
| 2 | 1N4148 Fast Switching Diodes *(23 used + 7 spares)* | DO-35 Axial THT | 30 | [Robu.in](https://robu.in/product/1n4148-1w-zener-diode-pack-of-50/) | ₹1.00 | ₹30.00 |
| 3 | Hongyan EC11H 5-Pin Vertical Rotary Encoder w/ Switch | EC11 5-Pin THT | 1 | [Robu.in](https://robu.in/product/hongyan-ec11h-7ce20p1zd20-rotary-encoder-with-push-button-switch-vertical-plug-in-5-pin/) | ₹58.00 | ₹58.00 |
| 4 | Potentiometer Knob Rotary Switch Cap (15mm OD, 6mm Shaft, Black) | 15mm OD, 6mm Shaft | 1 | [Robu.in](https://robu.in/product/potentiometer-knob-rotary-switch-cap-black-color-pack-of-5-pcs/) | ₹19.00 | ₹19.00 |
| 5 | MSK12C02-HB Horizontal SMD Slide Switch (SPDT) *(1 used + 1 spare)* | SMD (SW_SPDT_PCM12) | 2 | [Robu.in](https://robu.in/product/msk12c02-hb-shou-han-horizontal-attachment-50ma-single-pole-double-throw-spdt-12v-10000-times-black-smd-slide-switches-rohs/) | ₹8.00 | ₹16.00 |
| 6 | EasyMech SS 304 M2 × 10mm CSK Philips Screws (25 pcs) | M2 × 10mm | 1 pack | [Robu.in](https://robu.in/product/easymech-ss-304-csk-countersunk-philips-head-m2-x-10-mm-bolt-25-pcs/) | ₹69.00 | ₹69.00 |
| 7 | 3.7V 300mAh LiPo Rechargeable Battery (Pack of 2, 32×20×6mm) | 2-wire leads | 1 pack (2 pcs) | [Amazon.in](https://www.amazon.in/dp/B0CYQ6H8FW) | ₹275.00 | ₹275.00 |
| 8 | Gateron KS-3X1 Milky Yellow Pro Linear Switches (5-Pin, 10-pack) | MX 5-Pin PCB Mount | 3 packs | [StacksKB.com](https://stackskb.com/store/gateron-ks-3x1p-pro-yellows/) | ₹190.00 | ₹570.00 |
| 9 | 1.8mm Thick XDA Blank 108 PBT Keycaps (90× 1u) | MX Stem | 1 set | [CuriosityCaps.in](https://curiositycaps.in/products/108-blank-thick-xda-pbt-keycaps?variant=50005998043417&country=IN&currency=INR) | ₹1,299.00 | ₹1,299.00 |
| 10 | Custom Macropad PCBs (ScrappyMacro v1.0.0, Black 1.6mm, 2-layer) | Custom FR4 (5 pcs) | 1 order | [JLCPCB.com](https://jlcpcb.com/) | ₹370.23 | ₹370.23 |
| 11 | 3D Printed Case & 1.5mm Switch Plate | PLA / PETG (~60g) | 1 set | printing legion / self | ₹0.00 | ₹0.00 |
| 12 | Shipping & Courier Charges (JLCPCB $9.36 + StacksKB ₹100 + Amazon ₹40) | Flat Rate | 1 | Various | ₹1,006.33 | ₹1,006.33 |
| **13** | **Total** | **Full Project Cost** | **—** | **—** | **—** | **₹4,601.56** |
