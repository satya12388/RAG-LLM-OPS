# MCB Buying Guide: Miniature Circuit Breakers (Indian Homes)

- **Topic:** Circuit Protection & Safety — Overcurrent & Short-Circuit Protection
- **Standards:** IS/IEC 60898-1 (MCBs for Household Installations); Energy Limiting Class 3; National Electrical Code of India (NEC 2023)

## What an MCB Does (and Does NOT Do)
- **DOES protect:** Copper wall wiring against melting from sustained **overload** (thermal bimetallic strip, trips in 10–60 s) and exploding during **short circuits** (magnetic solenoid + arc chute, trips in < 10 ms).
- **DOES NOT protect:** Humans from electric shock. A lethal shock happens at **~30 mA (0.03 A)**, far below any MCB's 6 A–32 A rating. Human shock protection requires a **30 mA RCCB**.
- **Typical DB order:** `Incoming Supply → Main DP Isolator → 30 mA RCCB → Individual MCBs → Wall Cable → Appliance`
- **MCB vs Isolator:** Isolators look similar externally but have **zero automatic tripping mechanism**—never use an isolator in place of an MCB.

## Key Specifications (IS/IEC 60898-1 Faceplate Markings)
| Parameter | Recommended Indian Home Spec | Why It Matters |
|---|---|---|
| **Breaking Capacity (Icn)** | **10,000 A (10 kA)** inside a rectangular box | Max short-circuit fault current interrupted safely. Cheap 3 kA/4.5 kA units weld contacts shut and catch fire during real faults (apartment faults near 500 kVA transformers can exceed 6 kA). |
| **Tripping Curve** | **Type C** (`C6`, `C10`, `C16`, `C20`, `C25`, `C32`) | Trips magnetically at **5×–10× rated current**, tolerating brief 4×–6× startup inrush from ACs, fans, fridges, and mixers. **Type B** (3×–5×) nuisance-trips on motors; **Type D** (10×–20×) trips too late and lets thin wires melt. |
| **Energy Limiting Class** | **Class 3** (`3` in a small black square) | Highest arc suppression: clears short-circuit arc in < 5 ms and limits let-through energy (`I²t`) below 84,000 A²s to protect PVC conduits. |
| **Rated Voltage (Ue)** | **240 V~ (1-phase) / 415 V~ (3-phase), 50 Hz** | Handles Indian grid voltage swings/surges (270–300 V) without dielectric breakdown. |
| **Poles** | **Single Pole (SP)** for branch circuits; **Double Pole (DP)** for main incomer and high-draw water geysers | DP isolates **both Phase and Neutral**, protecting against neutral surges, back-feed, or phase-neutral reversal. |
| **BIS ISI Mark** | **IS/IEC 60898-1** with valid 7-digit **`CM/L-XXXXXXX`** licence | Screens out > 30% counterfeit market breakers with scrap bimetal strips or sub-gauge solenoid coils. |

## Recommended MCB & Wire Sizing by Circuit
| Circuit / Appliance | Recommended MCB | Wire Size (Copper FRLS) | Curve | Max Continuous Safe Load |
|---|---|---|---|---|
| Lighting, ceiling fans, low-power sockets | 6 A or 10 A SP | 1.5 sq mm | Type C | 1,300–2,200 W |
| Kitchen & utility 16 A power sockets | 16 A SP | 2.5 sq mm | Type C | 3,500 W |
| 1.0–1.5 Ton Inverter AC | 16 A or 20 A SP | 4.0 sq mm | Type C | 3,500–4,400 W |
| 2.0 Ton AC / 25 L Storage Geyser | 20 A or 25 A SP | 4.0 sq mm | Type C | 4,400–5,500 W |
| 3–5 kW Instant Water Heater | 25 A or 32 A DP | 6.0 sq mm | Type C | 5,500–7,000 W |
| Sub-distribution board incomer | 32 A or 40 A DP | 10.0 sq mm | Type C | Up to 8,000 W |

## 5 Counterfeit & Quality Tests
1. **BIS CARE app CM/L scan:** Verify the 7-digit `CM/L-XXXXXXX` licence displays exact brand, `IS/IEC 60898-1`, factory address, and **"OPERATIVE"** status.
2. **10 kA box check:** Faceplate must show **`10000`** (or `10kA`) in a rectangle with class **`3`** in an adjacent square (reject `3000`, `4500`, or blank).
3. **Neodymium magnet test on terminals:** Genuine brass/silver-plated copper cage clamps show **weak or zero pull**. Strong attraction indicates cheap zinc-plated mild steel that loosens, arcs, and melts under load.
4. **Weight & toggle feel:** Genuine 1P 16 A/20 A 10 kA MCB weighs **~110–130 g** with a crisp, zero-wobble toggle snap. Fakes weigh **< 80 g** and feel spongy/gritty (missing arc splitter plates).
5. **Screw torque test:** Firm tightening (~2.0–2.5 Nm with PZ2/slotted driver) should bite smoothly without stripping threads or cracking the polyamide casing.

## Common Mistakes & Recommended Brands
- **NEVER upsize a tripping breaker** (e.g., swapping 10 A for 25 A on 1.5 sq mm wire)—the wire becomes a concealed heating element inside the wall and risks fire. Upgrade wire to 4.0 sq mm first.
- **Avoid** 3 kA/4.5 kA builders-grade breakers and using isolators instead of MCBs.
- Ensure standard **35 mm DIN-rail** fit inside a double-door distribution board.
- **Trusted BIS-certified brands in India:** Schneider Electric (Acti9 / Easy9), Legrand (DX3 / RX3), Siemens (Betagard), Havells (Euroline), L&T Electrical.

## FAQ
**Q: Why won't an MCB trip if someone gets an electric shock?**
A: MCBs only protect wires from high currents (amps). Lethal human shock occurs at ~30 mA (0.03 A)—invisible to an MCB. You need a **30 mA RCCB** for shock protection.

**Q: Should I use Type B or Type C MCBs for my home?**
A: **Type C** (trips at 5×–10× rated current) for Indian homes—handles startup surges of ACs, fans, fridges, and mixers without nuisance tripping.
