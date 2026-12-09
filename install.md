---
title: Install
nav_order: 1
permalink: /install/
description: How to install bof3x and play Breath of Fire III on Windows or Linux from your own copy.
---

# Install bof3x

You need bof3x and your own copy of *Breath of Fire III*. Get bof3x from the [releases page]({{ site.port_repo }}/releases). It contains no game files.

1. TOC
{:toc}

## Copies of the game that work

| Copy | File |
|---|---|
| The 2001 Chinese PC port | The folder that has `BOF3.exe` and `DAT` in it |
| PlayStation: US, Japanese, European (English), French, German | `.cue` and `.bin` |
| PSP: Japanese, European | `.iso` |

A `.zip` that holds one of these also works. The launcher compares each copy with the known releases. If a copy does not match, the launcher tells you why.

These do not work: `.chd` and `.cso` images, and a PlayStation disc saved as a 2048-byte `.iso`. Convert a `.chd` or `.cso` back to `.cue`/`.bin` or `.iso` first.

## Windows

1. Download `bof3x-<version>-win.zip`.
2. Extract it to a folder with a short path, for example `C:\Games\bof3x`. The opening movie does not play from a very long path.
3. Start `bof3x-launcher.exe`. The first time, it opens the **Sources** page.
4. Add your copy of the game. The launcher builds the install. This takes a few minutes.
5. Select **Play**.

The files with `-symbols` in the name are for crash reports. You do not need them.

## Linux

The Linux build is new, and only its first scenes have been played by a person. If you try it, [tell us what you see]({{ site.port_repo }}/issues).

You need:

- 64-bit x86 Linux with glibc 2.38 or newer, for example Ubuntu 24.04
- A Vulkan 1.3 graphics driver
- Python 3.11 or newer

1. Download `bof3x-<version>-linux-x86_64.tar.gz` and extract it to a folder that you can write to.
2. In that folder, make the Python environment:

   ```bash
   python3 -m venv runtime/python
   runtime/python/bin/pip install -r runtime/tools/requirements.txt
   ```

   On Debian and Ubuntu, install the package `python3-venv` first.
3. Start `./bof3x-launcher`, and add your copy of the game on the **Sources** page.

## Android

Make the install on a computer first, then copy it to the device. See [Android]({{ site.baseurl }}{% link android.md %}).

## ffmpeg (optional)

The launcher uses ffmpeg to convert a disc's opening logo movie and the PSP's sound effects and voices. Without ffmpeg, the launcher does not add them. Get it from [ffmpeg.org](https://ffmpeg.org/download.html). Then use **Locate ffmpeg.exe...** on the **Sources** page, or put ffmpeg on your `PATH`, and build the install again.

## Upgrade to a new version

Make a save in the game first. Extract the new version over the old folder and start the launcher. Your saves and settings stay. If a part of the install must be built again, the launcher asks you.

A quicksave from an older version does not always load in a new one. A save made in the game does.

## Get help

Read or open an [issue]({{ site.port_repo }}/issues). Attach `bof3x.log` from the bof3x folder.
