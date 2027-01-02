# Power: battery → 5 V → Pi

Checked 2026-12-24. Read this before buying the power board — the upstream
BOM's board is too small for a Pi 5 deck.

## The finding

The upstream DFCD build uses a **Joy-IT PiEnergy Mini** (Joy-IT part RB-PE01).
Joy-IT's own page lists it as **6–36 V in, 5.1 V out, up to 3 A**
(<https://joy-it.net/en/products/RB-PE01>). Our earlier `BOM.md` said "5.1 V / 5 A";
that was wrong.

3 A is fine for a bare Pi 4, but this deck also runs a 10.1" screen, an RGB
keyboard, the trackball and the comms module from the same 5 V rail.

## Power budget (rough, at 5 V)

| Load | Typical | Heavy (FreeCAD / LLM / LoRa TX) |
|---|---|---|
| Pi 5 8GB + active cooler | 4 W | 8–10 W |
| Pi 4B 4GB | 3 W | 6 W |
| 10.1" 1280×800 HDMI panel + USB touch | 4 W | 5–6 W |
| 60–65% RGB keyboard | 0.5 W | 1.5 W |
| Trackball (Marble PCB) | 0.1 W | 0.1 W |
| Comms module (Pico + PN532 + LoRa) | 0.3 W | 0.8 W |
| **Total with Pi 5** | **~9 W (1.8 A)** | **~15–18 W (3–3.6 A)** |
| **Total with Pi 4B** | **~8 W (1.6 A)** | **~12–14 W (2.4–2.8 A)** |

So: **Pi 5 + PiEnergy Mini runs out of current under load** (brown-outs,
the lightning-bolt warning, USB devices dropping). Pi 4B + PiEnergy Mini works,
with little spare.

## What to use

**Pi 5 (recommended board):** replace the PiEnergy Mini with one **5 A step-down
(buck) regulator that works from ≥5.5 V input**, e.g. the **Pololu D36V50F5**
(5.5–50 V in, 5 V out, 5.5 A typical, 25 × 25 mm;
<https://www.pololu.com/product/4091>; US$44.95 on Pololu, sold in Thailand
through DigiKey Marketplace). The cheaper **Pololu D24V50F5** (US$32.95, 5 A,
6–38 V in) also works; it needs about 6.2 V in at full load, so it gives up
the last few percent of a nearly flat NP-F pack (2026-12-27). Wire its output to the Pi's 5 V + GND header pins
and the screen/USB hub, then set:

```ini
# /boot/firmware/config.txt
usb_max_current_enable=1
```
```bash
sudo rpi-eeprom-config --edit     # add the line: PSU_MAX_CURRENT=5000
```

Without those two settings the Pi 5 assumes a weak supply (it can't do USB-PD
handshaking over header pins) and limits all USB ports to 600 mA.

Use the board's **J2 "PWR BUT" pads** for the deck's power button: press to boot,
press again for a clean shutdown.

**Pi 4B (budget board):** keep the **PiEnergy Mini**. It fits the upstream
chassis, has its own on/off button and talks to the Pi on GPIO4. Keep heavy USB
loads (extra drives) off the deck.

### Don't buy

- **XL4015 / XL4016 "5 A" buck boards** (the cheap blue ones on Shopee/Lazada):
  their chip needs about **8 V minimum input**. An NP-F pack is 8.4 V full and
  ~6 V empty, so they'd quit halfway through the battery.
- **TP4056 boards** as a Pi supply: they are 1 A single-cell chargers, not
  power supplies.
- **PiSugar 3 Plus** (from the July plan): it's a 5 V / 3 A, 5000 mAh UPS for a
  bare Pi. It doesn't fit this chassis and has the same 3 A ceiling.

## Battery and runtime

NP-F970 packs are 2S Li-ion: **8.4 V full, 7.2 V nominal, ~6.0 V empty**.
Clone packs labelled "10050 mAh" (72 Wh) usually measure closer to 50–60 Wh.

| Use | Average draw | Runtime per clone pack (≈55 Wh, 90% buck) |
|---|---|---|
| Terminal, notes, browsing | ~9 W | ~5.5 h |
| Mixed, FreeCAD now and then | ~12 W | ~4 h |
| Sustained FreeCAD / local LLM | ~16 W | ~3 h |

Two packs and a dual charger make it a full-day device; the battery module
is hot-swappable as long as you save your work first (there's no backup cell).

## Wiring rules

1. **Meter the 2B connector before first power.** The pogo layout is
   mirror-symmetric; a reversed pack kills the buck and the Pi.
2. **Fuse the battery positive**: a 5 A or 7.5 A inline blade fuse (or 5 A
   resettable polyfuse) right after the pogo pins.
3. **Thick, short 5 V wires**: 18 AWG (0.75 mm²) from the buck to the Pi header,
   under 15 cm. Thin Dupont leads drop enough voltage at 3 A to trigger the
   under-voltage warning.
4. Feeding the header pins **bypasses the Pi's USB-C input protection**, so set
   and check the buck output *before* connecting the Pi: 5.0–5.2 V with no load,
   ≥4.95 V under load (`vcgencmd pmic_read_adc EXT5V_V` on a Pi 5).
5. Check for warnings after an hour of real use:
   `vcgencmd get_throttled` → `0x0` means no under-voltage ever happened.
