# MP3 doorbell for Home Assistant

## Where the files come from

| Files | Source |
| ----- | ------ |
| `print/doorbell`: `case`, `case_no_sd`, `Label`, `Label_Top`, `Label_Bottom` (STL and picture) and the renderings | Fusion design `DIN_Rail_Mount_ESP_SD`, [AutoExporter](#exporting-the-print-files) |
| `print/power_supply`: all STL files, pictures and renderings | Fusion design `DIN_Rail_Mount_USB`, AutoExporter |
| `print/shared_parts`: `Sidewall`, `hook` | Fusion design `DIN_Rail_Mount_USB`, AutoExporter |
| `print/doorbell/doorbell.f3z`, `print/power_supply/power_supply.f3d` | Fusion archives, exported by hand. They are older than the current designs: renew them after a change |
| `schematics` | Fritzing |

## Exporting the print files

The files are generated with the [AutoExporter](https://github.com/Smengerl/fusion-exporter), expected next to this
repository. Never edit them by hand. **Whenever something changes in Fusion that shows in a part or a picture, export again.**

The designs also contain older named views (`Deckel`, `Label`, `Rendering`) and the parts belong to three folders. So export
to a temporary folder and copy. Run from the root of this repository, each time with the named design open and active:

```bash
T=$(mktemp -d)
../fusion-exporter/fusion_export.py --doc DIN_Rail_Mount_USB export --out $T/usb --no-zsb --no-full \
    --width 800 --height 600 --visual shaded_edges --render-width 760 --render-height 760
for p in Sidewall hook; do
    cp $T/usb/stl/$p.stl print/shared_parts/; cp $T/usb/png/$p.png print/shared_parts/rendering/; done
cp $T/usb/stl/power_supply*.stl print/power_supply/
cp $T/usb/png/power_supply*.png $T/usb/rendering/*power_supply*.png print/power_supply/rendering/
```

```bash
T=$(mktemp -d)
../fusion-exporter/fusion_export.py --doc DIN_Rail_Mount_ESP_SD export --out $T/esp --no-zsb --no-full \
    --width 800 --height 600 --visual shaded_edges --render-width 760 --render-height 760
cp $T/esp/stl/{case,case_no_sd,Label,Label_Top,Label_Bottom}.stl print/doorbell/
cp $T/esp/png/{case,case_no_sd,Label,Label_Top,Label_Bottom}.png $T/esp/rendering/*doorbell*.png print/doorbell/rendering/
```

`without_print_face` must be empty in both cases. The renderings take a few minutes.

### Settings in the Fusion designs

- `DIN_Rail_Mount_ESP_SD` links `DIN_Rail_Mount_USB` for the side wall. After saving the power supply, update the link and hide
  everything but `Sidewall` in it.
- `case` = `case_base` + `Variant_SD`, `case_no_sd` = `case_base` + `Variant_noSD`. Change the three source parts. They are
  excluded from print.
- `hook` is a solid rebuilt from the old mesh with the same corner points. The mesh is still in the designs, hidden. `_hook` in
  the doorbell design is a copy for the pictures: change both.
- Excluded from print: everything with a leading `_`.
- The electronics are simplified. From data: ESP32 board 28.2 x 51.8 mm, DF Player 20.5 x 20.5 mm, MAX98357A 19.4 x 17.8 mm, 5V module
  34 x 20 mm. Assumed: height of the 5V module (15 mm), screw terminals (7.6 x 10 mm, 5 mm pitch), USB-C boards
  (12 x 14.6 mm), heights and small components.
- The ESP32 sits 1.1 mm in front of the end of its four posts, so that its USB socket is in the middle of the opening.
- The screw hole next to the SD card slot (`Schraubloch_durch`) is 4 mm deep and ends in the chamber of the DF Player.
- The outer holes of `Label_Top` and `Label_Bottom` are open to the edge on purpose: a closed wall would be only 0.2 mm, and
  the pocket in the case leaves no room for a longer label.
- Material `PETG` for all printed parts. A new material also resets the colour.
- Named views: `rendering_doorbell_case`, `rendering_doorbell_case_no_sd`, `doorbell_open`, `doorbell_no_sd_open` and
  `rendering_power_supply`, `power_supply_open`.

### After the export

- Look at the pictures, then check `git diff --stat`. A pale slanted veil over a picture is a Fusion display error:
  close the design without saving, open it again and repeat.
- An STL can differ only in the order of its triangles: that is not a change.
- If an STL changed, slice it again and update weight and print time in `readme.md`.
- The designs are kept read-only (limit of 10 editable documents). If you unlock one for a change, save and lock it again.
