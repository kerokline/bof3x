---
title: Mods for bof3x
parent: PC port technical reference
nav_order: 1
permalink: /technical/mods/
description: How to add a romhack patch or a mod to bof3x, and how to make a mod.
---

# Mods for bof3x
{: .no_toc }

A mod for bof3x contains data only, never a program. The launcher builds it on your computer from your own copy of the game, as a layer over the game's files. The files below it do not change, so you can turn a mod off or remove it.

1. TOC
{:toc}

## Add a mod

1. In the launcher, open the **Mods** tab.
2. Add the file as you downloaded it: a mod `.zip`, a romhack's `.xdelta` or `.ppf` patch, or the `.zip` or `.7z` that holds the patch.
3. Wait until the launcher builds it. If the mod needs a disc or a language that your install does not have, the launcher tells you.

The check box beside a mod turns it on or off. You select a furigana mod in **Settings**, **Row above the text**.

## Romhacks

A romhack patch is made for one disc. bof3x reads patches for the US PlayStation disc, revision 1.1, so you must have that disc in your install.

These romhacks are known to bof3x:

| Romhack | Version | Author |
|---|---|---|
| [Definitive Edition](https://www.romhacking.net/hacks/10312/) | 1.4 | TheGreatBen |
| Better Descriptions | 1.1.1 | Naro |

The patch is not in the bof3x download. Get it from its author.

A different patch can work in part. The launcher shows it as *not verified*, and the game takes its data and text changes. It does not take the patch's program changes, because bof3x does not run PlayStation code. For the Definitive Edition, bof3x has its own version of the program changes, and turns them on with the mod.

## Make a mod that changes numbers

A `table-edit` mod changes values in the game's tables, for example the attack of a weapon. You need the [source repository]({{ site.port_repo }}), Python, and an install that bof3x built.

1. Export the tables. `<home>` is the bof3x folder.

   ```
   python tools/tables.py export --cache <home>\cache --csv original
   ```

2. Copy the folder `original` to `changed`. Change numbers in the copy. A changed name is ignored.
3. Make the mod:

   ```
   python tools/make_mod.py table-edit --from original --to changed --id my-mod --title "My mod" --out my-mod.zip
   ```

The zip has only the numbers that you changed, so you can share it. The CSV files are game data: do not share them.

You can also write the two files by hand. `mod.toml` describes the mod:

```toml
[mod]
id = "my-mod"
name = "My mod"
version = "1.0"
author = "Your name"
kind = "table-edit"
requires = []

[table-edit]
edits = "edits.toml"
```

`edits.toml` has one `[[set]]` for each number:

```toml
[[set]]
table = "weapons"
record = 12
field = "attack"
value = 40
```

[`tables.toml`]({{ site.port_repo }}/blob/main/tables.toml) lists the tables and their fields.

## The kinds of mod

| Kind | What it does |
|---|---|
| `table-edit` | Changes numbers in the game's tables |
| `disc-patch` | Applies a romhack's patch |
| `reading-row` | Adds a row above the text, such as furigana |

There is no kind yet for new art, maps or scenes. The full format, and each reason that the launcher refuses a mod, is in [`mods.md`]({{ site.port_repo }}/blob/main/docs/mods.md).
