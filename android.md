---
title: Android
nav_order: 2
permalink: /android/
description: bof3x for Android (io.github.kerokline.bof3x) plays Breath of Fire III on handhelds with physical controls.
---

# bof3x for Android

`io.github.kerokline.bof3x` is the Android app of [bof3x]({{ '/' | relative_url }}). It plays *Breath of Fire III* from an install that you make on a computer with your own copy of the game. The app contains no game files.

{: .warning }
> The Android app is experimental. It is not in a numbered release yet. It is only in the [latest build]({{ site.port_repo }}/releases/tag/latest), which changes with each update of the code and is not checked by hand.

## What you need

- A handheld with physical controls, or a device with a gamepad. **There are no touch controls in the game.**
- Android 10 or newer, 64-bit, with Vulkan. The app installs on Android 8 and 9, but those versions are not supported.
- Free space for two copies of the install during setup. One copy is about 1 GB. You can delete the first copy after setup.
- A Windows or Linux computer, to make the install.

The app has run on a first-model Nintendo Switch with LineageOS (Android 15) and in the Android emulator. Other devices are not tested. If you try one, [tell us what you see]({{ site.port_repo }}/issues).

## Set it up

1. On the computer, [install bof3x]({{ site.baseurl }}{% link install.md %}) and start the game one time to make sure that it works.
2. Copy the bof3x folder to the device, for example to the Download folder. The app needs the `game` and `cache` folders, side by side in one folder.
3. On the device, download `bof3x-latest-android.apk` from the [latest build]({{ site.port_repo }}/releases/tag/latest) and open it. Android asks you to allow installs from your browser or file manager.
4. Start bof3x. Use **Select folder** to select the folder that you copied.
5. Wait until the copy is complete. On the Switch this took about five minutes. The game then starts.

After this, the app starts the game immediately. You can delete the folder that you copied to the device.

## Settings

Hold the bof3x icon, then select **Settings**. You can show or hide Android's status bar and navigation bar there.

## Is this app official?

No. bof3x is a fan project, and Capcom did not make or approve it. Get the app only from the project's [releases page]({{ site.port_repo }}/releases).

An app with the name `io.github.kerokline.bof3x.debug` is the developer build of the same app.
