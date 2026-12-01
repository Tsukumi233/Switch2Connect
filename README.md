<p align="right">
  <strong>English</strong> | <a href="README_zh.md">简体中文</a>
</p>

<p align="center">
  <a href="https://github.com/Tsukumi233/Switch2Connect/releases/latest">
    <img width="160" alt="Switch 2 Connect Modern icon" src="resources/images/icon.png" />
  </a>
</p>

<h1 align="center">Switch 2 Connect Modern</h1>

<p align="center">
  <strong>Use Nintendo Switch 2 Joy-Con 2, Switch 2 Pro Controller, NSO GameCube Controller, and Mobapad M12 Pro on Windows 10/11</strong><br />
  An independently maintained <strong>Windows 11 Fluent UI (Qt)</strong> fork of Switch 2 Connect with native Bluetooth LE, 133Hz ESP32-S3 bridge, 500Hz USB wired mode, 1000Hz gyro, DualSense audio haptics, Preserve Switch Pairing, and built-in English / Simplified Chinese UI.
</p>

<p align="center">
  <a href="https://github.com/Tsukumi233/Switch2Connect/releases/latest"><img src="https://img.shields.io/github/v/release/Tsukumi233/Switch2Connect?style=flat-square&color=9be1e6&labelColor=20252d" alt="Latest Release"></a>
  <a href="https://github.com/Tsukumi233/Switch2Connect/releases"><img src="https://img.shields.io/github/downloads/Tsukumi233/Switch2Connect/total?style=flat-square&color=9be1e6&labelColor=20252d" alt="Total Downloads"></a>
  <a href="https://github.com/Tsukumi233/Switch2Connect/stargazers"><img src="https://img.shields.io/github/stars/Tsukumi233/Switch2Connect?style=flat-square&color=e4896e&labelColor=20252d" alt="GitHub Stars"></a>
  <a href="LICENSE.md"><img src="https://img.shields.io/github/license/Tsukumi233/Switch2Connect?style=flat-square&color=9be1e6&labelColor=20252d" alt="GPL-3.0 License"></a>
  <br />
  <a href="#system-requirements"><img src="https://img.shields.io/badge/platform-Windows%2010%2F11%20%7C%20ESP32--S3%20N16R8-4cc2ff?style=flat-square&labelColor=20252d" alt="Platform: Windows 10/11 and ESP32-S3 N16R8"></a>
  <a href="README_zh.md"><img src="https://img.shields.io/badge/UI%20languages-English%20%7C%20%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-e4896e?style=flat-square&labelColor=20252d" alt="UI Languages: English and Simplified Chinese"></a>
</p>

<p align="center">
  <a href="https://github.com/Tsukumi233/Switch2Connect/releases/latest"><strong>Download Latest Release</strong></a>
  &nbsp;·&nbsp;
  <a href="#whats-new-in-modern">What's New</a>
  &nbsp;·&nbsp;
  <a href="#quick-start">Quick Start</a>
  &nbsp;·&nbsp;
  <a href="#supported-controllers--modes">Compatibility</a>
  &nbsp;·&nbsp;
  <a href="#feature-overview">Features</a>
  &nbsp;·&nbsp;
  <a href="#esp32-s3-n16r8-guide">ESP32-S3 Guide</a>
  &nbsp;·&nbsp;
  <a href="#steam-input-setup">Steam Setup</a>
  &nbsp;·&nbsp;
  <a href="#running--building-from-source">Build from Source</a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/devices-dark-en.png" />
    <source media="(prefers-color-scheme: light)" srcset="docs/images/devices-light-en.png" />
    <img alt="Switch 2 Connect Modern Devices page showing Switch 2 Pro Controller, merged Joy-Con 2 pair, and NSO GameCube Controller" src="docs/images/devices-dark-en.png" width="960" />
  </picture>
</p>

