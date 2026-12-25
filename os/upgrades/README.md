# Committed Upgrades layer (`os/upgrades/`)

Seven opt-in upgrades, installed by one script after the base `setup.sh`:

```bash
sudo ./setup-upgrades.sh
```

Most are pure software (work the moment the script finishes); hardware ones
need a cheap part wired and a bus uncommented in `config.txt`. All idempotent,
Pi 4B+ compatible, LF endings.

| # | Upgrade | Command | Needs |
|---|---|---|---|
| 1 | Offline AI assistant "DECK" | `deck-assistant` | software only |
| 2 | USB HID keyboard mode | `deck-hid` | software (+USB-C cable) |
| 3 | NAS file sharing over WiFi | `deck-nas` | software only |
| 4 | NFC/RFID reader (direct-wire) | `deck-rfid` | PN532 (~$5) |
| 5 | LoRa radio (direct-wire) | `deck-lora` | SX127x AS923 (~$12) |
| 6 | **Comms module** (NFC + LoRa, hot-swap) | `deck-comms` | PN532 + LoRa + Pico (~$21) |
| 7 | **Biometric fingerprint scanner** | `deck-biometric` | GT-521F32 / R307 (~$15–30) |

**Two ways to add NFC/LoRa:** wire the parts straight to the Pi's GPIO header
(`deck-rfid` / `deck-lora`, simplest), **or** build the removable
**`comms-module/`** — a Pico-bridged clamp-on pod that hot-swaps on the rail
USB bus (`deck-comms`). The module is the recommended path; see
`comms-module/README.md`.

## 1. Offline assistant — `deck-assistant`

Pulls a pretrained model (`qwen2.5:3b` on 8GB+ Pi, `qwen2.5:1.5b` on 4GB) and
customises it with a **Modelfile persona** ("DECK", an offline deck assistant) —
this is *customisation, not training*. Real fine-tuning would happen on a bigger
machine; the result could then be copied over and `ollama create`d the same way.

```bash
deck-assistant "how do I open the encrypted vault?"   # one-shot
deck-assistant                                          # interactive chat
```

Edit the persona in `assistant/Modelfile`, then re-run the setup (or
`ollama create deck -f /opt/cyberdeck/Modelfile.deck`). Builds on the Ollama
install from `../ai/setup-ai.sh`; if Ollama isn't present, this script installs it.

## 2. USB HID keyboard mode — `deck-hid`

Makes the deck enumerate as a USB keyboard so it can type into another machine
over the USB-C cable — for automating your own boxes, provisioning a headless
machine, or accessibility. Standard `libcomposite` gadget; the kernel does the work.

```bash
sudo deck-hid on                 # creates /dev/hidg0, host sees a keyboard
deck-hid type "sudo reboot"      # types the string (US layout) — no sudo needed
deck-hid key 0x28                # send Enter (raw HID usage code)
sudo deck-hid off
```

A udev rule (installed by setup) lets `type`/`key` run without sudo once the
gadget is on. **Pi caveat:** device mode works on Pi 4 / Zero via dwc2 on the
USB-C power port; on **Pi 5 USB-C peripheral mode is limited — test before
relying on it.** Enable with `dtoverlay=dwc2,dr_mode=peripheral` (shipped
commented in `config-upgrades.txt`).

## 3. NAS mode — `deck-nas`

Shares `~/Share` over the network via Samba.

```bash
deck-nas user      # set your Samba password (once)
deck-nas on        # prints \\<deck-ip>\deck — open it from any PC/phone
deck-nas off
```

## 4. NFC/RFID — `deck-rfid` (needs a PN532)

Full pin map, with what changed on 2026-12-24 (button 3 → GPIO5, shutdown off GPIO3): `../../docs/PINOUT.md`.

PN532 in **I2C** mode: SDA=GPIO2 (pin 3), SCL=GPIO3 (pin 5), 3V3, GND. Uncomment
`dtparam=i2c_arm=on`, reboot, then:

