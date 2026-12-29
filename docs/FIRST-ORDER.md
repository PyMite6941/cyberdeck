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

- [ ] **5 V 5 A buck regulator**, pick one (both Pololu, same build quality):
  - **Pololu D24V50F5**: US$32.95 (*checked* 2026-12-26, stored copy).
    **Saves about ฿400.** It needs about 6.2 V in at full load, so it stops a
    little before an NP-F pack is completely flat (the last few percent).
  - **Pololu D36V50F5**: US$44.95 (*checked* 2026-12-25). Works down to the
    pack's last drop. Both from pololu.com or DigiKey Marketplace Thailand
    (ships from the US); shipping wasn't checked.
  - Don't swap in a cheap XL4015 board: it needs 8 V in and the battery drops
    below that.
- [ ] **NP-F970 battery with a USB-C charging port, ×1**: ~฿900–1,400. The
  upstream build uses this kind (its pack charges from any USB-C charger), so
  **you don't need an NP-F charger**, and one pack is enough to start. Add a
  second pack later if you want to swap on the go. Check the listing says
  "USB-C input" and that it's a 2-cell 7.2 V pack.
- [ ] **Inline blade fuse holder + 7.5 A fuse**: ~฿40–80
- [ ] **18 AWG silicone wire**, red + black, 1 m each: ~฿60–100
- [ ] **Pogo pins ×2** (battery contacts): ~฿60–100
- [ ] **One 2B aviation connector pair** (battery module to the deck): part of
  the connector set in `SHOPPING.md`. You can buy only this pair now and the
  rest when you add modules.

### 3. Screen, keyboard, pointer

- [ ] **10.1" IPS touch screen, 1280 × 800, HDMI + USB touch**: ~฿2,200–2,500
  for the upstream author's panel (see "Ways it stays cheap" below).
  The frame's pocket is 237 × 146 mm, so the panel's outer size must be
  **235 × 143 mm** or smaller (the fit test in `docs/FIT-TEST.md`; a
  229 × 149 mm panel doesn't fit). Cybertice's ฿3,450 screen is 1024 × 600
  (*checked* 2026-12-24); buy it only if its outline drawing says
  235 × 143 mm or less.
- [ ] **Micro-HDMI 90° ribbon adapter + 50 cm HDMI ribbon**: ~฿150–250
- [ ] **60% keyboard inner part: circuit board + plate, standard 285 × 94.6 mm**
  (sold as a "GK61 / GH60 hot-swap kit" or a 60% PCB + plate): about
  ฿900–1,500 on Shopee or Lazada (*estimate*, not checked against one
  listing). No case is needed: it sits on the printed keyboard tray under the
  sliding screen (`docs/FIT-TEST.md`). Check three things on the listing:
  - the board is the standard **285 × 94.6 mm** ("GH60 compatible");
  - its **USB port is on the back edge within 40 mm of the left end** (the
    case has a pocket there for the plug);
  - keys: **MX-style switches with DSA keycaps** (flat, all one height).
    The keycaps most boards ship with (Cherry or OSA profile) are about
    2.5 mm too tall. The Keychron OSA sets that JIB and BNN sell are too
    tall too; DSA sets are on Shopee/Lazada. A **low-profile** 60% also fits,
    with more room.
- [ ] **Short USB-C 90° "down" angle adapter** (or a down-angle cable) for the
  keyboard, sticking out **8 mm or less** from the port, plus a 30 cm USB
  cable to the Pi: ~฿80–150
- [ ] **Thin double-sided tape** (not foam) for the keyboard tray: a few baht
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

The upstream build guide (its GitHub wiki) uses these, so get them with the
first order:

Counted from the 3D models (full list with a 3D model of each:
`docs/HARDWARE.md`):

- [ ] **M2.5 + M3 heat-set inserts** (assortment): ~฿150–250
- [ ] **M3 countersunk screws**: 20 × 16 mm, **4 × 14 mm** (the four rail
  screws under the keyboard, so their tips stay below it), 10 × 6 mm,
  4 × 35 mm (one per picatinny clamp), plus a few M3 nuts: ~฿100–180
- [ ] **M6 × 16 button-head screws ×6** for the side rails: ~฿40–80
- [ ] **M2.5 × 16 screws ×4 + M2.5 nuts ×4** for the Pi 5, through the
  **printed 8 mm Pi spacers** (`hardware-custom/Printed hardware/`). Brass
  M2.5 × 8 standoffs + 8 × M2.5 × 5 screws work too if you'd rather buy
  them. Not 5 mm: the board would sit on a screw tip: ~฿20–60
- [ ] **M2 × 6 button-head screws ×2**: a few baht
- [ ] **3 short USB-A cables** to wire the three rail plugs to the Pi, plus the
  cable that powers the screen: ~฿100–200 (or cut up old cables)
- [ ] **A 4 × 20 mm pin** for the screen release (cut from an M4 screw or
  rod), and
  **two springs from ballpoint pens** (screen release and antenna latch): free
- [ ] **8 mm steel rods ×2, 189 mm long + LM8UU bearings** (screen slide):
  ~฿250–450
- [ ] **PETG filament, 1.5 kg**: ~฿500–700

### Rough total

**About ฿13,000–16,500** for everything above, down from ฿14,000–19,000 on
the first version of this list. The savings come from buying one USB-C
battery instead of two plus a charger, the cheaper Pololu regulator if you
pick it, and the screen and keyboard ranges below. The two biggest swings are
still the Pi price and the regulator's shipping from the US.

### Ways it stays cheap without getting worse

- **Buy the screen the upstream author used** (link in
  `hardware/Hardware list.md`, about €59 on AliExpress). It's the exact panel
  the frame was drawn around, so there's no risk of buying one that doesn't fit.
- **One battery, no charger.** Covered above.
- **Used Marble, not new parts**, for the first pointer.
- **Keep the Pi 5 8GB.** RS listed the 4GB at ฿10,320 (stored copy, Oct 2026),
  more than the 8GB, so the smaller board saves nothing right now. A Pi 4B
  would save about ฿1,800 but runs FreeCAD noticeably slower, so it isn't on
  this list.
- **Check ArtronShop before RS** for the Pi: it was ฿208 cheaper on Dec 24.

## Can wait until the deck works

Panel buttons, LEDs and rotary encoder, the scroll module's Pico
(`os/upgrades/scroll-module/`), the full aviation connector set, the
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
