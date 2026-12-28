# From parts to a working deck — the order to do things

This is the path through the repo, start to finish. Each step links to the doc
with the details. Written 2026-12-24 for a Bangkok build on a Bambu Lab A1.

## 0. Pick the board (one decision changes the power parts)

| You pick | Power stage | Why |
|---|---|---|
| **Raspberry Pi 5 8GB** (recommended) | 5 A buck, Pololu D36V50F5 class | Fast enough for FreeCAD and small local LLMs; needs 5 A |
| Raspberry Pi 4B 4GB | Joy-IT PiEnergy Mini (3 A) | Cheaper; 3 A is enough for a Pi 4 deck |

Background: `docs/POWER.md`. Other boards compared: `BOM.md` → "Other Pi-sized boards".

## 1. Order the parts

Start with `docs/FIRST-ORDER.md`: the short list that makes a working deck,
what to order first and what to print while it ships. `docs/FIT-TEST.md`
shows which part sizes fit the case (check the keyboard and screen there
before buying), and `docs/HARDWARE.md` counts every screw. The full list is
`SHOPPING.md`. The table at the top of Checklist B has the prices actually
read from Thai shops on 2026-12-24; everything else is still an estimate, so
tick each line and write the real price as you buy. Order the slow things first:
the screen and connectors (AliExpress, 2–4 weeks) and a used Logitech Trackman
Marble.

## 2. Print while you wait

`docs/PRINTING-A1.md`: every part fits the A1, ~0.9 kg of filament, PETG for
anything that carries weight. Start with one picatinny clamp to check your
tolerances.

## 3. Bench test before anything goes in the case

On the desk, with loose wires:

1. Flash **Raspberry Pi OS (64-bit, with desktop)** with Raspberry Pi Imager.
   In Imager's settings, set the hostname, your user, Wi-Fi and **enable SSH
   with your public key** (the OS layer turns password SSH off).
2. Boot on a normal USB-C charger. Plug in the screen (HDMI + USB) and keyboard.
   Touch and keys should just work — the panel is a USB touch device, no driver.
3. Set the buck output with a meter (5.0–5.2 V) **before** you connect it to
   the Pi. Then run the Pi from battery → fuse → buck. `vcgencmd get_throttled`
   should read `0x0` after some use.

## 4. Install the OS layer

```bash
# from your Mac/PC
scp -r os/ <user>@<deck-ip>:~/cyberdeck-os
# on the Pi
cd ~/cyberdeck-os && sudo ./install.sh     # menu-driven; or sudo ./setup.sh
sudo reboot
deck-check     # (extras layer) checks GPU, zram, thermals, encoder, RTC
```

`install.sh` lets you tick the layers: **base** (always), **extras**
(`deck-mode`, `deck-vault`, `deck-settings` TUI…), **upgrades** (RFID, LoRa,
scroll handle, comms module) and **AI** (Ollama). Details: `os/README.md`.

## 5. Wire the panel controls

Follow `docs/PINOUT.md`. Then open `/boot/firmware/config.txt`, find the
`CYBERDECK-CONFIG` block and **remove the `#`** in front of only the lines for
parts you've wired (encoder, buttons, LED, RTC, `usb_max_current_enable=1` for a
Pi 5). Reboot and test with `sudo evtest`.

## 6. Radios: comms module (recommended) or direct

- **Comms module:** flash the Pico (`os/upgrades/comms-module/firmware/README.md`),
  wire PN532 + LoRa to the Pico, print the module, plug it into a rail USB port,
  then `deck-comms status`.
- **Direct to the header:** uncomment `dtparam=i2c_arm=on` and `dtparam=spi=on`
  in the `CYBERDECK-UPGRADES` block, then `deck-rfid` and `deck-lora recv 10`.

LoRa defaults to **923 MHz at 14 dBm** so it stays inside Thailand's 920–925 MHz
light-approval limit (50 mW EIRP) with a small whip antenna.

## 6b. Privacy switches (optional)

Print the switch module, wire the three toggles to GPIO6/12/13
(`docs/KILL-SWITCHES.md`), check `deck-killswitch status` shows each flick, then
`sudo deck-killswitch enable`. From then on the levers decide whether Wi-Fi,
Bluetooth and new USB devices are allowed.

## 7. Assemble

`docs/BUILD-GUIDE.pdf`, steps 1–11, with a check at the end of each step.

## 8. Your own software

`apps/` is where your programs live; `apps/README.md` explains the layout and
`deck-app create <name>` makes a new app folder. Your Security-Suite plugs in
through `apps/security-suite/run.sh`, which pulls your repo on first run.
