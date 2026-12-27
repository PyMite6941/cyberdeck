# First order: the parts that make a working deck

This is the shortest list that gets you a deck that boots, runs on its own
battery, has a screen, a keyboard and a pointer, and closes up in its printed
case. The add-on modules, panel buttons, radios and sensors can all come later:
the deck works without them. Written 2026-12-27 for a Bangkok build.

**You place the orders and pay.** Prices marked *checked* were read from the
shop's own page (date given). Everything else is an estimate from
`SHOPPING.md`, so write the real price in the box when you buy.

## Order the slow things first

The screen comes from AliExpress-type sellers (2–4 weeks) and the power board
comes from the US, so order those on day one. Everything else is days away.

## The list

### 1. Brain

- [ ] **Raspberry Pi 5 8GB**
  - RS Thailand ฿4,809.80 incl. VAT, in stock, free delivery over ฿2,500
    (*checked* from a stored copy of the page, date unclear, 2026-12-27)
  - ArtronShop ฿4,601 (*checked* 2026-12-24, flash-sale price, stock not shown)
  - Avoid marketplace listings at ฿8,000+: that's markup, not a better board.
- [ ] **Official Pi 5 Active Cooler**: ~฿250–350 (Waveshare lists it at US$5.99,
  stored copy, 2026-12-25)
- [ ] **SanDisk Extreme 64 GB microSD (A2)**: ~฿350–450. The official 64 GB card
  was sold out at ArtronShop on 2026-12-24.

### 2. Power (read `docs/POWER.md` once before buying)

- [ ] **Pololu D36V50F5** 5 V 5.5 A buck regulator: US$44.95 on pololu.com, or
  DigiKey Marketplace Thailand (ships from the US). *Checked* 2026-12-25 (stored
  copy). Don't swap in a cheap XL4015 board: it needs 8 V in and the battery
  drops below that.
- [ ] **NP-F970 battery ×2** (Neewer/Powerextra class): ~฿900–1,400 each. One
  runs the deck while the other charges.
- [ ] **NP-F dual charger**: ~฿400–600
- [ ] **Inline blade fuse holder + 7.5 A fuse**: ~฿40–80
- [ ] **18 AWG silicone wire**, red + black, 1 m each: ~฿60–100
- [ ] **Pogo pins ×2** (battery contacts): ~฿60–100
- [ ] **One 2B aviation connector pair** (battery module to the deck): part of
  the connector set in `SHOPPING.md`. You can buy only this pair now and the
  rest when you add modules.

### 3. Screen, keyboard, pointer

- [ ] **10.1" IPS touch screen, 1280 × 800, HDMI + USB touch**: ~฿2,000–2,800.
  The screen frame was drawn around this panel. Cybertice's ฿3,450 screen is
  1024 × 600 (*checked* 2026-12-24); buy it only if its outer size is about
  229 × 149 mm.
- [ ] **Micro-HDMI 90° ribbon adapter + 50 cm HDMI ribbon**: ~฿150–250
- [ ] **60–65% mechanical keyboard, 310 mm wide or less** (Royal Kludge R65
  class): ~฿900–1,500. Measure before you buy; the keyboard bay is fixed.
- [ ] **Pointer**, pick one:
  - **Used Logitech Trackman Marble** (Kaidee, Facebook Marketplace, eBay):
    ~฿800–1,500. The trackball module was drawn around it, so it just works.
    **Easiest for a first build.**
  - **DIY trackball** (Pico + sensor + the printed cradle,
    `os/upgrades/trackball-module/`). The PMW3360 breakouts from Tindie and
    Lectronz were **out of stock** when checked (2026-12-27). Lectronz's
    **PMW3389** breakout is the same size with the same 24 mm holes and pin
    names (US$27.76, stored copy from 2026-10-25), so it fits the cradle, but
    the 3389 needs its own sensor firmware file, so the firmware would need a
    small change first. Save this for after the deck works.

### 4. Case hardware

- [ ] **M2.5 + M3 screws with heat-set inserts** (assortment): ~฿250–400
- [ ] **8 mm steel rods ×2 + LM8UU bearings** (screen slide): ~฿250–450
- [ ] **PETG filament, 1.5 kg**: ~฿500–700

### Rough total

**About ฿14,000–19,000** for everything above. The two biggest swings are
the Pi price and the buck regulator's shipping from the US, which wasn't
checked.

## Can wait until the deck works

Panel buttons, LEDs and rotary encoder, the full aviation connector set, the
privacy switch module, the comms module (NFC + LoRa), SDR, the net module, the
camera module, the DIY trackball, an NVMe SSD, the RTC battery and the sling.
They're all in `SHOPPING.md` and `docs/ADD-ONS.md`.

## Print while you wait (A1, PETG)

In this order, so the first prints tell you whether your tolerances are right
before you spend filament on the big parts (`docs/PRINTING-A1.md` has every
file):

1. **One picatinny clamp.** Check it slides onto the rail snugly. If it's tight
   or loose, adjust before printing the rest.
2. **Battery module.** You can test it with a battery as soon as the packs and
   pogo pins arrive.
3. **Central unit** (the main body), then the **screen frame**.
4. **Trackball module** (and the sensor cradle if you go DIY).
5. Left-side modules and the remaining clamps.

## When the parts arrive

Follow `docs/GETTING-STARTED.md` from step 3: bench test on the desk with loose
wires, set the buck to 5.0–5.2 V with a meter **before** it touches the Pi,
then install the OS layer.
