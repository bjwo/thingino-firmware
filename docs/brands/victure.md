Victure
-------
- https://govicture.com/

| FCC | Model | SOC | CMOS | RES | SPI | ETH | WIFI | PAN | TILT | Link | Notes |
|-----|-------|-----|------|-----|-----|-----|------|-----|------|------|-------|
| 2AWNK-PC420 | PC420 | T21N | JXF23 | 1080p | W25Q64 (8 MB) | + | RTL8188FTV | | | | Supported target `victure_pc420_t21n_jxf23_eth+rtl8188ftv` |
| | PC650 | T21N | JXF23 | 1080p | W25Q64JV (8 MB) | + | RTL8811CU | 355 | 100 | https://govicture.com/products/victure-pc650-1080p-home-security-camera | Target `victure_pc650_t21n_jxf23_eth+rtl8821cu` |

### PC650 notes

- **SoC / sensor / WiFi:** Ingenic XBurst T21N, JXF23 sensor (`sensor_jxf23`), Realtek RTL8811CU
  dual-band USB WiFi. RTL8811CU is the Wi-Fi-only SKU (single vendor-specific USB
  interface, no Bluetooth); the combo part is RTL8821CU. Thingino builds the Realtek
  v5.4.1 driver from source with cfg80211/nl80211 support (`package/wifi-rtl8821cu`);
  the stock module was WEXT-only and crashed the kernel on interface up.
- **Ethernet:** TF1102 10/100 LAN magnetics + T21 internal PHY, RJ45 in the base.
- **Flash:** Winbond W25Q64JVSIO (`W25Q64JV-.Q`), 8 MB, chip **U6** on the core board.
- **Boards:** interface board `YT_AK05_INTERFACE_V1_1` (PCB `XLX-D PI210`, sticker
  `HEB1/PI210-8811/B`) and core board `BJZ3YT_AK05_F23_CORE_V1_2` (PCB `XLX-M PC210`,
  sticker `HEA9/PC210D/B`). Stock firmware is Puwell IPC365 (`Alloca`, ARSP `b.ipc365.com`),
  Linux 3.10.14__isvp_turkey_1.0__, U-Boot 2013.07, env `platform:T21N,sensor:F23,wifi:8811CU`.
- **UART:** pads labelled `G`, `TX`, `RX` at the top-right of the core board near `J1`
  (115200 8N1, 3.3 V, do not connect VCC).
- **GPIOs (from stock firmware):**
  - IR-cut filter: GPIO **79 and 80** (PC15/PC16), active-high dual-coil pulse
    (`79=0, 80=1` -> night/filter removed; `79=1, 80=0` -> day/filter set; both
    returned low). This is what the stock `Alloca` `SysIRCOpen`/`SysIRCClose`
    uses; `/user/init/setir` with GPIO 25/26 is an unused legacy script.
  - IR LEDs: GPIO **81** (PC17), active high enable. Verified against the stock
    `Alloca` `SystemLed` and on hardware: GPIO 81 high with the IR-cut filter
    removed gives a bright IR image. The `/dev/pwm` channels 1/3/4 are not
    wired to the IR LEDs on the PC650; PWM channel 1 / GPIO 82 had no effect.
  - PTZ stepper motors: pan `39 40 41 42`, tilt `48 43 45 46` (`steppermotor.ko` `motors_pdata`).
  - Zoom/focus steppers are loaded by the stock firmware but unused on the PC650
    (zoom 70 71 69 68, focus 72 73 66 67).
  - Audio: 8002A speaker amp enable on GPIO 63 (active low); stock firmware
    loaded `audio.ko spk_gpio=-1`, Thingino needs `gpio.speaker = {pin: 63, active_low: true}`.
  - WiFi power enable: GPIO 50 (active low; stock `SystemWifiOpen` drives 0 and
    `SystemWifiClose` drives 1).
  - Status LEDs: green GPIO 75, red GPIO 78 (same as the PC420 target; stock
    `do_show_ledstatus` drives 78 and 75).
  - Reset button GPIO 59 and SD-card detect GPIO 52 are assumed from sibling T21 boards.
- **Teardown:** do not unscrew the base (only network parts are there). Pop off the front
  plastic frame around the ball, remove the screw above the Victure logo, work around the
  silver trim, remove the motor and the 4 board screws; the main board with the Ingenic SoC
  is on the bottom. Do not remove the 2 screws under the `HEA9/PC210D/B` label (around U8):
  they hold the lens/sensor assembly, not the board. The image sensor is U8; the flash is U6.
- **Stock backup:** CH341A dump read twice, 8,388,608 bytes,
  SHA256 `8ec1145794cb2da094f5c0e9899337986e529510117132796223a02ec519401d`.
- **FCC:** no dedicated PC650 FCC filing; PC650 appears only in the family declarations of
  2AREL-SC210 (2019) and 2AWNK-PC540 (2021) (2.4 GHz only, photos of the tested sibling).
  Japanese Giteki 214-112496 also covers PC650.
- **Image orientation / PTZ:** the sensor is mounted rotated, so the target sets
  `RAPTOR_IMAGE_HFLIP=1` and `RAPTOR_IMAGE_VFLIP=1`; the PTZ axes are
  `invert_x: false`, `invert_y: true` to match the displayed frame.
- **Known issues:** fixed-focus lens: blur requires mechanical refocusing of the lens
  barrel; no focus motor. Digital zoom in the Raptor WebRTC preview is T31-only; the
  PC650 target overlay hides the zoom selector (selecting a zoom level would otherwise
  black out the preview).
- **Audio:** speaker playback works once GPIO 63 is driven low (amp enable);
  microphone capture verified via the RTSP Opus audio stream (varying levels and
  speech-band content). If the web preview is silent, check the player mute button.
- **IR:** IR-cut filter and IR LEDs verified on hardware (`ircut: "79 80"`,
  `ir850: 81`); `ric` handles automatic day/night switching.
