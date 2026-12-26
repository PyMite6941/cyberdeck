# Cyberdeck bill of materials — best picks & prices

Prices are June 2026 estimates in USD (note: Pi prices are inflated right now
by the DRAM shortage — see notes). Upstream links for every item are in
`hardware/Hardware list.md`; size constraints behind each pick are in `SIZING.md`.

## Core electronics

| Role | Best pick | Why | Est. price |
|---|---|---|---|
| Compute | **Raspberry Pi 5 8GB** | FreeCAD wants RAM + the Pi 5's faster single-core; deck chassis fits it natively | ~$120–168 (shortage pricing; MSRP was $80) |
| Compute (budget) | Raspberry Pi 4B 4GB | Same footprint/mounts; our OS layer fully supports it (zram makes FreeCAD viable); rear port cutouts differ slightly | ~$55–65 |
| Power (Pi 5) | **5 A step-down regulator, ≥5.5 V input** (e.g. Pololu D36V50F5) | The upstream Joy-IT PiEnergy Mini is **3 A max** (Joy-IT spec) — not enough for Pi 5 + screen + keyboard under load. Full budget in `docs/POWER.md` | ~$45 |
| Power (Pi 4B) | **Joy-IT PiEnergy Mini** (upstream part, RB-PE01) | 6–36 V in, 5.1 V / 3 A out, on/off button, uses GPIO4 — enough for a Pi 4B deck | ~$30–40 |
| Cooling | **Joy-IT aluminium armor case / official active cooler** | The chassis is vented for it; Pi 5 throttles at 85 °C without it under FreeCAD load | ~$15–25 |
| Storage | SanDisk Extreme 64 GB microSD (A2) | A2 random-IO rating matters for desktop use; 64 GB leaves room for CAD files | ~$12 |

## Other Pi-sized boards (checked 2026-12-24)

The Pi bay takes an 85 × 56 mm board on the Pi's 58 × 49 mm hole pattern.

| Board | Size | vs Pi 5 | Verdict |
|---|---|---|---|
| **Raspberry Pi 5 8GB** | 85 × 56 | — | **Pick.** Cheapest Thai price found ฿4,601 (ArtronShop); everything in `os/` targets it |
| Raspberry Pi 4B 4GB | 85 × 56 | ~2–3× slower CPU | Budget pick (RS Thailand ฿2,952, recheck); runs on the 3 A PiEnergy Mini |
| Radxa ROCK 5C (RK3588S2, up to 32 GB) | 86 × 56 | Faster CPU + GPU, 6 TOPS NPU | Fits physically, but runs Radxa Debian/Armbian, not Raspberry Pi OS: the `config.txt` overlays, `rpi-eeprom` settings and parts of `os/` stop working. No Thai stock found. Not worth it for this deck |
| Orange Pi 5 / 5 Plus | 100 × 62 / 100 × 75 | Faster | Doesn't fit the Pi bay without redesigning the mount |

## Interface hardware

| Role | Best pick | Why | Est. price |
|---|---|---|---|
| Screen | **10.1″ IPS touch LCD, 1280×800, HDMI + USB touch** (AliExpress, per BOM) | The 335 mm screen bay is built around exactly this panel size; USB-HID touch needs no driver | ~$60–75 |
| Keyboard | **NOS C-450 Mini Pro RGB** (or any 60–65% mech ≤ 310 mm wide) | Keyboard bay maxes out at ~315 mm — a TKL won't fit despite the upstream BOM naming one | ~$45–60 |
| Trackball | **Used Logitech Trackman Marble** (donor for PCB + 40 mm ball) | Trackball module is dimensioned for this exact PCB; author plans custom electronics later. **Discontinued by Logitech** — buy used | ~$20–35 used |
| Scroll handle | **EC11 rotary encoder with push-click** | Standard part, fits the encoder mount; wired to GPIO (see `os/image/config-additions.txt`) | ~$2–3 |
| Battery | **Neewer/Powerextra NP-F970 10050 mAh** (USB-C versions exist) | Battery module is moulded for NP-F; brand-name Jupio Ultra C is ~$155 — the ~$40 clones are the value pick; get 2 for hot-swap | ~$40–60 (×2 ≈ $90) |
| Microphone | **USB mini/lavalier mic, class-compliant** | `apps/deck-whisper` records via PyAudio — needs a USB audio-input device, the deck has no built-in mic | ~$10–15 |

