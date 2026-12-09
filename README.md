# mkcursor-contrib

Real-world cursor sets ported to [mkcursor](https://github.com/itisrazza/mkcursor).

This repository has two jobs:

- **Examples and ports.** Each set is a complete mkcursor project: the original artwork plus a `mkcursor.toml` that maps it onto mkcursor's cursor roles. Build one to get the same cursors for Windows, macOS, FreeDesktop and the web, whichever platform the set was first made for. They also show how to describe a real set, with its animations, per-scale images and hotspot quirks, in a project file.
- **Test data.** Real sets are messier than mkcursor's own [`example`](https://github.com/itisrazza/mkcursor/tree/main/example) project: SVGs from Inkscape and other tools, PNGs drawn at several scales, odd canvas sizes, long animations and platform-only roles. mkcursor's tests may read this repository as external data to catch what a small fixture misses.

## Sets

| Set | Author | Licence | Source | Artwork |
| --- | --- | --- | --- | --- |
| [posy/posy-white](posy/posy-white) | Michiel de Boer (Posy) | CC-BY-NC-4.0 | [michieldb.nl](http://www.michieldb.nl/other/cursors) | PNGs at 1x–4x, extracted from the original Windows `.cur` and `.ani` files kept alongside |
| [na0miluv/windows-xp-hd](na0miluv/windows-xp-hd) | Naomi (na0miluv) | GPL-3.0-or-later | [modernXP-cursor-theme](https://github.com/na0miluv/modernXP-cursor-theme) | SVGs from an Xcursor theme |
| [na0miluv/kde-classic-hd](na0miluv/kde-classic-hd) | AlexyBot (na0miluv), Marco Rebhan | CC0-1.0 | [kde-classic-cursors](https://github.com/na0miluv/kde-classic-cursors) | SVGs from an Xcursor theme |

## Building a set

With the `mkcursor` command installed (see mkcursor's README):

```sh
mkcursor --project na0miluv/windows-xp-hd map
mkcursor --project na0miluv/windows-xp-hd build --output /tmp/windows-xp-hd
```

`map` shows which cursor fills each platform's roles. `build` writes to `<project>/output` by default, so pass `--output` to keep built packs out of the repository.

## Previews

Each set's README shows `preview.png`: every cursor as mkcursor renders it for the web, at double size on a checkerboard, with its hotspot marked in red. It shows the 1x images because the web stylesheet only has a 1x hotspot. Animated cursors show their first frame, and cursors that only fill platform-specific roles aren't shown.

Regenerate the previews after changing a set or mkcursor's rendering (needs Python and [Pillow](https://pypi.org/project/pillow/)):

```sh
scripts/preview.py posy/posy-white na0miluv/windows-xp-hd na0miluv/kde-classic-hd
```

Pass `--mkcursor path/to/mkcursor` to use a build that isn't on your `PATH`. Comparing the new previews with the old ones is a quick way to spot a change in rendering.

## Adding a set

1. Put it in a folder named after its author, then the set: `<author>/<set>`.
2. Copy the artwork unchanged where possible. When it has to be converted (for example, extracting images from `.cur` files), keep the originals in the folder too, so the conversion can be checked and redone.
3. Write a `mkcursor.toml` with `name`, `author` and `license` filled in. Take hotspots from the upstream source (xcursorgen configs, `.cur` headers) rather than guessing, and say where they came from.
4. Generate its `preview.png` with `scripts/preview.py`.
5. Add a `README.md` that opens with the set's name and a summary quoted from its source (with a link to where it's quoted from), then links the upstream source, names the commit or release the files were taken from, and shows the preview.
6. Record the licence and copyright in [REUSE.toml](REUSE.toml), add the licence text to [LICENSES](LICENSES) if it's new, and check with `reuse lint`. Everything in the set's folder, including the files written for it, follows the set's licence.
7. Add the set to the table above.

Only add sets whose licence allows them to be redistributed and modified.

## Licensing

Each set keeps the licence its author released it under. The [REUSE](https://reuse.software) annotations in [REUSE.toml](REUSE.toml) record the licence and copyright of every file, and the licence texts are in [LICENSES](LICENSES). Check compliance with `reuse lint`.

Some licences here, such as Posy's CC-BY-NC-4.0 and the GPL, don't suit mkcursor's MIT OR Apache-2.0 licence. Nothing from this repository should be bundled into mkcursor itself; mkcursor's tests may only read it as external data. Packs built from a set carry the set's licence, not mkcursor's.

Everything in a set's folder follows the set's licence: its artwork, and also the `mkcursor.toml`, README and preview written for it, since they describe or reproduce the artwork. The rest of the repository (this README, `REUSE.toml` and `scripts/`) is CC0-1.0.
