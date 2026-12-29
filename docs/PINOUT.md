# Cyberdeck pin map (40-pin header, BCM numbering)

One table for every wire that lands on the Pi's header, so no two parts fight
over the same pin. Checked against `os/image/config-additions.txt`,
`os/upgrades/config-upgrades.txt`, `deck-lora`, `deck-rfid`, `deck-biometric`
and `deck-gpio` on 2026-12-24.

> **Easiest path for NFC + LoRa:** build the **comms module**
> (`os/upgrades/comms-module/`). A Pi Pico inside it talks to the PN532 and the
> LoRa radio and shows up on the deck as one USB device, so it uses **no Pi GPIO
> at all** and can be unplugged like any other rail module. The "direct" rows
> below are only for wiring those parts straight to the header.

## The map

| BCM | Header pin | Used by | Notes |
|---|---|---|---|
| GPIO2 | 3 | I2C SDA — PN532 (direct) + DS3231 RTC (Pi 4) | I2C is a shared bus: both parts can sit on it (different addresses: PN532 0x24, DS3231 0x68) |
| GPIO3 | 5 | I2C SCL — PN532 (direct) + DS3231 RTC (Pi 4) | **Not** the shutdown button any more (see below) |
| GPIO4 | 7 | Joy-IT PiEnergy Mini signal line (only if you fit that board) | Free if you use the 5 A buck from `docs/POWER.md` |
| GPIO5 | 29 | Screen button 3 (DECKBTN3, F3) | **Moved from GPIO25** |
| GPIO6 | 31 | WIFI kill switch | `deck-killswitch`, see `docs/KILL-SWITCHES.md` |
| GPIO7 | 26 | LoRa CS (SPI0 CE1) — direct | |
| GPIO8 | 24 | SPI0 CE0 — reserved by `dtparam=spi=on` | Leave unused |
| GPIO9 | 21 | LoRa MISO — direct | |
| GPIO10 | 19 | LoRa MOSI — direct | |
| GPIO11 | 23 | LoRa SCK — direct | |
| GPIO12 | 32 | BT kill switch | `deck-killswitch` |
| GPIO13 | 33 | USB-lock switch | `deck-killswitch` |
| GPIO14 | 8 | UART TX → fingerprint scanner RX | |
| GPIO15 | 10 | UART RX ← fingerprint scanner TX | |
| GPIO17 | 11 | Scroll encoder A | Only for an encoder on the central unit. The detachable scroll module uses its own Pico over USB: `os/upgrades/scroll-module/` |
| GPIO21 | 40 | Soft-shutdown button (Pi 4 only) | **Moved from GPIO3**. Pi 5 uses its J2 power-button pads instead |
| GPIO22 | 15 | Scroll encoder push (Enter) | |
| GPIO23 | 16 | Screen button 1 (F1) | |
| GPIO24 | 18 | Screen button 2 (F2) | |
| GPIO25 | 22 | LoRa RST — direct | Kept here so it matches Adafruit's RFM9x wiring and `deck-lora` |
| GPIO26 | 37 | Status LED (+330 Ω to GND) | |
| GPIO27 | 13 | Scroll encoder B | |
| — | 1, 17 | 3.3 V — PN532, LoRa, scanner, RTC | The radios are **3.3 V only**; never feed them 5 V |
| — | 2, 4 | 5 V in from the power stage | See `docs/POWER.md` |
| — | 6, 9, 14, 20, 25, 30, 34, 39 | GND | |

**Still free:** GPIO16, 18, 19, 20 (18–21 are the I2S audio pins if you ever add
a DAC; then move the Pi 4 shutdown button to GPIO16).

## What was wrong before (fixed 2026-12-24)

1. **GPIO25 had two jobs.** `config-additions.txt` put screen button 3 on it,
   and `deck-lora` uses it as the LoRa reset. Pressing the button while LoRa was
   running would have reset the radio. → Button 3 moved to **GPIO5**.
2. **GPIO3 had two jobs.** The `gpio-shutdown` overlay sat on GPIO3, which is
   also I2C SCL for the PN532 and the DS3231 clock. Every I2C read would have
   looked like a button press, so the deck could switch itself off the moment
   the RFID reader was used. → Pi 5 uses its **J2 power-button pads**; Pi 4 uses
   **GPIO21**.
3. **`deck-gpio`'s RFM9x example** used GPIO25 as chip select and GPIO17 as
   reset. GPIO17 is the scroll encoder. → Now CE1 + GPIO25, same as `deck-lora`.

## Why it matters (the short version)

A GPIO pin is one wire with one owner. Two drivers on one pin don't "share" —
whichever one changes the pin last wins, and the other part sees garbage. Buses
are different: **I2C** (2 wires) and **SPI** (3 wires + one chip-select per
part) are designed so many parts can share the same wires. That's why the PN532
and the RTC can both sit on GPIO2/3, but a button can't.

## Quick test after wiring

```bash
sudo i2cdetect -y 1        # expect 24 (PN532) and 68 (DS3231, Pi 4)
deck-rfid                  # tap a card -> UID
deck-lora recv 10          # radio answers = SPI + reset wiring is good
sudo evtest                # pick the gpio-keys device, press F1/F2/F3
deck-killswitch status     # flick WIFI / BT / USB, each line should change
```