## Comms & radio (optional — see `os/upgrades/`)

| Role | Best pick | Why | Est. price |
|---|---|---|---|
| SDR | **RTL-SDR Blog V4** + dipole antenna kit | AM/FM/general SDR reception for `deck-net`/radio apps | ~$40 |
| NFC/RFID | **PN532 module (I2C)** | `deck-rfid` / comms module | ~$5 |
| LoRa | **RFM95W-class SX1276, AS923/920–925 MHz** | `deck-lora` / comms module — AS923 is the Thailand-legal band, not US 915 / EU 868 | ~$12 |
| USB bridge | **Raspberry Pi Pico (RP2040)** | comms-module USB bridge | ~$4 |
| Antenna | **SMA pigtail + 915/923 MHz whip** | comms-module LoRa | ~$3 |

## Privacy switches (optional — see `docs/KILL-SWITCHES.md`)

| Role | Best pick | Why | Est. price |
|---|---|---|---|
| Wi-Fi / BT / USB switches | **3 × MTS-102 mini toggles** (6 mm, SPDT ON-ON) in the printed switch module | Lever position you can see and feel; `deck-killswitch` makes the switch win over software | ~$3 |
| Link to the Pi | One **4-pin 0B** pair (from the connector set below) | Same self-locking plug as the other rail modules | — |
| True power cut (Level 2) | USB Wi-Fi dongle (MT7601U/MT7612U) + USB BT dongle (RTL8761B) | Onboard Pi radio can't be power-cut; dongles can, through the switch | ~$8–15 |

## Connectors & small parts (mostly AliExpress)

| Item | Qty | Est. price |
|---|---|---|
| 0B-style self-locking connectors (module power/signal) | 6 pairs | ~$25 |
| 2B self-locking connector (battery) | 1 | ~$10 |
| Y2M 8-pin aviation connectors | 2 | ~$6 |
| Pogo pins GF50 (battery contacts) | 2 | ~$3 |
| 16 mm momentary switches ×3, 12 mm ×1, toggles ×2, slide ×1 | — | ~$12 |
| 12×12 tactile buttons ×10, 3 mm LEDs ×4 | — | ~$5 |
| Micro-HDMI 90° ribbon + 50 cm HDMI ribbon kit | 1 | ~$8 |
| 8 mm steel rods + bearings (screen slide), M3 hardware, springs, wire | — | ~$25 |

## Add-on modules (optional — see `docs/ADD-ONS.md`)

| Role | Best pick | Why | Est. price |
|---|---|---|---|
| Trackball electronics | **Raspberry Pi Pico + PMW3360 breakout (with lens)** + 4 buttons + 3 × 3 mm steel balls | Replaces the discontinued Marble PCB; firmware and printed sensor cradle in `os/upgrades/trackball-module/` | ~$15–35 |
| Wired network | **USB 3.0 gigabit adapter, Realtek RTL8153** | Second RJ45; in-kernel `r8152` driver | ~$8–12 |
| Camera | **USB (UVC) camera board, 32 × 32 mm, M12 lens** — or Pi Camera Module 3 on the CSI port | Rail pod with privacy shutter; no driver; blocked by the USB kill switch. See `os/upgrades/camera-module/` | ~$10–25 (CM3 from $25 + Pi 5 cable ~$3) |
| Monitor-mode Wi-Fi | **MediaTek MT7612U adapter** (ALFA AWUS036ACM / Panda PAU0D) | In-kernel `mt76`; monitor mode + injection; avoid MT7921AU / RTL8812AU on Pi OS | ~$35–50 |

