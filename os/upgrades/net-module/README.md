# Net module: wired Ethernet + a monitor-mode Wi-Fi adapter

The Pi 5 has one Ethernet port, buried at the back of the chassis, and its
onboard Wi-Fi can't do monitor mode. This clamp-on pod holds two USB adapters
and puts their ports where you can reach them:

- an **RJ45** for a USB gigabit Ethernet adapter (a second wired port: plug into
  a router or a target network while the onboard port stays on your own);
- an **SMA antenna** for a USB Wi-Fi adapter that supports **monitor mode and
  packet injection**, for Wi-Fi security practice on your own networks.

Both adapters use drivers already built into Raspberry Pi OS, so they work
when plugged in.

## Parts

| Part | Pick | Why | Price |
|---|---|---|---|
| Ethernet | USB 3.0 gigabit adapter with a **Realtek RTL8153** chip | `r8152` driver is in the kernel; tiny board once the shell is removed | ~฿250–400 (unchecked) |
| Wi-Fi | Adapter with a **MediaTek MT7612U** chip (e.g. ALFA AWUS036ACM, Panda PAU0D) | In-kernel `mt76` driver; listed as supporting monitor mode, injection and active monitor | ~฿1,200–1,800 (unchecked) |
| Antenna | RP-SMA 2.4/5 GHz dipole + RP-SMA bulkhead pigtail | Antenna on the pod wall | ~฿150–250 |
| Cables | 2 short USB cables (USB-A to the rail ports) | | — |
| Optional | Small 4-port USB 3.0 hub board inside the pod | If the rail runs out of ports | ~฿200–350 |

**Avoid for monitor mode (checked 2026-12-25 against the morrownr USB-WiFi
adapter list):** MT7921AU adapters (monitor mode broken in the driver as of
kernel 6.18) and Realtek RTL8812AU/RTL8814AU ones (the in-kernel driver needs a
kernel newer than Raspberry Pi OS ships). Source:
<https://github.com/morrownr/USB-WiFi/blob/main/home/Recommended_Adapters_for_Kali_Linux.md>

## The printed pod

`os/image/make_net_module.py` (build123d) → `hardware-custom/Net module/`:
body 104 × 56 × 34 mm with an RJ45 opening and an SMA hole on one end, a USB
cable slot on the other, four floor posts for M2 screws or cable ties, and a
vented lid. It bolts to the same rail clamp as the comms module.

**This is v0: measure your two adapter boards and the RJ45 jack first** and
change the numbers at the top of the script (opening size, positions), then
re-run it. Adapters vary a lot once their plastic shells come off.

## Using it

```bash
ip -br link                     # new eth1 (Ethernet) and wlan1 (Wi-Fi) appear
nmcli device                    # NetworkManager sees both
sudo nmcli device set wlan1 managed no      # keep NetworkManager off the test adapter
sudo ip link set wlan1 down
sudo iw dev wlan1 set type monitor
sudo ip link set wlan1 up
sudo iw dev wlan1 info          # "type monitor" = ready
```

`apps/deck-net` (the deck's nmap TUI) can scan through `eth1` like any other
interface.

**Only scan or capture networks you own or have written permission to test.**
Unauthorised access is a crime in Thailand (Computer Crime Act B.E. 2550) and
almost everywhere else.

## Works with the kill switches

For a true power cut (Level 2 in `docs/KILL-SWITCHES.md`), run the Wi-Fi
adapter's USB 5 V wire through the WIFI toggle: lever OFF = the adapter has no
power.
