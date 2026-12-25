# Privacy kill switches: Wi-Fi, Bluetooth, USB

Three flick-switches on a clamp-on pod, so you can see and feel whether the
deck's radios and USB ports are live. Added 2026-12-24.

## Where the idea comes from

| Device | What its switch does | Real power cut? |
|---|---|---|
| **Purism Librem 5** | Three switches (modem, Wi-Fi/BT, camera/mic) cut **power** to each part. All three down also kills GPS and sensors ("lockdown") | Yes |
| **PINE64 PinePhone** | Six DIP switches inside the back cover: modem power FET, Wi-Fi/BT **CHIP_EN** pin, mic bias, camera power-down pins | Mostly yes |
| **Old ThinkPads** | A slide switch that tells the OS to block the radios (Linux `rfkill`) | No — the OS obeys it |

Sources: [Purism kill-switch docs](https://docs.puri.sm/Hardware/Librem_5/Overview/Kill_Switches.html),
[PINE64 privacy switches](https://pine64.org/documentation/PinePhone/Privacy_switches/),
[Linux USB authorisation](https://kernel.org/doc/html/latest/usb/authorization.html).

## What the deck can and can't do (honest version)

The Pi's Wi-Fi and Bluetooth live in **one chip soldered under a metal shield**,
and the Pi gives us no wire to cut its power. So there are two levels:

**Level 1 — switch-controlled block (what's built here).** Like the ThinkPad
switch, but stricter: `deck-killswitch` reads the switch every time it moves
*and* every 5 seconds, so the switch always wins — turning Wi-Fi back on from the
desktop gets undone within seconds. It starts before networking at boot, so an
OFF radio never comes up. A cut or unplugged wire counts as OFF.

**Level 2 — true power cut, Librem-style (optional).** Turn the onboard radios
off for good and use small USB Wi-Fi and Bluetooth dongles whose **5 V runs
through the switches**. Lever OFF = no power = radio physically dead. See
"Level 2" at the bottom.

**USB switch.** OFF means the kernel refuses any USB device plugged in from then
on (`authorized_default=0`): stops "BadUSB" sticks and data-stealing charging
cables. Things already plugged in (keyboard, trackball, screen touch) keep
working. Flip it ON before hot-swapping a rail module, or the new module won't
be accepted.

**LoRa and NFC** already have the best kill switch: the comms module is a rail
module, so unplugging it removes their power completely.

## Parts

| Part | Qty | Notes |
|---|---|---|
| Mini toggle switch, 6 mm bushing, **SPDT ON-ON** (MTS-102 type) | 3 | ~฿15–30 each on Shopee/Lazada (not checked; ArtronShop and Cybertice had none on 2026-12-24). MTS-101 (SPST) also works |
| 0B self-locking connector, **4-pin**, panel socket + cable plug | 1 pair | One of the 6 pairs already in `SHOPPING.md` |
| Thin hook-up wire (26–28 AWG), 4 colours | ~1 m | Pod → header |
| M3 × 8 mm screws | 6 | 4 lid + 2 rail clamp |
| Printed body + lid | 1 each | `hardware-custom/Switch module/` — PETG or PLA, 3 walls, 20% |

## The printed module

`os/image/make_switch_module.py` (build123d — `pip install build123d`, then run it)
writes `Switch module body` and `Switch module lid` as STEP, STL and 3MF.

- **Body** 74 × 44 × 30 mm: 4 corner screw bosses, a 9.2 mm hole for the 0B
  socket on one end, and 2 × M3 holes 30 mm apart to bolt onto the same
  picatinny rail clamp as the comms module (measure your clamp first — same
  check as the comms module).
- **Lid** 74 × 44 × 3 mm with three 6.4 mm toggle holes, 20 mm apart, and four
  9 mm **guard ribs** between the levers so a strap or bag can't flip them.
  Labels **WIFI / BT / USB** and **ON** are engraved 0.6 mm deep (fill them with
  paint or a white crayon if you want them to pop).

Both parts fit the A1 easily; print them flat, lid labels facing up.

## Wiring

```
 0B pin   wire     Pi header pin   BCM
   1      black    30 (GND)        GND
   2      green    31              GPIO6   <- WIFI switch
   3      blue     32              GPIO12  <- BT switch
   4      white    33              GPIO13  <- USB switch
```

Each toggle has three lugs. Solder its **middle lug** to its GPIO wire, and
solder **GND to the outer lug on the side away from the "ON" label** (a toggle
lever connects the middle lug to the lug on the *opposite* side). Chain the GND
between the three switches. No resistors needed: the software turns on the Pi's
internal pull-ups, so an open switch reads OFF.

## Software

Installed by `os/upgrades/setup-upgrades.sh` (step 8), but **not switched on**,
because with nothing wired every switch reads OFF and Wi-Fi would go dark.

```bash
deck-killswitch status            # flick each switch, watch the line change
sudo deck-killswitch enable       # start at every boot
sudo deck-killswitch disable      # back to normal software control
journalctl -u deck-killswitch     # history of switch changes
```

To try it without the module: `DECK_KS_FAKE="wifi=1,bt=0,usb=1" DECK_KS_DRYRUN=1 deck-killswitch apply`
prints what it would do.

**Fingerprint scanner users:** `dtoverlay=disable-bt` (in the biometrics block
of `config.txt`) removes Bluetooth completely; the BT switch then has nothing to
control. That's fine — just know it.

## Level 2: true power cut (optional)

1. Add to `/boot/firmware/config.txt`: `dtoverlay=disable-wifi` and
   `dtoverlay=disable-bt`, then reboot. The onboard chip is now unused.
2. Fit a small USB Wi-Fi dongle and a USB Bluetooth dongle inside the chassis,
   each on a short USB extension.
3. Cut the **red (5 V) wire** of each extension and run it through the WIFI or BT
   toggle instead of to GPIO (use DPDT toggles if you want both: one pole cuts
   5 V, the other still tells `deck-killswitch` the position).
4. Lever OFF → the dongle has no power at all.

Pick dongles with drivers built into Raspberry Pi OS (for example MediaTek
MT7601U or MT7612U Wi-Fi, and a Realtek RTL8761B Bluetooth stick) so they work
without installing anything.

## Test checklist

| Flip | Expect |
|---|---|
| WIFI → OFF | `rfkill list wlan` shows *Soft blocked: yes*; Wi-Fi icon drops within 5 s |
| WIFI → OFF, then try to turn Wi-Fi on in the desktop | It turns itself back off within 5 s |
| BT → OFF | `bluetoothctl show` reports *Powered: no* |
| USB → OFF, plug in a USB stick | Stick doesn't mount; `dmesg` says *Device is not authorized* |
| USB → ON | The stick mounts without re-plugging |
| Unplug the 0B connector | All three read OFF; Wi-Fi and BT block |
