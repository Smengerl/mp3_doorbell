# MP3 doorbell for Home Assistant

[![3D Printing](https://img.shields.io/badge/3D_printing-STL-green)](#)
[![ESPhome](https://img.shields.io/badge/homeassistant-ESPhome-green)](#)
[![License](https://img.shields.io/badge/license-CC%20BY--SA%204.0-blue)](http://creativecommons.org/licenses/by-sa/4.0/)

<p align="center">
  <img src="./print/doorbell/rendering/rendering_doorbell_case.png" alt="DIN rail doorbell case" height="320">
  <img src="./print/power_supply/rendering/rendering_power_supply.png" alt="Optional DIN rail power supply" height="320">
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
- **Low-cost hardware**: Build the doorbell for approximately $10.
- **Optional power supply**: Separate 5V power supply with dual USB-C ports for usage with other DIN rail parts.
- **Example automations**: Includes example code for triggering actions when the door is rung, like camera snapshots.

| Module | Rendering |
| ---------------------------- | --------------------------------------------------------------------|
| Doorbell DIN rail case | <img src="./print/doorbell/rendering/rendering_doorbell_case.png" height=300px /> | 
| Doorbell DIN rail case (no SD card version) | <img src="./print/doorbell/rendering/rendering_doorbell_case_no_sd.png" height=300px /> |
| Optional 5V power supply including double USB power out | <img src="./print/power_supply/rendering/rendering_power_supply.png" height=300px /> |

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

The housing is the only mechanical part required for this project. It consists of a base and a side wall connected via screws. The case is designed to fit on a DIN rail and is secured with a hook.

There is a housing variant with SD card slot and one without which require slightly different electronics.

If you choose to build the optional 5V power supply, the same side wall and hook is used as for the doorbell case.

If you have the capabilities to print in multiple colors, you can optionally print labels for the screw connectors and the top of the case.


### 3D-Printed Parts


Shared for all models:
| Filename                     | Thumbnail                                    | Required |
| ---------------------------- | -------------------------------------------- | -------- |
| `./print/shared_parts/Sidewall.stl`       | <img src="./print/shared_parts/rendering/Sidewall.png" /> | 1        |
| `./print/shared_parts/hook.stl`           | <img src="./print/shared_parts/rendering/hook.png" />     | 1        |


ESP doorbell
| Filename                     | Thumbnail                                         | Required |
| ---------------------------- | ------------------------------------------------- | -------- |
| `./print/doorbell/case.stl`           | <img src="./print/doorbell/rendering/case.png" />          | SD card version |
| `./print/doorbell/case_no_sd.stl`     | <img src="./print/doorbell/rendering/case_no_sd.png" />    | No SD card version |
| `./print/doorbell/Label.stl`          | <img src="./print/doorbell/rendering/Label.png" />         | optional |
| `./print/doorbell/Label_Top.stl`      | <img src="./print/doorbell/rendering/Label_Top.png" />     | optional |
| `./print/doorbell/Label_Bottom.stl`   | <img src="./print/doorbell/rendering/Label_Bottom.png" />  | optional |


5V power supply:
| Filename                                | Thumbnail                                                      | Required |
| --------------------------------------- | -------------------------------------------------------------- | -------- |
| `./print/power_supply/power_supply.stl`              | <img src="./print/power_supply/rendering/power_supply.png" />               | 1        |
| `./print/power_supply/power_supply_label_main.stl`   | <img src="./print/power_supply/rendering/power_supply_label_main.png" />    | optional |
| `./print/power_supply/power_supply_label_top.stl`    | <img src="./print/power_supply/rendering/power_supply_label_top.png" />     | optional |
| `./print/power_supply/power_supply_label_bottom.stl` | <img src="./print/power_supply/rendering/power_supply_label_bottom.png" />  | optional |


Printer settings:
- Material: PETG or PLA.
- Orientation: Print parts as shown in the thumbnails.
- Supports: Not required unless for the ESP mounting tips (use paint-on supports in your slicer).
- Rafts/Brims: Not required.

### Print time and material

**Slicer settings:** Bambu Studio, printer Bambu Lab H2D 0.4 mm nozzle, process *0.20mm Standard @BBL H2D* (2 walls, 5 top / 3 bottom layers), textured PEI plate, one part per plate. PETG, 15 % grid infill, no supports.

The STL files are already turned into print orientation: load them as they are (the picture shows each part on the bed). Times and weights are slicer estimates, not measured prints.

**Slice all labels with *Wall generator: Arachne*.** The strokes of the raised text are thinner than one line of a 0.4 mm nozzle. With *Classic*, the default of the Bambu Studio profile *0.20mm Standard* for the H2D, most of the text is missing on `Label.stl`, `power_supply_label_main.stl` and `power_supply_label_top.stl`. Time and weight stay practically the same. Checked in the slicer, not test printed.

**Doorbell, SD card version**

| Part | On the print bed | Qty | Orientation | Time each | Weight each |
| ---- | ---------------- | --- | ----------- | --------- | ----------- |
| `case.stl` | <img src="print/doorbell/rendering/case.png" width="200"/> | 1 | as loaded | 1 h 30 min | 27 g |
| `Sidewall.stl` | <img src="print/shared_parts/rendering/Sidewall.png" width="200"/> | 1 | as loaded | 14 min | 5.5 g |
| `hook.stl` | <img src="print/shared_parts/rendering/hook.png" width="200"/> | 1 | as loaded | 10 min | 1.1 g |
| **Total** | | | | **1 h 55 min** | **34 g** |

**Doorbell without SD card (instead of case)**

| Part | On the print bed | Qty | Orientation | Time each | Weight each |
| ---- | ---------------- | --- | ----------- | --------- | ----------- |
| `case_no_sd.stl` | <img src="print/doorbell/rendering/case_no_sd.png" width="200"/> | 1 | as loaded | 1 h 27 min | 27 g |

**Doorbell labels, optional**

| Part | On the print bed | Qty | Orientation | Time each | Weight each |
| ---- | ---------------- | --- | ----------- | --------- | ----------- |
| `Label.stl` | <img src="print/doorbell/rendering/Label.png" width="200"/> | 1 | as loaded | 8 min | 1.3 g |
| `Label_Top.stl` | <img src="print/doorbell/rendering/Label_Top.png" width="200"/> | 1 | as loaded | 8 min | 0.7 g |
| `Label_Bottom.stl` | <img src="print/doorbell/rendering/Label_Bottom.png" width="200"/> | 1 | as loaded | 8 min | 0.8 g |

**5V power supply**

| Part | On the print bed | Qty | Orientation | Time each | Weight each |
| ---- | ---------------- | --- | ----------- | --------- | ----------- |
| `power_supply.stl` | <img src="print/power_supply/rendering/power_supply.png" width="200"/> | 1 | as loaded | 55 min | 19 g |
| `Sidewall.stl` | <img src="print/shared_parts/rendering/Sidewall.png" width="200"/> | 1 | as loaded | 14 min | 5.5 g |
| `hook.stl` | <img src="print/shared_parts/rendering/hook.png" width="200"/> | 1 | as loaded | 10 min | 1.1 g |
| **Total** | | | | **1 h 19 min** | **26 g** |

**Power supply labels, optional**

| Part | On the print bed | Qty | Orientation | Time each | Weight each |
| ---- | ---------------- | --- | ----------- | --------- | ----------- |
| `power_supply_label_main.stl` | <img src="print/power_supply/rendering/power_supply_label_main.png" width="200"/> | 1 | as loaded | 7 min | 0.6 g |
| `power_supply_label_top.stl` | <img src="print/power_supply/rendering/power_supply_label_top.png" width="200"/> | 1 | as loaded | 7 min | 0.4 g |
| `power_supply_label_bottom.stl` | <img src="print/power_supply/rendering/power_supply_label_bottom.png" width="200"/> | 1 | as loaded | 7 min | 0.4 g |

### Assembly

You need six countersunk screws M3 × 5 mm per case (DIN 965 or ISO 7046, head diameter up to 5.8 mm). They sit flush in the side wall, so the cases can stand side by side on the DIN rail without a gap. Do not use longer ones: next to the SD card slot the screw ends at the chamber of the DF Player.

1. Put the electronics into the case:
   - ESP32: onto the four pins, USB socket towards the opening in the front.
   - Screw terminals: into the shafts at both ends, screws towards the round holes, wire openings towards the slots.
   - SD card version: DF Player into the chamber behind the card slot.
   - Version without SD card: MAX98357A into the frame on the floor, onto the two pins.
   - Power supply: the two USB-C sockets into the pockets in the front, the 5V module into the free space behind, its two AC pads towards the 230V screw terminal. Leave room for the [fuse and the varistor](#fuse-and-varistor).
2. Do the wiring, see [Electronics](#electronics). For the power supply this includes the [fuse and the varistor](#fuse-and-varistor) on the 230V side. Test the doorbell with 5V before you close it.
3. Secure all electronic components with hot glue.
4. Attach the side wall to the case using the six screws. They cut their thread into the plastic: tighten them by hand only, until the heads are flush.
5. Push the labels into their pockets, if you use them.
6. Mount the closed case on the DIN rail (35 × 7.5 mm), with the hook channel at the top:
   - Tilt the top of the case towards you and hook the fixed nose at the bottom behind the lower edge of the rail.
   - Swing the top towards the rail until the case snaps in.
   - Push the hook from above into its channel until it stops at the rail. To remove the case, pull the hook out first.

| Doorbell with SD card | Doorbell without SD card | 5V power supply |
| :---: | :---: | :---: |
| <img src="./print/doorbell/rendering/doorbell_open.png" width="280" alt="Doorbell with ESP32, DF Player and screw terminals"> | <img src="./print/doorbell/rendering/doorbell_no_sd_open.png" width="280" alt="Doorbell with ESP32, MAX98357A and screw terminals"> | <img src="./print/power_supply/rendering/power_supply_open.png" width="280" alt="Power supply with 5V module, USB-C sockets and screw terminals"> |
| <img src="./print/doorbell/doorbell_assembly.gif" width="280" alt="Assembly animation of the doorbell with SD card"> | <img src="./print/doorbell/doorbell_no_sd_assembly.gif" width="280" alt="Assembly animation of the doorbell without SD card"> | <img src="./print/power_supply/power_supply_assembly.gif" width="280" alt="Assembly animation of the 5V power supply"> |

The pictures and animations show simplified parts without wires and hot glue. The labels are optional.

#### Fuse and varistor

> [!WARNING]
> **The power supply is not complete with the parts in the model and in the schematics: a fuse and a varistor on the 230V side are missing.** The 5V module is an open board with bare 230V solder pads. Add both parts before you connect it to the mains:
>
> | Part | Where | Why |
> | --- | --- | --- |
> | Fuse 0.5 A, 250 V AC, slow blow | in the live wire (L), in front of the module | disconnects a defective module. Can only be left out if your module has its own fuse: check its data sheet or the board |
> | Varistor 10D561K | between L and N, behind the fuse | protects the module against voltage peaks from the mains, for example from lightning or switching |
>
> 230V mains voltage is life-threatening. Never connect the power supply to the mains while the case is open, and leave the mains connection to a qualified electrician.

Also required for connecting it:

- **Circuit breaker:** the power supply is connected behind a circuit breaker, for example on the same DIN rail. The breaker protects the wires of the installation. It does not replace the fuse: a B16 breaker carries 16 A all the time, the module needs far less than 0.1 A. A defective module can get very hot without tripping it. It does not replace the varistor either.
- Keep the mains wires and the 5V wires apart inside the case and insulate all mains solder joints.

The values for fuse and varistor come from the [data sheet of the Hi-Link PM series](https://static.chipdip.ru/lib/919/DOC012919592.pdf), which calls both the basic protection circuit. If the data sheet of your module gives other values, use those. The schematics are corrected in [issue 7](https://github.com/Smengerl/mp3_doorbell/issues/7).


## Electronics

If you want the user to be able to change the doorbell sound at runtime without recompiling, please build the variant with SD card (ESP doorbell I), otherwise build the simpler variant (ESP doorbell II). Further below I will show how the variant without SD card can be modified to use streamed doorbell sound.

All external connection are done via the screw connectors:
- Power supply is 5V DC and can be optionally build using the parts described herein (Be cautious, this is dangerous mains voltage! Print this enclosure in PETG, not PLA, which softens with heat.). If you want to be on the safe side, buy a suitable standard DIN rail power supply from the shelf. Do not use your old fashioned bell transformer as this is AC!
- Can be connected directly to a single 8 Ohm speaker for output. No further amp required, also no resistors for volume regulation as output volume is controlled via SW.
- The bell button is a simple closing contact to ground with internal pullup.
- Optionally, one LED can be attached to GPIO32, e.g. to light up the bell button at night. See [Doorbell LED](#doorbell-led) for the resistor it needs.

### Doorbell LED

GPIO32 delivers 3.3V and only a small current. Never connect an LED without a series resistor.

| What you connect | How |
| --- | --- |
| One plain LED | GPIO32 --> 330 Ohm --> LED --> GND. A red, yellow or green LED (about 2V) then draws about 4 mA. White and blue LEDs need about 3V and stay dim on 3.3V: use the transistor |
| Several LEDs, or a button with 5V lighting (resistor built in) | 5V --> LED (each plain LED with its own 330 Ohm) --> collector of an NPN transistor, for example BC337. Emitter to GND, GPIO32 --> 1 kOhm --> base |

With the transistor the LED is connected to 5V instead of ground. The firmware stays the same. The schematics below do not show the resistor and the transistor yet, see [issue 6](https://github.com/Smengerl/mp3_doorbell/issues/6).


### ESP doorbell I (SD card support)

| Unit price | Quantity | Partname | Example | Notes |
| ---------- | -------- | -------- | ------- | ----- |
| 5 USD | 1 | ESP32 Dev Module | <a href="https://de.aliexpress.com/item/1005006336964908.html">AliExpress</a> | Case designed for WROOM USB-C type |
| 2 USD | 1 | DF Player mini | <a href="https://de.aliexpress.com/item/1005006263283726.html">AliExpress</a> |  |
| 1 USD | 2 | 6 pin screw terminal | <a href="https://de.aliexpress.com/item/1005006642865467.html">AliExpress</a> | 5mm pitch |
| 1 USD | 6 | Countersunk screw M3 × 5 mm | | DIN 965 or ISO 7046, head diameter up to 5.8 mm. For the side wall, flush |
| 3 USD | 1 | micro SD card | | Required to provide MP3 files. Check DF player specs to pick the right card, e.g. max capacity |
| use your home installation | 1 | 8 Ohm Speaker | dismantle this one from <a href="https://de.aliexpress.com/item/33042023659.html?spm=a2g0o.order_list.order_list_main.478.499c5c5f3pOQDE&gatewayAdapt=glo2deu">AliExpress</a> | |
| use your home installation | 1 | Doorbell button | <a href="https://de.aliexpress.com/item/1005004920346156.html">AliExpress</a> | consider using a button with 5V LED lighting, it needs a [transistor](#doorbell-led) |

ESP doorbell I (SD card/DF player):
Make sure to establish the following connections within the housing between ESP, DF Player and terminals:
- ESP GPIO26 TX (Pin 15) --> DF Player RX (Pin 2)
- ESP GPIO27 RX (Pin 16) --> DF Player TX (Pin 3)
- DF Player Spk1+Spk2 --> Speaker 8 Ohm
- ESP GPIO33 (internal pullup) --> Doorbell button
- ESP GPIO32 --> series resistor --> Doorbell LED (see [Doorbell LED](#doorbell-led))
- 5V and GND from screw terminal to DF player and ESP
- Consider connecting ground to two more screw terminals to be used for the LED and the button

<img src="./schematics/sd_card/schematics.jpg" alt="schematics"/>




### ESP doorbell II (No SD card: built-in ringtone or streaming audio):

| Unit price | Quantity | Partname | Example | Notes |
| ---------- | -------- | -------- | ------- | ----- |
| 5 USD | 1 | ESP32 Dev Module | <a href="https://de.aliexpress.com/item/1005006336964908.html">AliExpress</a> | Case designed for WROOM USB-C type |
| 1 USD | 6 | Countersunk screw M3 × 5 mm | | DIN 965 or ISO 7046, head diameter up to 5.8 mm. For the side wall, flush |
| 1 USD | 1 | MAX98357A I2S Amplifier | <a href="https://de.aliexpress.com/item/1005008814235354.html">AliExpress</a> | |
| 1 USD | 2 | 6 pin screw terminal | <a href="https://de.aliexpress.com/item/1005006642865467.html">AliExpress</a> | 5mm pitch |
| use your home installation | 1 | 8 Ohm Speaker | dismantle this one from <a href="https://de.aliexpress.com/item/33042023659.html?spm=a2g0o.order_list.order_list_main.478.499c5c5f3pOQDE&gatewayAdapt=glo2deu">AliExpress</a> | |
| use your home installation | 1 | Doorbell button | <a href="https://de.aliexpress.com/item/1005004920346156.html">AliExpress</a> | consider using a button with 5V LED lighting, it needs a [transistor](#doorbell-led) |

Make sure to establish the following connections within the housing between ESP, I2S amplifier and terminals:
- GPIO26 --> I2S Amp LRCLK 
- GPIO27 --> I2S Amp BCLK 
- GPIO25 --> I2S Amp DATA 
- I2S Amp Spk1+Spk2 --> Speaker 8 Ohm
- ESP GPIO33 (internal pullup) --> Doorbell button
- ESP GPIO32 --> series resistor --> Doorbell LED (see [Doorbell LED](#doorbell-led))
- 5V and GND from screw terminal to I2S Amp and ESP
- Consider connecting ground to two more screw terminals to be used for the LED and the button

<img src="./schematics/no_sd_card/schematics.jpg" alt="schematics"/>


### 5V power supply:
| Unit price | Quantity | Partname | Example | Notes |
| ---------- | -------- | -------- | ------- | ----- |
| 1 USD | 2 | 2 pin screw terminal | <a href="https://de.aliexpress.com/item/1005006642865467.html">AliExpress</a> | 5mm pitch |
| 2 USD | 1 | 5V power supply module, 230V AC input, 5V 700 mA | <a href="https://de.aliexpress.com/item/1005005809977688.html">AliExpress</a> | Open board, 23.5 × 15.2 mm. Select the 5V 700 mA variant: 700 mA (3 W) in total for both USB-C sockets and the screw terminal. The 1000 mA variant has the same board size. The case also has room for an encapsulated module of up to 34 × 20 × 15 mm, for example Hi-Link HLK-PM01 |
| | 1 | Fuse 0.5 A, 250 V AC, slow blow | | **Required**, see [Fuse and varistor](#fuse-and-varistor). With holder or wire leads |
| | 1 | Varistor 10D561K | | **Required**, see [Fuse and varistor](#fuse-and-varistor) |
| 1 USD | 6 | Countersunk screw M3 × 5 mm | | DIN 965 or ISO 7046, head diameter up to 5.8 mm. For the side wall, flush |
| 1 USD | 2 | USB connector | <a href="https://de.aliexpress.com/item/1005005776162012.html">AliExpress</a> |  |





## Usage

- Click onto the DIN rail and secure via the hook
- Once powered on, adopt the device via ESP home
- Adapt it to your usage scenarios via home assistant (see examples below)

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
- home assistant 
- ESP home



## Development

Contributions are welcome.  
The STL files, part pictures and renderings are exported from the Fusion designs with my [AutoExporter](https://github.com/Smengerl/fusion-exporter), see `CLAUDE.md`.  
See `CONTRIBUTING.md` for details and follow the `CODE_OF_CONDUCT.md` when contributing.

## License

This project is licensed under the Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0) — see `LICENSE.txt` for details or visit http://creativecommons.org/licenses/by-sa/4.0/

## Authors

- Simon Gerlach <https://github.com/Smengerl>

---

If something in this README is missing or unclear, please open an issue in the repository so the instructions can be improved.