```bash
deck-rfid read     # wait for one tag, print its UID
deck-rfid poll     # stream UIDs as tags appear
```

## 5. LoRa — `deck-lora` (needs an SX127x/RFM9x, AS923)

**Transmit only in 920–925 MHz (AS923)** — that's the band legal in Thailand. Buy a
module sold as AS923, or an RFM95W/SX1276 "868/915 MHz" module (it tunes to 923 MHz
in software); don't buy 433 MHz SX1278 boards for this. Power defaults to **14 dBm**
so the radiated power stays under the 50 mW EIRP light-approval limit (NBTC
TS 1033-2560) with a ~2 dBi whip; `DECK_LORA_POWER` overrides it. Wiring (SPI0):
SCK=11, MOSI=10, MISO=9, CS=CE1/GPIO7, RST=GPIO25, 3V3, GND. Uncomment
`dtparam=spi=on`, reboot, then:

```bash
deck-lora send "hello from the deck"   # default 923.0 MHz (AS923)
deck-lora recv 60                       # listen 60s
DECK_LORA_FREQ=868.0 deck-lora recv     # override band if you must (abroad)
```

## Files

| File | Role |
|---|---|
| `setup-upgrades.sh` | orchestrator (installs all five) |
| `assistant/Modelfile` | DECK persona; `FROM` line is rewritten to the pulled model |
| `bin/deck-assistant` | Ollama persona wrapper |
| `bin/deck-hid` | USB HID keyboard gadget + `type`/`key` (embedded keymap) |
| `bin/deck-nas` | Samba share control |
| `bin/deck-rfid` | PN532 NFC reader (venv Python over I2C) |
| `bin/deck-lora` | SX127x LoRa send/recv (venv Python over SPI, AS923) |
| `config-upgrades.txt` | commented `dwc2`/`i2c`/`spi`/`uart` enables appended to config.txt |
| `biometrics/bin/deck-biometric` | GT-521F32/R307 fingerprint scanner driver |
| `biometrics/setup-biometrics.sh` | Installs fingerprint scanner support |
| `biometrics/biometric.service` | systemd unit (optional) |
| `biometrics/README.md` | Biometrics hardware wiring + usage docs |

## 6. Biometric fingerprint scanner — `deck-biometric`

GT-521F32 / R307 / R503 optical fingerprint scanner over **UART**. The scanner
stores templates on-device (they never leave the module); the deck keeps a
local name→ID mapping in `~/.deck-biometric/enrollments.json`.

| Wiring | Pi GPIO |
|---|---|
| VCC | 3.3V (pin 1) |
| GND | GND (pin 6) |
| TX | RX/GPIO15 (pin 10) |
| RX | TX/GPIO14 (pin 8) |

```bash
deck-biometric status                  # sensor info
deck-biometric enroll my-finger        # register a finger
deck-biometric verify                  # scan and check
deck-biometric vault-open              # scan → unlock deck-vault
```

Uncomment `enable_uart=1` in config.txt and reboot. Full docs in
`biometrics/README.md`.


Python for the hardware helpers lives in a venv at `/opt/cyberdeck/venv`
(Bookworm is externally-managed, so a venv is required — not system pip).

## Privacy kill switches — `deck-killswitch`

Three toggles (WIFI / BT / USB) on the printed switch module, read on GPIO6 /
GPIO12 / GPIO13. The switch always wins: OFF blocks Wi-Fi or Bluetooth with
`rfkill`, or refuses new USB devices, and is re-applied every 5 s and at boot
before networking starts. A broken wire reads as OFF. Installed by
`setup-upgrades.sh` but **not enabled** until you've wired it:

```bash
deck-killswitch status
sudo deck-killswitch enable
```

Full build, wiring and the optional true-power-cut setup: `../../docs/KILL-SWITCHES.md`.