> [!NOTE]
> **Switch 2 Connect Modern** is an independently maintained fork built on top of upstream [TommyWabg/Switch2Connect](https://github.com/TommyWabg/Switch2Connect) (v3.5 core), featuring a redesigned Qt / Windows 11 Fluent Design desktop interface, bilingual localization, Preserve Switch Pairing mode, and ongoing UX and performance improvements. Looking for the original classic interface or Microsoft Store edition? See [Upstream & Credits](#upstream--credits).

---

## What's New in Modern

* **Windows 11 Fluent Design Interface (PySide6 / Qt):** Structured 6-page navigation (**Devices**, **Mapping**, **Gyro**, **Rumble**, **Profiles**, **Settings**), automatic Light/Dark mode, Windows DWM accent color support, DPR-aware high-DPI scaling, crisp 4-square Switch player LED indicators, unfocused scroll-wheel protection, and tuned rendering performance.
* **English & Simplified Chinese UI:** Follows your Windows display language automatically, or switch manually under **Settings → Interface → Language** (takes effect on next launch).
* **Preserve Switch Pairing:** Turn on **Settings → Hardware → Preserve Switch pairing** before connecting a controller already paired with your Nintendo Switch 2. Hold **SYNC** for each temporary PC session over system Bluetooth or the ESP32-S3 bridge — once disconnected from PC, press any button on the controller to reconnect straight back to your Switch 2 console without re-pairing. *(Defaults to off. If a prior PC connection already replaced the console registration, pair with the console once first.)*
* **Redesigned Mapping, Recording & Calibration UX:** Accent-highlighted customized mappings, collapsible category picker with inline **Configure** buttons, compact keycap-pill key recorder, interactive stick & GameCube trigger (`0–255`) calibration wizards, and semantic driver health indicators.
* **Built-in Pro Controller 2 Desktop Controls (`Pro 2 GL Desktop`):** Ready-to-use desktop control layer on a fresh install, or import [Pro2-GL-Desktop.yaml](resources/profiles/Pro2-GL-Desktop.yaml) under **Profiles → Import** with **Keep current profiles** checked.

<details>
<summary><strong>Pro Controller 2 Desktop Controls Reference (<code>Pro 2 GL Desktop</code>)</strong></summary>

Select **Pro 2 GL Desktop** from the title-bar profile switcher (uses ViGEmBus with Xbox 360 output). Hold **GL** for desktop controls and release to resume your game; hold **GR** to aim with right-stick gyro output.

| Input | Action (While Holding **GL**) | Action (Normal Game Layer) |
| :--- | :--- | :--- |
| **Left Stick** | Move mouse cursor | Left analog stick |
| **Right Stick** | Scroll page (Up/Down) | Right analog stick |
| **ZL / ZR** | Left click (hold to drag) / Right click | Left / Right trigger |
| **Right Stick Click** | Middle click | Right stick click |
| **A / B** | `Enter` / `Escape` | Standard A / B |
| **X / Y** | Copy (`Ctrl+C`) / Paste (`Ctrl+V`) | Standard X / Y |
| **L / R** | Browser Back / Forward | Standard L / R |
| **D-Pad** | Arrow keys | Standard D-Pad |
| **+ / −** | Switch windows / On-screen keyboard | Standard + / − |
| **Capture** | Print Screen | `F12` (Steam screenshot) |
| **GR** | — | Hold for right-stick gyro aiming |

</details>

<details>
<summary><strong>More Modern UI Screenshots (Mapping, Gyro, Settings)</strong></summary>

<br />

| Controller Mapping & Back Buttons | 1000Hz Gyro, 9-Axis & DJG |
| :---: | :---: |
| ![Mapping page](docs/images/mapping-dark-en.png) | ![Gyro page](docs/images/gyro-dark-en.png) |

| Hardware, Preserve Switch Pairing & App Settings |
| :---: |
| ![Settings page](docs/images/settings-dark-en.png) |

</details>

---

## Quick Start

1. **Download:** Grab the latest `Switch2Connect_*.exe` from [**GitHub Releases**](https://github.com/Tsukumi233/Switch2Connect/releases/latest). No separate Python installation is required.
2. **Install Virtual Controller Driver:** Launch the app. It detects whether your selected driver (**WinUHid**, **ViGEmBus**, or **USBIP**) is missing or incomplete and provides one-click **Install / Repair** prompts (approve the Windows UAC administrator prompt when asked).
3. **Connect Your Controller:** Hold the **SYNC** button on your Switch 2 controller (or press any button if already paired with this PC/bridge).
   * **Important:** **Do not** pair controllers manually in Windows Bluetooth Settings — Switch 2 Connect uses automatic BLE GATT discovery.
   * Want to keep your Switch 2 console pairing intact? Enable **Settings → Hardware → Preserve Switch pairing** *before* holding **SYNC**.
4. **Configure:** Use the **Devices** page to pick your driver, emulated controller type, and button layout, then fine-tune mappings, gyro, rumble, and per-app profiles from the left navigation bar.

> [!TIP]
> Because releases from this independent fork are unsigned open-source builds, Windows Defender SmartScreen may display an "unrecognized app" warning on first run. You can verify the source code or [build the executable yourself](#running--building-from-source).

---

## Supported Controllers & Modes

| Category | Supported Hardware / Backends | Details |
| :--- | :--- | :--- |
| **Controllers** | Switch 2 Pro Controller, Switch 2 Joy-Con 2 (L/R), NSO GameCube Controller, Mobapad M12 Pro | Joy-Con 2 supports merged pair, split single-hand (Vertical / Horizontal), and mixed L/R pairing with Mobapad M12 Pro. |
| **Connection & Polling Rate** | **System Bluetooth LE** (up to **70Hz** on Win 11 / **20Hz** on Win 10)<br />**ESP32-S3 N16R8 Bridge** (up to **133Hz**)<br />**USB Wired** (up to **500Hz** for Pro 2 & NSO GameCube) | Uses Windows `ThroughputOptimized` BLE mode for lower wireless latency; wired mode includes integrated HidHide management. |
| **WinUHid Backend** | Emulates **Xbox One** (with Impulse Triggers), **PS4 (DS4)**, **PS5 (DualSense)** | Also powers Virtual HID keyboard & mouse output for games that block standard Win32 input. |
| **ViGEmBus Backend** | Emulates **Xbox 360**, **PS4 (DS4)** | Can be downloaded and installed automatically in-app after UAC authorization. |
| **USBIP Backend** | Emulates **Switch 1 Joy-Con / Pro**, **Switch 2 Pro Controller**, **PS5 DualSense (with Audio Haptics)** | Exposes a 4-channel DualSense audio haptic playback endpoint and native Switch 2 / SDL3 HD Rumble support. |

---

## Feature Overview

### Connectivity & Hardware
* **Preserve Switch Pairing:** Temporary PC connection mode over system Bluetooth or ESP32-S3 that avoids overwriting your Switch 2 console pairing.
* **Windows 10 & 11 Native BLE + Low-Latency Mode:** Supports Windows 10 (22H2+, 20Hz OS BLE limit) and Windows 11 (up to 70Hz) with `ThroughputOptimized` connection parameters.
* **ESP32-S3 N16R8 Low-Latency BLE Bridge (133Hz):** Built-in firmware manager (**Settings → Hardware → ESP32-S3 bridge**) for flashing, repairing, and deleting firmware, BOOT/OTG monitoring, smart COM port auto-detection, and controller bonding.
* **Wired USB Controller Support (500Hz):** USB support for Switch 2 Pro Controller and NSO GameCube Controller with automatic USB interface fallback for GameCube rumble, auto/manual scanning, and integrated **HidHide** cloaking under **Settings → Hardware → Wired controller**.
* **Mobapad M12 Pro Support:** Automatic detection over system Bluetooth and ESP32-S3 with full buttons, sticks, mouse mode, gyro, accelerometer, rumble, and cross-side merging with an official Joy-Con 2.

### Virtual Drivers, Rumble & Haptics
* **Unified Driver Management:** Live status verification from active devices, Driver Store packages, services, and runtime availability with one-click **Install / Repair / Uninstall** for WinUHid, ViGEmBus, USBIP, and HidHide.
* **DualSense Audio Haptic Feedback (USBIP PS5 Mode):** Exposes a 4-channel audio playback endpoint supporting DualSense audio haptics, standard PS5 rumble, Xbox rumble translation, and adaptive-trigger feedback translated into independent left/right HD Rumble.
* **Xbox One Impulse Triggers (WinUHid Xbox One Mode):** Translates LT/RT impulse force feedback into independent left/right high-frequency HD Rumble overlays, with configurable strength, **Dynamic** or **Fixed** frequency, and a smooth 90 ms linear release envelope (**Rumble → Impulse triggers**).
* **Customizable Rumble Engine:** Adjustable strength (`0–10`), frequency (`1–10`), audio-sync delay (ms), and three rumble modes:
  * **Xbox Mode:** Dynamic frequency scaling and high-frequency masking to emulate dual-motor controllers (*Strength 5 + Frequency 10* ≈ DualSense Edge; *Strength 10 + Frequency 10* ≈ Xbox Elite Series 1).
  * **Switch Mode:** Direct LRA HD Rumble frequency routing for authentic Nintendo tactile feel.
  * **SDL3 Native Mode (Switch 2 Emu):** Forwards SDL3 HD Rumble directly to Pro Controller 2 and Joy-Con 2 (not supported on NSO GameCube Controller).
* **Controller Ping / Identification:** Dedicated **Ping** button on each player card vibrates that controller to identify players in multiplayer sessions.

### Motion Controls, Gyro & Magnetometer
* **1000Hz Gyro Engine:** Smooth 1000Hz interpolation loop for **Gyro Mouse** and **Joy-Con IR Mouse**, paired with non-interpolated 1000Hz real-time packet forwarding to external emulators with zero synthetic delay.
* **Native DS4 / DualSense Motion & Cemuhook UDP Server:** Native motion reporting in PS4/PS5 modes for Steam Input and compatible games, plus a **Cemuhook UDP** server on `127.0.0.1:26760` with horizontal Yaw sensitivity levels (`1–5`, where Level 1 = 1:1 rotation and Level 5 = Switch 1 Joy-Con sensitivity).
* **In-App Gyro Control (Mouse, R Joystick & Steering):** Aim with mouse, map to right stick, or steer with absolute accelerometer tilt mapped to Left Stick X. R Joystick and Steering use a separate mapping scope so standard controller buttons remain intact.
* **9-Axis (Magnetometer) & 6-Axis Modes:** Choose magnetometer-assisted 9-axis tracking to reduce long-term yaw drift (with automatic confidence gating against magnetic interference), or pure 6-axis horizon-aligned tracking.
* **Pro Gyro Aiming Controls:**
  * **Stick Assist:** Blend right thumbstick input alongside gyro aiming.
  * **Always Active, Gyro Lock, Trigger Deadzone & Trigger Dampening:** Configure always-on gyro, hold/tap gyro lock, button-triggered deadzones (with press/release pause and tail duration to stop click jitter), and proportional sensitivity dampening while firing or steering.
  * **Gyro Pass-Through Refinements:** Independent **9-Axis Assist**, **Horizon Lock** (roll compensation), and smooth **Soft Deadzone** sliders.
* **Dual Joy-Con Gyro (DJG):** Combines both Joy-Con gyros when merged for stutter-free ratcheting — a **Dominant** side anchors orientation while the **Sub** side accelerates fast sweeps (threshold 30, capped at 2×, opposing motion ignored). Includes dedicated **DJG** trigger mapping with **Toggle / Hold** activation and three modes: **Switch Dominant Side**, **Switch Gyro Side**, and **Single Side Toggle** (including `Dominant Side: None` for direct dual-side fusion).
* **Gyro & Magnetometer Calibration:** Permanent sensor bias calibration directly from the **Devices** / **Gyro** pages and controller menus.

### Remapping, Joy-Con & Profiles
* **Full Remappability & Custom Input Recording:** Remap every button — including **GL, GR, SL_L, SL_R, SR_L, SR_R, C (Chat), Home, Capture**, and **NSO GameCube L/R Analog Trigger Click** — as well as joysticks (L/R Stick, WASD, Mouse, Scroll Wheel) and **Joy-Con IR Sensors** (per-side threshold, IR Mouse sensitivity, clicks, scroll). Record arbitrary multi-key keyboard/mouse/gamepad combos with **Tap** or **Hold** playback.
* **Mode Shift Layer & Emulation-Specific Categories:** Hold or Tap to activate an alternate button layer (or auto-activate with In-app Gyro), with independent mapping & rumble categories stored per emulation mode (Xbox, PS4, PS5, Switch 2).
* **On-the-Fly Layout Switching & Per-Controller Deadzones:** Instant toggle between **Xbox** and **Switch** face-button layouts (including consistent NSO GameCube ABXY mapping), plus independent L/R joystick deadzones (linked or separate) saved per controller family.
* **Profile-Based Keyboard & Mouse Output:** Choose per-profile **Win32 API** or **WinUHid Virtual HID** keyboard and mouse backends (falls back to Win32 API when WinUHid is unavailable).
* **Profile Management & Auto-Switching:** Create, rename, reset, delete, import, and export `.yaml` profiles (optionally including controller calibration data). Switch seamlessly via:
  * **Per-Application Auto-Switch:** Bind one or more `.exe` targets to activate profiles automatically when focused.
  * **Profile Switching Combo:** Press a custom trigger + profile key combo for instant switching.
  * **Auto / Manual Change Profile Overlay:** Cycle checked profiles automatically after 2s idle or pick interactively via an on-screen overlay.
* **Dynamic Joy-Con Split/Merge, V/H Persistence & L/R Gyro:** Split or merge Joy-Cons without restarting, switch single Joy-Cons between **Vertical** and **Horizontal** hold (persisted per Bluetooth MAC address), and choose Left or Right Joy-Con for merged gyro input.

### Desktop & Power Features
* **Auto-Disconnect & One-Click Disconnect:** Disconnect any controller from its player card menu, or enable 3-way **Auto-Disconnect** (`Never`, `When idle`, `After time`).
* **3-Level Power Saving:** **Off** (lowest latency, all features active), **Auto** (reduces idle CPU usage while keeping controls/motion/scanning; haptics may occasionally drop), and **Full** (buttons/sticks/non-motion mappings only; disables rumble, motion, and background polling once controllers are connected).
* **Windows Integration:** Run at startup, start minimized, hide to system tray, configurable close button behavior (`Quit` or `Hide to tray`), Capture button → Windows screenshot (`Win + PrtScn`), window geometry persistence, and standalone `.exe` distribution.

---

## Known Limitations

* **No Amiibo Support:** NFC / Amiibo reading and writing are not implemented.
* **No Switch 2 Pro Controller Wireless Audio:** Wireless audio for the Switch 2 Pro Controller headphone jack and microphone is not supported.
* **No NSO GameCube Controller Gyro:** Gyro packets from the NSO GameCube Controller cannot be decoded yet.
* **NSO GameCube Controller Rumble:** The hardware rumble brake command is unknown, so only basic on/off rumble is supported without variable PWM strength.
* **No Charging Grip Back Buttons:** Back buttons on the Switch 2 Joy-Con Charging Grip are not supported.
* **Supported Hardware Scope:** This fork targets official Nintendo Switch 2 controllers and Mobapad M12 Pro Joy-Cons only; Switch 1 controllers and other third-party pads are not planned.
* **Mobapad M12 Pro Limitations:** Battery always reports full, and no magnetometer data is available.

---

## System Requirements

* **OS:** Windows 10 (22H2 or later) or **Windows 11 (highly recommended)**.
  * Windows 11 supports Bluetooth LE polling rates up to **70Hz**; Windows 10 is capped at **20Hz** by the OS BLE stack.
* **Bluetooth / Bridge:** Bluetooth 5.0+ adapter for stable low-latency wireless play. For console-grade **133Hz** wireless polling, an **ESP32-S3 N16R8** board is strongly recommended.
* **Virtual Controller Drivers** *(auto-detected with one-click in-app installation/repair)*:
  * [WinUHid](https://github.com/lurebat/WinUHid) — Xbox One, PS4, PS5 emulation & Virtual HID keyboard/mouse
  * [ViGEmBus](https://github.com/nefarius/ViGEmBus) — Xbox 360 & PS4 emulation
  * [usbip-win2](https://github.com/vadimgrn/usbip-win2) — Switch 1, Switch 2 Pro, & PS5 DualSense (with Audio Haptics) emulation

---

## ESP32-S3 N16R8 Guide

<p align="center">
  <img width="447" height="235" alt="ESP32-S3 N16R8 wiring and port guide" src="https://github.com/user-attachments/assets/6bb295fb-bc2c-4cb4-b859-ead65429ee64" />
</p>

### Firmware Installation
1. Hold the **BOOT** button on your ESP32-S3 N16R8 board.
2. While holding **BOOT**, plug the board's **OTG USB-C port** into your PC.
3. Open **Settings → Hardware → ESP32-S3 bridge → Manage firmware…** inside Switch 2 Connect Modern.
4. Click **Install** and wait until flashing completes.
5. Unplug and reconnect the ESP32-S3 N16R8 board.
6. Reconnect controllers previously paired via system Bluetooth by pressing **SYNC**.

### Buying Checklist
1. Look specifically for **ESP32-S3 N16R8** (16MB Flash + 8MB PSRAM). Avoid `N8R2`, `N8R8`, or standard `ESP32` boards.
2. Choose **ESP32-S3-WROOM-1** (built-in PCB antenna) for plug-and-play use; only pick **WROOM-1U** if you need an external antenna (e.g., inside a metal case).
3. Ensure the board includes a dedicated **OTG USB port** (commonly a dual USB-C board), which is required for data transfer and flashing.

---

## Steam Input Setup

Because Switch 2 Connect Modern emulates Xbox, PlayStation, and Switch controllers, Steam Input's default overrides can double-swap your buttons if misconfigured. For consistent in-game button prompts and layout switching:

1. Open **Steam → Settings → Controller → Show Advanced Settings**.
2. Turn **ON** **Enable Steam Input for Xbox controllers**.
3. Set **PlayStation Controller Support** to **Enabled** *(not "Enabled in Games w/o Support")*.
4. Switch layouts directly inside Switch 2 Connect Modern (**Devices → Button layout**).

---

## Calibration Guides

### 6-Axis Gyro Calibration
1. Place your controller on a completely flat, stationary surface and do not touch it.
2. Open **Devices** or **Gyro** and click **Calibrate** next to **Calibrate gyro**.
3. Wait for the countdown to finish — the calculated sensor bias is saved permanently.

### 9-Axis Magnetometer Calibration
1. On the **Devices** page, open the **`···`** menu on your controller card and select **Calibrate magnetometer**.
2. Continuously move the controller in a **"figure-8"** pattern in the air for 5–10 seconds, rotating across all three axes ([watch demonstration video](https://youtu.be/J_cZnPcW-Yw)).
3. Open the **`···`** menu again and select **Stop magnetometer calibration** to save the magnetic bias.

---

## Running & Building from Source

### Run from Source
Requires **Python 3.11** on Windows:

```powershell
pip install -r requirements.txt
python src/gui.py
```

Or double-click `RUN ME.bat`. Existing configurations and shortcuts from the classic interface open directly into the Modern Qt interface.

> **Architecture Note:** Controller discovery, input processing, and emulation keep their upstream module paths, while UI state and actions live in `src/app_core` and the Fluent interface lives in `src/ui_modern`.

### Build the Windows Executable
Install `requirements.txt` in a Python 3.11 environment and run:

```powershell
.\package.bat
```

* Use `.\package_with_log.bat` for a console build with system Bluetooth diagnostic logging.
* The build script fetches driver installers, ESP32-S3 firmware, and package defaults from the official upstream v3.5 release. For offline builds, set `SWITCH2CONNECT_UPSTREAM_EXE` to a local copy of `Switch2Connect_v3.5.exe`.

---

## Upstream & Credits

**Switch 2 Connect Modern** is an independent fork of **[TommyWabg/Switch2Connect](https://github.com/TommyWabg/Switch2Connect)**, which itself was extensively developed from **[Nadeflore/switch2-controllers](https://github.com/Nadeflore/switch2-controllers)**. Deep thanks to TommyWabg and all upstream contributors for making Switch 2 controller support on Windows possible!

* Looking for the original classic UI or the **Microsoft Store** version? Visit upstream **[TommyWabg/Switch2Connect](https://github.com/TommyWabg/Switch2Connect)**.
* Want to tip the original Switch 2 Connect author? You can support TommyWabg on **[Ko-fi](https://ko-fi.com/tagayama)**.

### Open-Source & Reverse-Engineering Acknowledgments
* **[TommyWabg/Switch2Connect](https://github.com/TommyWabg/Switch2Connect):** Upstream Switch 2 Connect application and core v3.5 engine.
* **[Nadeflore/switch2-controllers](https://github.com/Nadeflore/switch2-controllers):** Foundational Switch 2 controller support on PC.
* **[TheFrano/joycon2py](https://github.com/TheFrano/joycon2py), [german77/JoyconDriver](https://github.com/german77/JoyconDriver), [darthcloud/BlueRetro](https://github.com/darthcloud/BlueRetro/issues/1249):** Foundational protocol research and reverse-engineering.
* **[nefarius/ViGEmBus](https://github.com/nefarius/ViGEmBus), [lurebat/WinUHid](https://github.com/lurebat/WinUHid), [vadimgrn/usbip-win2](https://github.com/vadimgrn/usbip-win2):** Virtual controller driver backends.
* **[ndeadly/switch2_controller_research](https://github.com/ndeadly/switch2_controller_research):** Switch 2 Pro Controller emulation and wired input translation research.
* **[dekuNukem/Nintendo_Switch_Reverse_Engineering](https://github.com/dekuNukem/Nintendo_Switch_Reverse_Engineering), [mart1nro/joycontrol](https://github.com/mart1nro/joycontrol):** Switch 1 Pro Controller and Joy-Con emulation references.
* **[LeonChrome/XinHeLianSheng-Pro2-Bridge](https://github.com/LeonChrome/XinHeLianSheng-Pro2-Bridge):** Inspiration for ESP32-S3 N16R8 bridge, DualSense audio haptics, and USBIP Switch 2 emulation.
* **[SundayMoments/DS5_Bridge](https://github.com/SundayMoments/DS5_Bridge):** DualSense audio endpoint HID descriptor reference.
* **[JibbSmart/JoyShockLibrary](https://github.com/JibbSmart/JoyShockLibrary):** Switch 1 Joy-Con gyro orientation reference.
* **[RyanCopley/NSO-GameCube-Controller-Pairing-App](https://github.com/RyanCopley/NSO-GameCube-Controller-Pairing-App):** NSO GameCube Controller features and BLE throughput-optimized mode reference.
* **[DarkEslariate/m12-pro-support](https://github.com/DarkEslariate/Switch2Connect/tree/m12-pro-support):** Mobapad M12 Pro Joy-Con support.

## License

Released under the [GNU General Public License v3.0](LICENSE.md).
