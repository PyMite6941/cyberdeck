# Add-on modules

The DFCD deck is built for clamp-on modules: anything that talks USB can ride
on the rails and plug into a rail USB port. This is the list of add-ons worth
building, what each is for, and where it stands. Started 2026-12-25.

| Add-on | What it gives you | Status | Files |
|---|---|---|---|
| **DIY trackball electronics** | Replaces the discontinued Logitech Trackman Marble: Pi Pico + PMW3360 sensor, shows up as a normal USB mouse | **Designed** — firmware tested with fake hardware; printed sensor cradle drops in where the Marble cup sat (zero overlap checked); not yet built on real parts | `os/upgrades/trackball-module/`, `hardware-custom/Trackball module/` |
| **Net module** | Second wired Ethernet port (RJ45) + a monitor-mode Wi-Fi adapter with an external antenna | **Started** — v0 printable pod + setup guide; measure your adapters before printing | `os/upgrades/net-module/`, `hardware-custom/Net module/` |
| **Camera module** | USB camera in a rail pod with a sliding privacy shutter; port plan so every module still plugs in. CSI Pi camera option documented | **Started** — printable pod + guide (2026-12-26); camera board not yet chosen | `os/upgrades/camera-module/`, `hardware-custom/Camera module/` |
| **Scroll module electronics** | Pi Pico in the left-side scroll handle: zoom, scroll, pan, middle and right click over USB (upstream `scroll.py`) | **Documented** (2026-12-27) from upstream; not built yet | `os/upgrades/scroll-module/`, `hardware/scroll.py` |
| Comms module | NFC/RFID + LoRa (AS923) through a Pi Pico | Built (design + firmware) | `os/upgrades/comms-module/` |
| Switch module | Wi-Fi / Bluetooth / USB kill switches | Built (design + software) | `docs/KILL-SWITCHES.md` |
| Serial console module | USB-to-serial at 3.3 V (routers, dev boards) and RS-232 (switches, old gear) behind panel jacks | Idea — CP2102 or FT232 board + MAX3232 level shifter; upstream suggests a 9-pin RS-232 module | — |
| SDR | Radio reception (FM, aircraft, weather satellites) | Parts already in `BOM.md` (RTL-SDR Blog V4) | — |
| GPS / time module | Location and accurate time with no network (u-blox USB receiver) | Idea | — |
| USB hub | More rail ports | Fits inside the net module pod (optional hub board) | — |

## Which to build first

1. **Trackball** — the deck needs a pointing device, and the Marble it was
   designed around is only available used now. This removes that dependency.
2. **Net module** — makes the deck a real network tool: a second wired port for
   testing, and a Wi-Fi adapter that can do what the Pi's built-in one can't.
3. **Serial console** — the classic hardware-hacking tool for talking to
   routers and boards over their debug pins; cheap and small.

## Rules every module follows

- **USB only** on the rail. If a part speaks I2C/SPI/UART, put a Pi Pico (or a
  USB-serial chip) inside the module, like the comms module does.
- **Bolt pattern:** 2 × M3, 30 mm apart, to the printed picatinny rail clamp
  (check it against your clamp once — see the comms module notes).
- **Printable on the A1**, labels engraved, PETG for anything that carries load.
- **Drivers already in Raspberry Pi OS** wherever possible, so a module works
  when plugged in and no install step can break.
- Modules generated with build123d (`pip install build123d`) write STEP files
  that open in FreeCAD for further edits.
