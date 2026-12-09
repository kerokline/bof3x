# The bof3x site

The landing page and wiki of [bof3x](https://github.com/kerokline/BreathOfFire3PCPort). GitHub Pages builds it with Jekyll and the [Just the Docs](https://just-the-docs.com/) theme: push to `main`, and the site updates.

| Where | What |
|---|---|
| `index.html`, `assets/landing.css` | The landing page |
| `install.md`, `android.md` | Player help |
| `wiki/` | The game wiki |
| `_data/*.csv` | The wiki's tables. Edit a row here, not in the page |
| `technical/` | The PC port's files, for modders |
| `tools/build_data.py` | Writes `_data/` from the project's name lists and your own copy of the game. It overwrites edits made by hand |

A new wiki page is a Markdown file in `wiki/` that starts with:

```yaml
---
title: The page's name
parent: Game wiki
permalink: /wiki/the-page/
---
```

## What goes here

Facts about the game, in our own words: names, prices, stats, what a shop sells and where.

Not the game's own work: no dialogue, item descriptions, ripped art, music or other game files, and no sets of screenshots that stand in for them (a picture of each shop's menu, for example). No text copied from other wikis or guides.

## Build it on your computer (optional)

With Ruby 3.3 and a C compiler: `bundle install`, then `bundle exec jekyll serve`.