## AI add-on (optional — for Claude Code + local LLMs, see `os/ai/`)

| Role | Best pick | Why | Est. price |
|---|---|---|---|
| Compute | **Pi 5 16GB** (instead of 8GB) | LLM speed on a Pi is bound by memory bandwidth + RAM size; 16GB runs 7–8B Q4 models with the desktop still up | ~$205 (shortage pricing) |
| Storage | **Official M.2 HAT+ plus 256GB NVMe SSD** (Pi 5 only) | ~800 MB/s vs ~90 MB/s SD: model load drops from minutes to seconds, and swap-on-NVMe actually works; boot from it entirely | ~$15 + $30–40 |
| Cooling | **Official Active Cooler** (mandatory for sustained inference) | LLM generation pins all 4 cores for minutes; without it the Pi throttles at 85 °C and tok/s halves | ~$6–10 |
| Power | Second NP-F970 battery | Sustained inference pulls ~10–12 W — roughly halves battery runtime | ~$40 |

**What NOT to buy:** the Raspberry Pi AI Kit / AI HAT+ (Hailo-8L, 13–26 TOPS)
and Coral TPUs only accelerate **vision** models (object detection etc.) —
they do **not** speed up LLMs at all. There is currently no practical LLM
accelerator for the Pi; the CPU does the work.

**Honest expectations (CPU inference, Q4 models):** Pi 5 ≈ 8–12 tok/s on 3B,
2–4 tok/s on 7–8B; Pi 4 ≈ half that — fine for short answers, not for long
sessions. Claude Code itself is cloud-hosted and runs perfectly on either Pi;
local models are the offline fallback.

## Biometrics add-on (optional — for fingerprint auth, see `os/upgrades/biometrics/`)

| Role | Best pick | Why | Est. price |
|---|---|---|---|
| Fingerprint scanner | **GT-521F32** | 192×192 dpi, UART, 200+ template capacity, 57600 baud; well-supported protocol | ~$20–30 |
| Budget alternative | **R307 / R503** | Same protocol, often 9600 baud; R503 has a blue-ring indicator LED | ~$12–18 |
| Scanner mounting | 3D-printed bracket (BTF-format sensor well) | Keeps sensor flush with the deck body; M2 screw holes for the scanner PCB | ~$0.50 filament |

**Note:** optical fingerprint scanners can be fooled by a well-made silicone
cast — they are a convenience unlock, not a high-security authenticator. For
the deck's threat model (physical theft of the device), the fingerprint gate
on `deck-vault` adds meaningful friction without slowing daily use.

## Consumables

| Item | Est. price |
|---|---|
| ~1.5 kg PETG filament (PLA works; PETG handles workshop heat better) | ~$25–35 |

## Totals

- **Recommended build (Pi 5 8GB)**: ≈ **$430–530** at today's shortage prices
- **Budget build (Pi 4B 4GB + single clone battery)**: ≈ **$330–380**
- The single biggest lever is the Pi itself — if the DRAM-shortage pricing
  (8GB at ~$168 vs $80 MSRP) annoys you, the Pi 4B route loses surprisingly
  little: the OS layer's zram config was tuned for exactly that case.

Sources: [raspberrypi.com price update](https://www.raspberrypi.com/news/more-memory-driven-price-rises/),
[Tom's Hardware on Pi 5 shortage pricing](https://www.tomshardware.com/raspberry-pi/raspberry-pi-5-price-increases-drastically-as-ai-shortage-bites-16gb-version-now-usd205-second-price-increase-in-three-months-over-70-percent-more-expensive-than-original-msrp),
[Jupio NP-F970 Ultra C](https://jupious.com/jupio-np-f970-ultra-c-usb-c-20w-pd-input-output-10050mah/),
[Neewer NP-F970 2-pack](https://neewer.com/products/neewer-2-pack-10050mah-np-f970-replacement-battery-charger-set-66601966).
