# Home Inverter Buying Guide (Indian Homes)

- **Topic:** Home Appliances & Efficiency — Home Inverters / Home UPS
- **Standards:** IS/IEC 62040 series (Uninterruptible Power Systems)

## Types of Home Inverters
- **Home inverter / Home UPS:** Standard backup system running essential loads during power cuts (UPS-type switches faster for computers/routers).
- **Solar-ready inverter (PCU):** Includes a built-in solar charge controller to accept solar panels alongside mains.
- **Hybrid inverter:** Manages solar, battery, and mains together for larger setups.

## Key Specifications & Recommendations
| Parameter | Recommended Indian Home Spec | Why It Matters |
|---|---|---|
| **Capacity (VA) vs Watts** | `(Total running W / 0.8) × 1.20 to 1.25` headroom, rounded up to next standard VA (e.g., 700–1,100 VA for small home) | `Watts ≈ VA × 0.8` (power factor). A 1,000 VA inverter safely runs ~800 W. Undersized overloads during cuts; oversized wastes idle power. |
| **Output Waveform** | **Pure sine wave** | Matches grid power—fans stay quiet, LEDs don't flicker, TVs/computers/routers run safely. Square/modified sine wave causes humming, motor heating, and electronics issues. |
| **Battery Voltage & Count** | **12 V** (1 battery, typically up to ~1,100–1,450 VA); **24 V** (2 batteries in series, typically >= ~1,650 VA) | Higher voltage reduces cable current and heating. Always follow exact battery count and Ah range in manual; never mix old/new or mismatched batteries. |
| **Compatible Battery Type & Ah** | Must explicitly match battery chemistry (tubular, flat plate, VRLA, lithium) and Ah range (e.g., 80–220 Ah on 12 V) | Lead-acid chargers harm lithium batteries; weak chargers undercharge large batteries and shorten life. |
| **Mains Input Voltage Range** | Wide range (e.g., ~90–280 V) | Narrow ranges cause unnecessary switches to battery on voltage dips, draining backup cycles. |
| **Changeover Time** | **~10–20 ms or less** (UPS-type) if running PCs/routers | Prevents computer reboots, dropped video calls, and light flicker. |
| **Charging Current** | Matched to battery Ah per manual | Too low leaves battery undercharged after outages; too high overheats and shortens battery life. |
| **Protections** | Overload, short-circuit, low-battery cut-off, reverse polarity, thermal protection | Prevents fire and permanent damage to inverter/battery. |
| **Idle (No-Load) Draw** | Low stated idle draw + eco/power-saving mode | Inverter runs 24/7. At ~25 W idle, it consumes ~18 units/month (~₹108/month at ₹6/unit). |
| **Warranty** | >= 2 years written warranty (many offer longer) + local service centre | Note exclusions (wrong battery, poor ventilation). |

## Sizing Formulas & Worked Example
- **Sample essential load:** 3 regular ceiling fans (3 × 75 W = 225 W) + 4 LED bulbs (4 × 9 W = 36 W) + 1 TV (100 W) + 1 router (10 W) = **371 W**.
- **Inverter VA sizing:** `371 / 0.8 ≈ 464 VA`. Add 20–25% headroom → `~560 VA` → choose next standard size: **700 VA**.
- **Battery Ah estimate:** `Ah ≈ (Load W × Backup hrs) / (Battery V × 0.8)`
  - 4 hrs on 12 V at 371 W: `(371 × 4) / (12 × 0.8) ≈ 155 Ah` → **150 Ah** battery.
  - With BLDC fans (30 W each instead of 75 W), total load drops to **236 W**, needing only **~98 Ah** for 4 hrs.
- **Loads to KEEP OFF a normal home inverter:** AC, geyser, iron, water pump, induction cooktop, microwave, and washing machine with heater (heavy current drains battery in minutes or overloads inverter).

## Electrical Wiring & Safety Requirements
- **Dedicated backup circuits:** Route only essential circuits (lights, fans, TV, router, chargers) through inverter output; keep heavy loads separate.
- **Breakers & shock protection:** Proper MCBs on backup circuits and inverter mains input; keep backup circuits behind a **30 mA RCCB**.
- **Backfeed hazard:** Never connect inverter output to the mains supply side—can energise utility lines and endanger workers.
- **Battery cables & earthing:** Short, thick recommended cables with tight lugs (loose terminals overheat); inverter body must be properly earthed.
- **Placement:** Dry, ventilated spot away from heat and **outside bedrooms** (flooded batteries release hydrogen while charging).

## Pre- & Post-Installation Checks
- Confirm inverter voltage, battery count, supported battery chemistry, and Ah range match your battery.
- Verify rated VA, waveform, input voltage range, warranty card, and invoice.
- Perform live mains-off test: check smooth changeover, no flicker, no overload under typical load.
- Confirm unobstructed ventilation and non-bedroom placement.
- After running on battery, verify terminals/cables are not hot and fan/display work properly.

## Maintenance & Common Mistakes
- Test monthly by switching off mains for a few minutes; keep flooded batteries clean, ventilated, and topped up with distilled water.
- Never mix old and new batteries.
- **Avoid:** Buying by VA alone (ignoring waveform/protections), connecting heavy loads (AC/geyser), or DIY changeover wiring.
- **Common brands in India:** Luminous, Microtek, Exide, Livguard, Okaya, Genus, Su-Kam, Amaron, Eveready.

## Safety Note
Switch off both inverter and mains before maintenance. Never backfeed mains supply. Have a licensed electrician verify changeover wiring, MCBs, RCCB, cables, and earthing.

## FAQ
**Q: What is the difference between VA and watts?**
A: VA is apparent power; watts are real power used by appliances. `Watts = VA × power factor` (typically 0.8), so 1,000 VA ≈ 800 W usable. Size VA by dividing total watts by 0.8 and adding 20–25% headroom.

**Q: Difference between an inverter and a home UPS?**
A: A UPS-type inverter has a much faster changeover (~10–20 ms or less) so computers and routers don't reboot during a power cut.
