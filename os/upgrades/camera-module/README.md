# Camera module: a USB camera pod with a privacy shutter

Yes, the deck can take a camera. There are two ways, and this module uses the
first because it follows the deck's rules (USB only on the rails, no driver):

| | **USB camera pod (this module)** | Pi camera on the CSI port (alternative) |
|---|---|---|
| Plugs into | One rail USB port | The Pi's own camera connector (no USB port used) |
| Driver | None: UVC is built into Linux | Built into Raspberry Pi OS (`rpicam-*`, libcamera) |
| Hot-swap | Yes, like every other module | No: power off to plug the ribbon in |
| Where it sits | Anywhere on a rail, can face forward or back | Near the Pi (ribbon length), e.g. the screen bezel |
| Privacy | Sliding shutter + the **USB kill switch** blocks it | Shutter only (see "CSI option" below) |
| Picture | 1080p MJPEG on most boards | 12 MP, autofocus (Camera Module 3) |

Added 2026-12-26.

## Parts

| Part | Qty | Notes |
|---|---|---|
| USB (UVC) camera board, **32 × 32 mm**, M12 lens | 1 | Search "USB camera module 32x32 1080p UVC". Holes on a 28 mm square. ~US$10–25 (unchecked). For a 38 × 38 mm board set `BOARD = 38`, `HOLE_PITCH = 34` in the generator |
| M2 × 5 screws | 4 | Board to the lid posts (self-tapping into the printed posts) |
| M3 × 8 screws | 4 | Lid to the body corners |
| M3 × 8 screws | 2 | Body to the rail clamp (30 mm apart, same as the other pods) |
| Short USB cable | 1 | From the board's connector out through the side slot to a rail USB port |

## Print it

`os/image/make_camera_module.py` (build123d) → `hardware-custom/Camera module/`:

- **Body** 48 × 48 × 26 mm: open-top box, floor bolts to the rail clamp,
  USB cable slot in one side.
- **Lid**: print it **upside down** (posts pointing up). The camera board
  screws to the four posts under it and its lens looks out through the 16 mm
  hole. The posts are long enough that a typical lens tip sits just under the
  top of the lid; if yours sticks up, turn the lens (that's also how you focus
  it) or shorten `LENS_H`.
- **Shutter**: a plate that slides in the groove on top of the lid. **Pushed in
  = closed** (solid plate over the lens). **Pulled out about 16 mm = open**
  (its window lines up with the lens). The finger ridge is on the end you pull.

PETG or PLA, 0.2 mm layers, no supports. The generator checks the shutter
won't jam and that "closed" really covers the lens.

## Ports: making sure everything still plugs in

The Pi 5 has four USB-A ports: two blue (USB 3) and two black (USB 2). With
every module fitted you'd want more than four, so plan it like this:

| Port | Use | Why |
|---|---|---|
| Blue (USB 3) | Net module (RTL8153 Ethernet) | Gigabit Ethernet needs USB 3 speed |
| Blue (USB 3) | Powered USB hub on the rail | Feeds the extra modules |
| Black (USB 2) | Screen touch | Low data |
| Black (USB 2) | Trackball | Low data |
| Hub | **Camera**, comms module, Wi-Fi adapter, keyboard | 1080p MJPEG fits easily in USB 2 |

- The camera draws about 150–250 mA, well under the 600 mA a Pi 5 port gives
  by default (see `docs/POWER.md`).
- The pod's cable leaves through the side slot, so it doesn't sit over any
  neighbouring port or rail slot. Mount it at the end of a rail, facing
  forward, so the cable runs back along the rail.
- The **USB kill switch** (GPIO13, `docs/KILL-SWITCHES.md`) blocks new USB
  devices. With it on, a camera plugged in afterwards stays switched off,
  which is a second layer of privacy on top of the shutter.

## Use it on the deck

Plug it in and check:

```
v4l2-ctl --list-devices           # shows the camera, e.g. /dev/video0
ffplay -f v4l2 /dev/video0        # live view
ffmpeg -f v4l2 -input_format mjpeg -video_size 1920x1080 -i /dev/video0 -frames:v 1 snap.jpg
```

If `ffplay` is slow at 1080p, ask for `-input_format mjpeg`; the board then
sends compressed frames instead of raw ones.

## CSI option (Pi camera, keeps every USB port free)

If you'd rather not use a USB port at all:

- **Raspberry Pi Camera Module 3** (25 × 24 × 11.5 mm, from US$25 on the
  Raspberry Pi site, 2026-12-26). It comes with a 200 mm ribbon for older Pis.
- The **Pi 5** has a smaller 22-pin camera connector, so you need a
  **"Pi 5 camera cable, 22-pin to 15-pin"**: 200, 300 or 500 mm (Adafruit lists
  them at about US$2.50–3.20, 2026-12-26). A Pi 4 uses the cable in the box.
  Plug it into either of the Pi 5's CAM/DISP connectors, with the power off.
- Test with `rpicam-hello` (preview) and `rpicam-still -o test.jpg`.
- Mount it in the screen bezel facing you (video calls) or on the back of the
  lid facing out. A printed clip for the bezel isn't drawn yet; the Camera
  Module 3's four M2 holes are on a 21 × 12.5 mm pattern (check yours).
- The USB kill switch doesn't reach a CSI camera, so the shutter is its only
  privacy control.
