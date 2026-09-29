# PS5 theme — reference captures

Framebuffer captures from PCSX2, taken with its own screenshot function (F8), so
they are the exact 640x480 output rather than a photo of a window.

The art comes from the OPL Manager art database
([Luden02/psx-ps2-opl-art-database](https://github.com/Luden02/psx-ps2-opl-art-database)):
per-game `_BG`, `_LGO`, `_COV`, `_ICO`, `_SCR` and `_SCR2`, for 17 NTSC-U titles.
The games are empty ISOs named `SERIAL.Title.iso`: OPL lists them and finds
their art by serial, but they do not boot. The `.cfg` metadata (genre, year,
rating...) was written for the test; Tekken 5 is left without one on purpose.

## Two backdrop variants

The theme ships the **gradient** variant. The **arte** variant is the same
folder with the four `main0_*` lines and `main1_enabled` changed, as
`conf_theme.cfg` documents.

| File | What it shows |
|---|---|
| `main-screen.png` | Gradient variant, Dragon Quest VIII focused. The backdrop is a four-corner gradient in the cover's dominant colour (chroma-weighted average of the 128x192 cover tile). Source tabs on top: USB active on the hover bar, ETH / HDD / Apps dimmed because they are in manual mode and not started. |
| `gradient-main-ffx.png` | Same, Final Fantasy X: the backdrop turns blue. |
| `gradient-info.png` | The game detail page (square): sharp `_BG`, logo, genre / year / developer, rating, players, cover, description on a frosted band, screenshots and format / media / video tags. |
| `overview-gradient.png` | Nine frames of the gradient variant: six games in a row and two detail pages. |
| `arte-main-dq8.png` | Arte variant: the game's `_BG` blurred behind full-screen glass. |
| `arte-info.png` | Detail page, identical in both variants. |
| `overview-arte.png` | The same nine frames in the arte variant. |
| `sharp-backdrop-rejected.png` | An older alternative that was **rejected**: glass as a band from y=190 down. It leaves a hard seam across the art. Kept so nobody re-proposes it. |

Known weak spot: on very bright `_BG` art (arte variant) the dimmed tabs are hard
to read.

## Test bench

- PCSX2 does **not** emulate the DEV9 HDD for OPL, but it does emulate a USB
  mass-storage stick: `[USB1] Type = Msd`, `Msd_ImagePathMsd = <image>`. The
  image is a raw disk, MBR + one FAT32 partition with `DVD/ ART/ CFG/`.
- PCSX2's memory cards start unformatted. `mymcplus` formats one and puts
  `OPL/conf_opl.cfg` and the themes (`OPL/thm_PS5/`) on it, so OPL boots
  already configured and finds the theme without any device.
- Games cannot be launched under PCSX2 (the IOP reset stalls); it is good for
  the UI only.
