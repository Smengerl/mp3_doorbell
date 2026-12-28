# MP3 doorbell for Home Assistant

## Where the files come from

| Files | Source |
| ----- | ------ |
| `print/doorbell`: `case`, `case_no_sd`, `Label`, `Label_Top`, `Label_Bottom` (STL and picture) and the renderings | Fusion design `DIN_Rail_Mount_ESP_SD`, [AutoExporter](#exporting-the-print-files) |
| `print/power_supply`: all STL files, pictures and renderings | Fusion design `DIN_Rail_Mount_USB`, AutoExporter |
| `print/shared_parts`: `Sidewall`, `hook` | Fusion design `DIN_Rail_Mount_USB`, AutoExporter |
| `print/doorbell/doorbell_assembly.gif`, `doorbell_no_sd_assembly.gif` | Fusion design `DIN_Rail_Mount_ESP_SD`, storyboards `Montage_SD` and `Montage_no_SD`, [video](#assembly-animations) |
| `print/power_supply/power_supply_assembly.gif` | Fusion design `DIN_Rail_Mount_USB`, storyboard `Montage`, [video](#assembly-animations) |
| `print/doorbell/doorbell.f3z`, `print/power_supply/power_supply.f3d` | Fusion archives of the two designs, [by hand](#fusion-archives). Renew them after a change |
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
  everything but `Sidewall` in it. A new part also has to be hidden in each named view.
- `case` = `case_base` + `Variant_SD`, `case_no_sd` = `case_base` + `Variant_noSD`. Change the three source parts. They are
  excluded from print.
- `hook` is a solid rebuilt from the old mesh with the same corner points. The mesh is still in the designs, hidden. `_hook` in
  the doorbell design is a copy for the pictures: change both.
- Excluded from print: everything with a leading `_`.
- Fuse and varistor of the power supply are not in the model. The warning about them belongs in `readme.md`, not in the model.
- The electronics are simplified. From data: ESP32 board 28.2 x 51.8 mm, DF Player 20.5 x 20.5 mm, MAX98357A 19.4 x 17.8 mm, board of
  the 5V module 23.5 x 15.2 mm. Assumed: size and height of the parts on the 5V module (after photos of the shop), screw terminals (7.6 x 10 mm, 5 mm pitch), USB-C boards
  (12 x 14.6 mm), heights and small components.
- The ESP32 sits 1.1 mm in front of the end of its four posts, so that its USB socket is in the middle of the opening.
- The screw hole next to the SD card slot (`Schraubloch_durch`) is 4 mm deep and ends in the chamber of the DF Player.
- Six countersunk screws M3x5 hold the side wall. The countersink is split: `Senkung_Deckplatte` in `Sidewall` (6 mm at the surface)
  and `Senkung_Dom` in `power_supply` and `case_base` (5 mm). The screws must stay flush, the cases stand side by side on the rail.
- `_DIN rail TS35` (35 x 7.5 x 1 mm) is only for the pictures. Two slider joints in both designs: `Sicherungsstift gleitet` (hook,
  -32 to 0 mm) and `Hutschiene gleitet` (rail, -20 to 20 mm). Set them back to 0 before saving.
- At 0 the hook touches the web of the rail, 1.7 mm before its own stop in the case.
- Installed position: up is the -X direction, the hook is at the top and the fixed nose at the bottom.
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

## Assembly animations

The three GIFs (18 s, 800 x 600) are storyboards of the designs, published as a video and converted. They follow the assembly
steps in the README: if a step changes there, change the storyboards too.

1. Open the design, switch to the workspace *Animation* and activate the storyboard (see the table at the top).
2. Switch view recording **on** (*View*), otherwise the video ignores the camera moves. While it is on, do not zoom, pan or
   orbit: each move is recorded.
3. *Publish > Publish Video*: current storyboard, 800 x 600. Save as MP4 on the computer, outside this repository.
4. Convert it from the root of this repository, for example `doorbell.mp4`:

   ```bash
   ffmpeg -y -i doorbell.mp4 -vf "fps=10,split[a][b];[a]palettegen=max_colors=64:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle" -loop 0 print/doorbell/doorbell_assembly.gif
   ```

5. Close the design without saving.

## Fusion archives

Save the design first, wait until the upload is finished, then *File > Export* on the computer. `DIN_Rail_Mount_ESP_SD` links the
power supply design and becomes a *f3z*, `DIN_Rail_Mount_USB` has no links and becomes a *f3d*. Do not switch to another design
until the file is there.
