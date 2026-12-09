# Posy's Cursor

> A project from 2018. Apple had not made pro hardware for many years and most software I use is not available for Linux. The Windows cursor looked really bad with high-DPI scaling, so I made my own.

— Michiel de Boer, [Posy's improved cursors for Windows 10 (and older)](http://www.michieldb.nl/other/cursors), as read on 9 December 2026

This is the default, white set, which Posy calls "Posy's Cursor (default)". The page also offers Black, Mono, Mono Black and Strokeless sets, versions corrected for 125% and 175% scaling, a left-handed version and extras.

## Upstream

http://www.michieldb.nl/other/cursors

The files come from the "Download all cursor sets" pack, downloaded on 8 December 2026, when the page's latest version was v1.5 (6 October 2026). This set is its `Posy's Cursor` folder. The Windows `.cur` and `.ani` files, `_install Posy Default.inf` and `_info and instructions.txt` are unchanged. The PNGs, one per scale (`@1.5x` to `@4x`), and the animation frames in `progress/` and `wait/` are extracted from them, and the hotspots in [`mkcursor.toml`](mkcursor.toml) come from their `.cur` headers.

## Preview

![Every cursor in the set, with hotspots marked in red](preview.png)

`pen` and `up-arrow` only fill Windows and FreeDesktop roles, so they aren't in the preview.
