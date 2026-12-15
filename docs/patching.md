# Create the patched firmware file

## You need

- The official HA1G firmware file named
  HA1G_V1.01.14.002_20260422.bin
- The patch script named ha1g_patch_portable.py from this repository
- Python installed on your computer

## Get the files ready

1. Download the official firmware from:
   https://www.ailunce.com/Supports/HA1G/Software

2. In this GitHub repository, open the patches folder and click
   ha1g_patch_portable.py.

3. Click Raw and save the script as ha1g_patch_portable.py.

4. Put the downloaded firmware and the script together in the same folder on
   your computer.

## Create the patched file

1. Open PowerShell or Command Prompt in that folder.

2. Type this command and press Enter:

   python ha1g_patch_portable.py HA1G_V1.01.14.002_20260422.bin

3. If the command does not work, try this command instead:

   py ha1g_patch_portable.py HA1G_V1.01.14.002_20260422.bin

4. If the script succeeds, it creates this file:

   HA1G_V1.01.14.002_20260422_zone_scan_UNTESTED.bin

## Verify the patched file

In PowerShell, type this command and press Enter:

Get-FileHash .\HA1G_V1.01.14.002_20260422_zone_scan_UNTESTED.bin -Algorithm SHA256

The displayed hash must be:

3588067262b9f807bef3689be5dddadf84ff7a7e4d5ce4ec080a3c1a0028b8d1

If the script reports an error or the hash does not match, do not flash the file.

If the hash matches, follow the instructions in docs/flashing.md.

## Test status

The filename contains UNTESTED because that name was chosen before testing.
The maintainer reports successfully flashing and using this patched firmware
on one HA1G. This does not guarantee compatibility with every radio, hardware
revision, region, or codeplug.
