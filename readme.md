# MP3 doorbell for Home Assistant

[![3D Printing](https://img.shields.io/badge/3D_printing-STL-green)](#)
[![ESPhome](https://img.shields.io/badge/homeassistant-ESPhome-green)](#)
[![License](https://img.shields.io/badge/license-CC%20BY--SA%204.0-blue)](http://creativecommons.org/licenses/by-sa/4.0/)

<p align="center">
  <img src="./print/doorbell/rendering/rendering_doorbell_and_power_supply.png" alt="Power supply and doorbell side by side on a DIN rail" width="760">
</p>

This project features an ESP32-based doorbell designed for integration with Home Assistant. It allows you to play custom doorbell sounds from an SD card or stream audio, making it a versatile addition to your smart home setup.

## Features
- **Robust design**: A 3D-printed structure for mounting on a DIN rail.
- **Standalone functionality**: Fully functional doorbell without any need to build automations in Home Assistant.
- **Versatile audio output**: Can be used as an audio output device for any Home Assistant automation, not limited to doorbell use.
- **Custom sounds**: Play your own MP3 files as ringtone.
- **SD card support**: Optional support to provide exchangeable ringtones via SD card, or use streaming audio via a network player.
- **Doorbell light support**: Includes light effects when ringing.
- **Home Assistant integration**: Exposes states and events via ESPHome, enabling triggers for automations.
- **Low-cost hardware**: Build the doorbell for approximately $10 to $15 (without power supply, speaker and button).
- **Optional power supply**: Separate 5V power supply with dual USB-C ports for usage with other DIN rail parts.
- **Example automations**: Includes example code for triggering actions when the door is rung, like camera snapshots.

| Doorbell with SD card | Doorbell without SD card | Optional 5V power supply |
| :---: | :---: | :---: |
| <img src="./print/doorbell/rendering/rendering_doorbell_case.png" width="280" alt="Doorbell case with SD card slot"> | <img src="./print/doorbell/rendering/rendering_doorbell_case_no_sd.png" width="280" alt="Doorbell case without SD card slot"> | <img src="./print/power_supply/rendering/rendering_power_supply.png" width="280" alt="5V power supply with two USB-C sockets"> |

## Table of Contents
- [Mechanics](#mechanics)
- [Electronics](#electronics)
- [Usage: MP3 doorbell](#mp3-doorbell)
- [Usage: MP3 doorbell with SD card ringtones](#mp3-doorbell-with-sd-card-ringtones)
- [Usage: MP3 doorbell with streaming audio ringtones](#mp3-doorbell-with-streaming-audio-ringtones)
- [Usage: Camera snapshot](#doorbell-with-camera-snapshot-and-ai-push-notification)
- [Usage: Home Reminder](#home-reminder)
- [Acknowledgements](#acknowledgements)
- [Development](#development)
- [License](#license)
- [Authors](#authors)

## Mechanics

Each housing consists of a case and a side wall, held together by six countersunk screws. It fits on a 35 mm DIN rail and is secured with a hook that clicks into the case. The side wall and the hook are the same for all housings.

For the doorbell there is one case with an SD card slot and one without. They need slightly different [electronics](#electronics).

### Printed parts

**Printer settings** (Bambu Studio, Bambu Lab H2D, 0.4 mm nozzle, one part per plate):

| Setting | Value |
| --- | --- |
| Material | PETG. PLA is possible for the doorbell only, not for the power supply: it softens with heat |
| Layer height | Cases: 0.24 mm (*0.24mm Standard @BBL H2D*). It saves about 14 % of the time against 0.20 mm. All other parts: 0.20 mm (*0.20mm Standard @BBL H2D*) |
| Walls, infill | 2 walls, 15 % grid. More infill has no use: the walls are so thin that they are solid anyway |
| Orientation | Load the STL files as they are, they are already turned into print orientation. The hook lies on its side, so its spring arm does not bend across the layers |
| Supports, brim | None. The remaining bridges are at most about 7 mm wide |
| Labels | *Wall generator: Arachne*. With *Classic*, the default, most of the text is missing on `Label.stl`, `power_supply_label_main.stl` and `power_supply_label_top.stl`, because its strokes are thinner than one line |

Times and weights are slicer estimates for PETG. Nothing in these tables has been test printed in the current version.

**Doorbell** (print one of the two cases)

| Part | On the print bed | Qty | Time each | Weight each |
| ---- | ---------------- | --- | --------- | ----------- |
| [`case.stl`](./print/doorbell/case.stl) | <img src="./print/doorbell/rendering/case.png" width="200"/> | 1, with SD card | 1 h 19 min | 27 g |
| [`case_no_sd.stl`](./print/doorbell/case_no_sd.stl) | <img src="./print/doorbell/rendering/case_no_sd.png" width="200"/> | 1, without SD card | 1 h 16 min | 26 g |
| [`Sidewall.stl`](./print/shared_parts/Sidewall.stl) | <img src="./print/shared_parts/rendering/Sidewall.png" width="200"/> | 1 | 15 min | 5.6 g |
| [`hook.stl`](./print/shared_parts/hook.stl) | <img src="./print/shared_parts/rendering/hook.png" width="200"/> | 1 | 14 min | 1.3 g |
| **Total** | | | **about 1 h 48 min** | **34 g** |

**5V power supply**, optional

| Part | On the print bed | Qty | Time each | Weight each |
| ---- | ---------------- | --- | --------- | ----------- |
| [`power_supply.stl`](./print/power_supply/power_supply.stl) | <img src="./print/power_supply/rendering/power_supply.png" width="200"/> | 1 | 47 min | 19 g |
| [`Sidewall.stl`](./print/shared_parts/Sidewall.stl) | <img src="./print/shared_parts/rendering/Sidewall.png" width="200"/> | 1 | 15 min | 5.6 g |
| [`hook.stl`](./print/shared_parts/hook.stl) | <img src="./print/shared_parts/rendering/hook.png" width="200"/> | 1 | 14 min | 1.3 g |
| **Total** | | | **1 h 16 min** | **26 g** |

**Labels**, optional. For contrast, print the text in a second color: change the filament where the raised text begins, 1.5 mm above the bed.

| Part | On the print bed | Qty | Time each | Weight each |
| ---- | ---------------- | --- | --------- | ----------- |
| [`Label.stl`](./print/doorbell/Label.stl) | <img src="./print/doorbell/rendering/Label.png" width="200"/> | 1 (doorbell) | 8 min | 1.3 g |
| [`Label_Top.stl`](./print/doorbell/Label_Top.stl) | <img src="./print/doorbell/rendering/Label_Top.png" width="200"/> | 1 (doorbell) | 8 min | 0.7 g |
| [`Label_Bottom.stl`](./print/doorbell/Label_Bottom.stl) | <img src="./print/doorbell/rendering/Label_Bottom.png" width="200"/> | 1 (doorbell) | 8 min | 0.8 g |
| [`power_supply_label_main.stl`](./print/power_supply/power_supply_label_main.stl) | <img src="./print/power_supply/rendering/power_supply_label_main.png" width="200"/> | 1 (power supply) | 7 min | 0.6 g |
| [`power_supply_label_top.stl`](./print/power_supply/power_supply_label_top.stl) | <img src="./print/power_supply/rendering/power_supply_label_top.png" width="200"/> | 1 (power supply) | 7 min | 0.4 g |
| [`power_supply_label_bottom.stl`](./print/power_supply/power_supply_label_bottom.stl) | <img src="./print/power_supply/rendering/power_supply_label_bottom.png" width="200"/> | 1 (power supply) | 7 min | 0.4 g |

### Assembly

Besides the printed parts and the [electronics](#electronics) you need for each case six countersunk screws M3 × 5 mm (DIN 965 or ISO 7046, head diameter up to 5.8 mm), and for all of them a DIN rail 35 × 7.5 mm, thin wire, a soldering iron and hot glue. Do not use longer screws: next to the SD card slot the screw ends at the chamber of the DF Player.

1. Put the electronics into the case:
   - ESP32: slide it from above into the two vertical guides, down to the floor. USB socket towards the opening in the front, components towards the side with the hook channel. The guides fit a board of 28 × 52 mm. Pin headers are not needed, solder the wires directly.
   - Screw terminals: into the shafts at both ends, screws towards the round holes, wire openings towards the slots.
   - SD card version: DF Player into the chamber behind the card slot.
   - Version without SD card: MAX98357A into the frame on the floor, onto the two pins.
   - Power supply: the two USB-C sockets into the pockets in the front, the 5V module into the free space behind, its two AC pads towards the 230V screw terminal. Leave room for the [fuse and the varistor](#fuse-and-varistor).
2. Do the wiring, see [Electronics](#electronics). For the power supply this includes the [fuse and the varistor](#fuse-and-varistor) on the 230V side. Test the doorbell with 5V before you close it.
3. Secure the electronic components with hot glue. The ESP32 needs only a small drop: the guides and the side wall hold it.
4. Attach the side wall to the case using the six screws. They cut their thread into the plastic: tighten them by hand only, until the heads are flush. The side wall lies on the edge of the case all around, nothing inside presses against it.
5. Push the labels into their pockets, if you use them.
6. Mount the closed case on the DIN rail, with the hook channel at the top. Several cases can stand side by side without a gap.
   - Tilt the top of the case towards you and hook the fixed nose at the bottom behind the lower edge of the rail.
   - Swing the top towards the rail until the case lies flat on it.
   - Push the hook from above into its channel, spring arm towards the front of the case. It clicks several times and wedges itself behind the upper edge of the rail. Push until the case no longer moves. The teeth keep the hook in place, also upside down.
   - To remove the case, put a flat screwdriver into the window of the hook and pull it out upwards.

| Doorbell with SD card | Doorbell without SD card | 5V power supply |
| :---: | :---: | :---: |
| <img src="./print/doorbell/rendering/doorbell_open.png" width="280" alt="Doorbell with ESP32, DF Player and screw terminals"> | <img src="./print/doorbell/rendering/doorbell_no_sd_open.png" width="280" alt="Doorbell with ESP32, MAX98357A and screw terminals"> | <img src="./print/power_supply/rendering/power_supply_open.png" width="280" alt="Power supply with 5V module, USB-C sockets and screw terminals"> |
| <img src="./print/doorbell/doorbell_assembly.gif" width="280" alt="Assembly animation of the doorbell with SD card"> | <img src="./print/doorbell/doorbell_no_sd_assembly.gif" width="280" alt="Assembly animation of the doorbell without SD card"> | <img src="./print/power_supply/power_supply_assembly.gif" width="280" alt="Assembly animation of the 5V power supply"> |

The pictures and animations show simplified parts without wires and hot glue.

#### Fuse and varistor

> [!WARNING]
> **The power supply needs a fuse and a varistor on the 230V side. The pictures and the animation do not show them.** The 5V module is an open board with bare 230V solder pads. Add both parts before you connect it to the mains:
>
> | Part | Where | Why |
> | --- | --- | --- |
> | Fuse 0.5 A, 250 V AC, slow blow | in the live wire (L), in front of the module | disconnects a defective module. **The linked 700 mA module has no fuse of its own.** Only leave it out with another module whose data sheet names a built-in fuse |
> | Varistor 10D561K | between L and N, behind the fuse | protects the module against voltage peaks from the mains, for example from lightning or switching |
>
> 230V mains voltage is life-threatening. Never connect the power supply to the mains while the case is open, and leave the mains connection to a qualified electrician.

Also required for connecting it:

- **Circuit breaker:** the power supply is connected behind a circuit breaker, for example on the same DIN rail. The breaker protects the wires of the installation. It does not replace the fuse: a B16 breaker carries 16 A all the time, the module needs far less than 0.1 A. A defective module can get very hot without tripping it. It does not replace the varistor either.
- Keep the mains wires and the 5V wires apart inside the case and insulate all mains solder joints.

The values for fuse and varistor come from the [data sheet of the Hi-Link PM series](https://static.chipdip.ru/lib/919/DOC012919592.pdf), which calls both the basic protection circuit. If the data sheet of your module gives other values, use those. See also the [schematic](#5v-power-supply).


## Electronics

If you want the user to be able to change the doorbell sound at runtime without recompiling, build the variant with SD card (ESP doorbell I), otherwise the simpler variant (ESP doorbell II). Further below I will show how the variant without SD card can be modified to use streamed doorbell sound.

All external connections are made with the screw terminals. The schematics show what is inside and what is outside the case.

| Terminal | Label | Connection |
| --- | --- | --- |
| J1 (top) 1, 2 | `+5V-` | 5V DC supply |
| J1 (top) 3, 4 | `+LED-` | Doorbell LED, optional |
| J1 (top) 5, 6 | `+Sw-` | Doorbell button |
| J2 (bottom) 1, 2 | `Spk1` | Speaker 8 Ohm |
| J2 (bottom) 3 to 6 | | free |

- The supply is 5V DC. You can build the [5V power supply](#5v-power-supply) described here. Be cautious, this is dangerous mains voltage! If you want to be on the safe side, buy a standard DIN rail power supply with 5V DC. Do not use your old bell transformer, it delivers AC!
- Supply the ESP32 either through the terminals or through its USB socket, never through both at once: that [can damage the board or the supply](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html). For flashing with USB, disconnect the 5V first.
- One 8 Ohm speaker is connected directly. No further amplifier is needed, and no resistors for the volume: it is controlled in software.
- The bell button is a simple closing contact to ground. The ESP32 uses its internal pull-up.
- Optionally, one LED can be attached to GPIO32, e.g. to light up the bell button at night. See [Doorbell LED](#doorbell-led) for the resistor it needs.

### Doorbell LED

GPIO32 delivers 3.3V and only a small current. Never connect an LED without a series resistor.

| What you connect | How |
| --- | --- |
| One plain LED | GPIO32 --> 330 Ohm --> LED --> GND. A red, yellow or green LED (about 2V) then draws about 4 mA. White and blue LEDs need about 3V and stay dim on 3.3V: use the transistor |
| Several LEDs, or a button with 5V lighting (resistor built in) | 5V --> LED (each plain LED with its own 330 Ohm) --> collector of an NPN transistor, for example BC337. Emitter to GND, GPIO32 --> 1 kOhm --> base |

With the transistor the LED is connected to 5V instead of ground. The firmware stays the same. The schematics show both ways. Resistors and transistor are inside the case.


### ESP doorbell I (SD card support)

| Unit price | Quantity | Partname | Example | Notes |
| ---------- | -------- | -------- | ------- | ----- |
| 5 USD | 1 | ESP32 Dev Module | <a href="https://de.aliexpress.com/item/1005006336964908.html">AliExpress</a> | Board with ESP32-WROOM and USB-C, 28 × 52 mm: the case is made for this size |
| 2 USD | 1 | DF Player mini | <a href="https://de.aliexpress.com/item/1005006263283726.html">AliExpress</a> |  |
| 1 USD | 2 | 6 pin screw terminal | <a href="https://de.aliexpress.com/item/1005006642865467.html">AliExpress</a> | 5mm pitch |
| 1 USD per set | 6 | Countersunk screw M3 × 5 mm | | DIN 965 or ISO 7046, head diameter up to 5.8 mm. For the side wall, flush |
| 3 USD | 1 | micro SD card | | Holds the MP3 files. The [DF Player](https://wiki.dfrobot.com/dfplayer_mini_sku_dfr0299) reads cards up to 32 GB with FAT16 or FAT32 |
| | 1 | Resistor 330 Ohm | | Only with a plain LED, see [Doorbell LED](#doorbell-led) |
| | 1 each | NPN transistor BC337, resistor 1 kOhm | | Only for a button with 5V lighting or several LEDs, instead of the 330 Ohm resistor |
| use your home installation | 1 | 8 Ohm Speaker | dismantle this one from <a href="https://de.aliexpress.com/item/33042023659.html">AliExpress</a> | |
| use your home installation | 1 | Doorbell button | <a href="https://de.aliexpress.com/item/1005004920346156.html">AliExpress</a> | consider using a button with 5V LED lighting, it needs a [transistor](#doorbell-led) |

Make sure to establish the following connections within the housing between ESP, DF Player and terminals:
- ESP GPIO26 (TX) --> DF Player RX (pin 2)
- ESP GPIO27 (RX) --> DF Player TX (pin 3)
- DF Player Spk1+Spk2 --> Speaker 8 Ohm
- ESP GPIO33 (internal pullup) --> Doorbell button
- ESP GPIO32 --> series resistor --> Doorbell LED (see [Doorbell LED](#doorbell-led))
- 5V and GND from screw terminal to DF player and ESP
- Ground also to the two screw terminals for the LED and the button (J1, 4 and 6)

<img src="./schematics/sd_card/schematics.svg" alt="Schematic of the doorbell with SD card, with the parts inside and outside the case"/>


### ESP doorbell II (no SD card: built-in ringtone or streaming audio)

| Unit price | Quantity | Partname | Example | Notes |
| ---------- | -------- | -------- | ------- | ----- |
| 5 USD | 1 | ESP32 Dev Module | <a href="https://de.aliexpress.com/item/1005006336964908.html">AliExpress</a> | Board with ESP32-WROOM and USB-C, 28 × 52 mm: the case is made for this size |
| 1 USD per set | 6 | Countersunk screw M3 × 5 mm | | DIN 965 or ISO 7046, head diameter up to 5.8 mm. For the side wall, flush |
| 1 USD | 1 | MAX98357A I2S Amplifier | <a href="https://de.aliexpress.com/item/1005008814235354.html">AliExpress</a> | |
| 1 USD | 2 | 6 pin screw terminal | <a href="https://de.aliexpress.com/item/1005006642865467.html">AliExpress</a> | 5mm pitch |
| | 1 | Resistor 330 Ohm | | Only with a plain LED, see [Doorbell LED](#doorbell-led) |
| | 1 each | NPN transistor BC337, resistor 1 kOhm | | Only for a button with 5V lighting or several LEDs, instead of the 330 Ohm resistor |
| use your home installation | 1 | 8 Ohm Speaker | dismantle this one from <a href="https://de.aliexpress.com/item/33042023659.html">AliExpress</a> | |
| use your home installation | 1 | Doorbell button | <a href="https://de.aliexpress.com/item/1005004920346156.html">AliExpress</a> | consider using a button with 5V LED lighting, it needs a [transistor](#doorbell-led) |

Make sure to establish the following connections within the housing between ESP, I2S amplifier and terminals:
- ESP GPIO26 --> I2S Amp LRC
- ESP GPIO27 --> I2S Amp BCLK
- ESP GPIO25 --> I2S Amp DIN
- I2S Amp + and - --> Speaker 8 Ohm
- ESP GPIO33 (internal pullup) --> Doorbell button
- ESP GPIO32 --> series resistor --> Doorbell LED (see [Doorbell LED](#doorbell-led))
- 5V and GND from screw terminal to I2S Amp and ESP
- Ground also to the two screw terminals for the LED and the button (J1, 4 and 6)

<img src="./schematics/no_sd_card/schematics.svg" alt="Schematic of the doorbell without SD card, with the parts inside and outside the case"/>


### 5V power supply

| Unit price | Quantity | Partname | Example | Notes |
| ---------- | -------- | -------- | ------- | ----- |
| 1 USD | 2 | 2 pin screw terminal | <a href="https://de.aliexpress.com/item/1005006642865467.html">AliExpress</a> | 5mm pitch |
| 2 USD | 1 | 5V power supply module, 230V AC input, 5V 700 mA | <a href="https://de.aliexpress.com/item/1005005809977688.html">AliExpress</a> | Open board, 23.5 × 15.2 mm. Select the 5V 700 mA variant: 700 mA (3 W) in total for both USB-C sockets and the screw terminal. The 1000 mA variant has the same board size. Alternatives: see below the table |
| | 1 | Fuse 0.5 A, 250 V AC, slow blow | | **Required**, see [Fuse and varistor](#fuse-and-varistor). With holder or wire leads |
| | 1 | Varistor 10D561K | | **Required**, see [Fuse and varistor](#fuse-and-varistor) |
| 1 USD per set | 6 | Countersunk screw M3 × 5 mm | | DIN 965 or ISO 7046, head diameter up to 5.8 mm. For the side wall, flush |
| 1 USD | 2 | USB-C socket on a small board | <a href="https://de.aliexpress.com/item/1005005776162012.html">AliExpress</a> | Each socket needs 56 kOhm from CC1 and from CC2 to 5V. If the board does not have them, add them: without them [a device cannot detect the supply](https://community.infineon.com/t5/Knowledge-Base-Articles/Termination-Resistors-Required-for-the-USB-Type-C-Connector/ta-p/253544) through a USB-C to USB-C cable |

**Another 5V module** must have:

- 230V AC input, 5V DC output with at least 700 mA, or less if you connect less
- an isolated output and a safety approval, for example EN 62368-1 or EN 61558-2-16
- a size of up to about 34 × 20 × 15 mm, so that the fuse, the varistor and the wires still fit next to it

An encapsulated module is safer than the open board, because it has no bare mains parts except its pins. The Hi-Link HLK-PM01 (5V, 3 W, 34 × 20 × 15 mm) has this size. The Mean Well [IRM-03-5](https://www.lcsc.com/product-detail/C6969425.html) and the Recom [RAC03E-05SK/277](https://recom-power.com/pdf/Powerline_AC-DC/RAC03E-K_277.pdf) are a little larger (37 × 24 × 15 mm) and deliver only 600 mA: check the space before you buy one.

<img src="./schematics/power_supply/schematics.svg" alt="Schematic of the 5V power supply, with the parts inside and outside the case"/>


## Usage

- Flash the ESP32 once through its USB socket, before you connect the 5V supply. Later updates work over Wi-Fi
- Mount the doorbell on the DIN rail, see [Assembly](#assembly), and connect it
- Adopt the device in Home Assistant via ESPHome and adapt it to your needs (see examples below)

Before flashing, copy [`esphome_src/secrets.yaml.example`](./esphome_src/secrets.yaml.example) to `[homeassistant]/config/esphome/secrets.yaml` and fill in your own values. It holds `wifi_ssid` / `wifi_password` plus a per-variant API key, OTA password and fallback-hotspot password (`doorbell_*`, `doorbell_sd_card_*`, `doorbell_streaming_*`) - you only need the keys for the variant(s) you build. `secrets.yaml` is git-ignored.


### MP3 doorbell

This most simple doorbell uses a built-in sound file as ringtone. It's robust and has low latency as the doorbell functionality works independently of Home Assistant. However, it also exposes entities for optional further automation.

This requires the box without SD card (ESP doorbell II).

Features:
- Fully functional standalone doorbell.
- Simple and robust
- Configurable volume via Home Assistant GUI.
- Exposes trigger for use in custom automations in home assistant
- Test buttons and diagnostics available in Home Assistant.

Find the sourcecode here: `./esphome_src/doorbell-sound.yaml`

Note that you might need to transcode your MP3 ringtone to WAV format to not require on-the-fly decoding. You can use ffmpeg for this. As the file is included in the image, use mono and very low bitrate, e.g. `ffmpeg -i doorbell.mp3 -ar 22050 -ac 1 -b:a 16000 doorbell.wav`. Place the result at `./esphome_src/doorbell_packages/doorbell.wav`.

The device configs are split into small packages under `./esphome_src/doorbell_packages/`: `device_basics.yaml` holds the shared hardware/system config, and each device file pulls in exactly one audio package (`i2s_player.yaml`, `df_player.yaml` or `i2s_player_streaming_arduino.yaml`).


### MP3 doorbell with SD card ringtones

This more advanced doorbell allows the user to provide their own ringtones via SD card. It's also robust and has low latency as the doorbell functionality works independently of Home Assistant. However, it also exposes entities for optional further automation and allows to remote control the doorbell's audio player.

This requires the box with SD card (ESP doorbell I).

Features:
- Fully functional standalone doorbell.
- Configurable volume and sound via Home Assistant GUI.
- Exposes further entities for use in custom automations as generic SD card MP3 player
- Test buttons and diagnostics available in Home Assistant.
- DF player API provided to HA for even more flexible use in automations
- Watchdog to reset the DF Player if it hangs during playback.

Find the sourcecode here: `./esphome_src/doorbell-sound-sd-card.yaml`

Note: 
- DF player only supports certain SD cards and requires it to be formatted in the right file system. See DF player documentation for details. 
- DF player plays the MP3 files on the SD card by the order of the FAT entry. Advising the player to play file #3 plays the third file that was written to the sd card - no matter of its filename or folder location.
- Most of the DF players I bought have robustness issues as I saw them not responding every couple of months - pretty bad for a doorbell. Ejecting and reinserting the SD card seem to always fix the issue. 


### MP3 doorbell with streaming audio ringtones

This most flexible doorbell streams an audio file from a network source or the internet. Due to this, it is not as reliable and fast as the standalone variants as it requires a working network connection as well as ad-hoc download and decoding of the file. This variant also exposes several entities for optional further automation and allows to remote control the doorbell's audio player.

This requires the box without SD card (ESP doorbell II).

Features:
- Most flexible due to full audio streaming capability
- Can play network and internet sources or even web radio
- Configurable volume and sound via Home Assistant GUI.
- Exposes further entities for use in custom automations
- Test buttons and diagnostics available in Home Assistant.

Find the sourcecode here: `./esphome_src/doorbell-sound-streaming-audio.yaml`


### Doorbell with camera snapshot and AI push notification

This example illustrates how to use the doorbell to trigger further actions via automations.
This could be as simple as switching the light on at the door in the dark. 
A more advanced usecase is shown here, which takes a snapshot of the visitor and interprets it via Gemini integration in order to send you a push notification.

For this, add and set up the Gemini integration in home assistant.

Using the following prompt you can interpret a camera image:
```
Very briefly describe what you see in the brick semi-circle area in front of my frontdoor in this image that was taken when the doorbell was rung.
Your message needs to be very short to fit in a phone notification and must not be longer than a single sentence. 
Don't describe stationary objects or buildings or vehicles in driveway. 
If you cannot identify people for sure, then tell me so. 
Otherwise tell me whether it seems to be visitors such as kids or a family or if it is a handcraftsman, a postman or a delivery man.  
Please don't describe their clothing. 
Please tell me if there is no one but there is a parcel or other item that they left at the door.
```

Example automation that uses this prompt and embeds it into a fully automated flow triggered when the doorbell is rung:
```yaml
triggers:
- trigger: state
  entity_id:
    - event.doorbell_sound_doorbell_button
  attribute: event_type
  to: ring
conditions: []
actions:
- metadata: {}
  data: {}
  target:
    entity_id: camera.camera_frontdoor
  action: camera.turn_on
- data:
    filename: '{{ snapshot_create_file_path }}'
  enabled: true
  target:
    entity_id: camera.camera_frontdoor
  action: camera.snapshot
- metadata: {}
  data:
    notify_devices:
    - YOURDEVICEID
    notify_home_or_away: Both
    data_notification_icon: mdi:doorbell
    notify_title: Doorbell {{ time }}
    notify_message: Please wait for Gemini to interpret the image
    data_visibility: public
    data_ios_interruption_level: time-sensitive
    data_tag: '{{this.context.id}}'
    data_camera: '{{ snapshot_access_file_path }}'
  action: script.notify_devices
- parallel:
  - choose: []
    default:
    - entity_id: camera.camera_frontdoor
      data:
        filename: /media/frontdoor_camera/archive/motion_{{now().strftime("%Y%m%d-%H%M%S")}}.jpg
      enabled: true
      action: camera.snapshot
    - entity_id: camera.camera_frontdoor
      data:
        filename: /media/frontdoor_camera/last_motion.jpg
      action: camera.snapshot
  - choose: []
    default:
    - data:
        prompt: "YOUR PROMPT HERE"
        filenames: '{{ snapshot_create_file_path }}'
      response_variable: generated_content
      action: google_generative_ai_conversation.generate_content
    - metadata: {}
      data:
        notify_devices:
        - YOURDEVICEID
        notify_home_or_away: Both
        data_notification_icon: mdi:doorbell
        notify_title: Doorbell {{ time }}
        notify_message: '{{ generated_content.text }}'
        data_visibility: public
        data_ios_interruption_level: time-sensitive
        notify_tts_in_car: true
        data_tag: '{{this.context.id}}'
        data_camera: '{{ snapshot_access_file_path }}'
      action: script.notify_devices
variables:
  generated_content: undefined
  camera: camera.camera_frontdoor
  camera_name: '{{ states[camera].name }}'
  time: '{{ now().strftime("%H:%M") }}'
  date: '{{ now().strftime("%Y-%m-%d") }}'
  snapshot_create_file_path: /config/www/tmp/snapshot_{{ states[camera].object_id}}.jpg
  snapshot_access_file_path: '{{ snapshot_create_file_path | replace(''/config/www'',''/local'')}}'
mode: parallel
max: 10
```
Note that this uses helper scripts, not shown here, to create and update push notifications on mobile devices


### Home Reminder

As the doorbell provides an API with full control of the DF player, you can use this to play sounds on certain triggers via automations.
An example would be, to play a sound to not forget to switch off the lights when leaving home (e.g. when your front door contact is triggered).

For this, you can add to your SD card suitable sound effects or even prepare TTS output in MP3s (there are free tools on the internet to create such MP3s for predefined text input via TTS services).

```yaml
triggers:
  - trigger: state
    entity_id:
      - binary_sensor.doorstate_frontdoor_contact
    from: 'off'
    to: 'on'
    for:
      seconds: 5
    id: start
conditions: []
actions:
  - action: esphome.doorbell_sound_dfplayer_play
    data:
      file: 46
mode: single
```

## Acknowledgements
- [Home Assistant](https://www.home-assistant.io/)
- [ESPHome](https://esphome.io/)


## Development

Contributions are welcome.  
The STL files, part pictures and renderings are exported from the Fusion designs with my [AutoExporter](https://github.com/Smengerl/fusion-exporter), see `CLAUDE.md`. The schematics are drawn by `schematics/draw_schematics.py`.  
See `CONTRIBUTING.md` for details and follow the `CODE_OF_CONDUCT.md` when contributing.

## License

This project is licensed under the Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0) — see `LICENSE.txt` for details or visit http://creativecommons.org/licenses/by-sa/4.0/

## Authors

- Simon Gerlach <https://github.com/Smengerl>

---

If something in this README is missing or unclear, please open an issue in the repository so the instructions can be improved.
