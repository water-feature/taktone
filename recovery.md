# Firmware installation and recovery

This guide covers the original Digitone running taktone core or extended. Back up projects and sounds before changing firmware. Digitone and Digitakt projects are not converted into one another.

## Restore stock Digitone firmware

**Back up your Taktone projects, sounds and samples before returning to stock Digitone.** If you later switch back to Taktone, you will need to format the +Drive, which erases those data. Restore your backups after formatting.

A hardware test successfully restored stock Digitone OS 1.43 over USB from running Taktone using an experimental SysEx file with Digitakt addressing. Use the DIN MIDI procedure below with the original stock Digitone file for standard recovery.

Use the [startup upgrade procedure below](#install-or-recover-taktone-through-the-startup-menu), selecting the **original stock Digitone OS `.syx`** instead of a taktone install file. No separate factory recovery file is needed.

Send it through **DIN MIDI and the startup OS UPGRADE receiver**. The updater inside running taktone expects Digitakt addressing, so sending stock Digitone firmware to it over USB is not the restoration procedure.

You can restore the OS before formatting. Taktone projects cannot be opened as Digitone projects.

## Why taktone generates two SysEx files

The Digitone startup upgrade receiver and the running taktone updater expect different SysEx addressing:

| Receiver | Expected addressing | File to send |
| --- | --- | --- |
| Digitone startup **OS UPGRADE** menu | Digitone | Taktone file ending in `-install.syx`, or original stock Digitone OS `.syx` |
| Updater in running stock Digitone | Digitone | Taktone file ending in `-install.syx` for first installation through Transfer over USB; confirmed on hardware |
| Updater in running taktone | Digitakt | Taktone file ending in `-update.syx` |

Taktone runs a Digitakt application on Digitone hardware. Its running updater therefore expects Digitakt-addressed messages, while the startup receiver retains Digitone addressing. The two generated files install the same firmware; their outer SysEx framing and transport checksums differ to match the receiver.

Stock Digitone uses Digitone addressing in both receivers, so Elektron supplies one stock OS file rather than a separate recovery file.

**Older downloads:** The former `-recovery.syx` file corresponds to `-install.syx`. The matching file without a suffix corresponds to `-update.syx`.

## Where to find the files

Run the appropriate patcher with its required stock inputs:

- **Core:** `taktone-core/converted/taktone-<input filename>-update.syx` and `taktone-<input filename>-install.syx`.
- **Extended:** `taktone-extended/firmware/taktone-extended-<version>-update.syx` and `taktone-extended-<version>-install.syx`, unless you selected another output directory.
- **Stock Digitone:** use the original, unmodified Digitone OS `.syx` downloaded from Elektron. The stock file used by these patchers is `Digitone_and_Digitone_Keys_OS1.43.syx`. It needs no conversion or recovery suffix.

## First installation from running stock Digitone over USB

**First installation from stock Digitone through Elektron Transfer over USB using the generated `-install.syx` file is confirmed working on hardware by the project author.** Stock Digitone OS 1.30 or later supports this Transfer update method.

Boot normally into stock Digitone, connect it to Transfer over USB, and select the generated **`-install.syx`** file. Follow Transfer and instrument prompts. You do not need to enter the startup menu or use DIN MIDI for this installation route. Use the startup procedure below if the instrument cannot boot or you need to recover it.

After first installation by either route, follow the +Drive formatting instructions in the [core](taktone-core/README.md#first-installation-format-the-drive) or [extended](taktone-extended/README.md#first-installation-format-the-drive) guide before recording or transferring samples. Back up before installation: formatting erases the selected data. Routine updates to an already working taktone installation do not require another format.

## Install or recover taktone through the startup menu

1. With the instrument off, hold **FUNC** while powering on to open the startup menu.
2. Press **TRIG 4** to enter **OS UPGRADE**.
3. Connect a physical MIDI interface's **MIDI OUT** to the Digitone's **MIDI IN**.
4. In Elektron Transfer, open **SYSEX TRANSFER**, then **OS upgrade via device startup menu**. Select the physical MIDI interface as directed.
5. Select the generated taktone **`-install.syx`** file and follow the transfer and instrument prompts. Let the upgrade finish before switching off.

**Startup upgrading requires DIN MIDI. The Digitone's USB port cannot receive the OS in this mode.** A USB-to-DIN MIDI interface connected to the computer is suitable; the connection into the instrument must be DIN MIDI.

## Update an instrument already running taktone

Use the generated **`-update.syx`** file with the running taktone updater, including through Elektron Transfer over USB. This also applies when switching between core and extended. If the application cannot boot, use the startup procedure above with the install file instead.

## If you see a checksum error

First check that the file matches the receiver in the table above. A receiver mismatch is one possible explanation; the message alone does not establish the cause.

If the error persists in the startup receiver with the correct file, record the exact message, OS filename, MIDI interface and whether the failure occurs during reception or after the transfer completes. Re-download an unmodified stock file from Elektron, or check a generated taktone file against its build report. Do not format the drive or perform a factory reset to troubleshoot a firmware checksum error.

See Elektron's [USB update instructions and minimum OS versions](https://support.elektron.se/support/solutions/articles/43000662890-how-to-update-your-device), [SysEx upgrade instructions](https://support.elektron.se/support/solutions/articles/43000662701-how-to-update-your-device-via-sysex-transfer) and the [Digitone user manual, Startup Menu](https://www.elektron.se/wp-content/uploads/2024/09/Digitone_User_Manual_ENG_OS1.41_231108.pdf).
