# The bof3x site

The landing page and wiki of [bof3x](https://github.com/kerokline/BreathOfFire3PCPort). GitHub Pages builds it with Jekyll and the [Just the Docs](https://just-the-docs.com/) theme: push to `main`, and the site updates.

| Where | What |
|---|---|
| `index.html`, `assets/landing.css` | The landing page |
| `install.md`, `android.md` | Player help |
| `features.md` | What bof3x adds to the game |
| `wiki/index.md` | The start page of the wiki, with links to the other wikis |
| `technical/` | Mods, and the PC port's files |
| `_data/places.csv` | The table of area numbers |

A new page is a Markdown file in `technical/` that starts with:

```yaml
---
title: The page's name
parent: PC port technical reference
permalink: /technical/the-page/
---
```

## What goes here

Our own documentation: the PC port's DAT files, the features of bof3x, and modding.

For lists of items, enemies, places and so on, link to the [Fandom Wiki](https://bof.fandom.com/wiki/Breath_of_Fire_III). For the PlayStation version's engine and EMI files, link to the [BOF3 Decomp Wiki](https://raulcorreia7.github.io/bof3-wiki/).

Do not add the game's dialogue, item descriptions, ripped art, music or other game files, or text copied from other wikis.

## Build it on your computer (optional)

With Ruby 3.3 and a C compiler: `bundle install`, then `bundle exec jekyll serve`.
