# Create the patched firmware file

## You need

- The official HA1G firmware file named
  HA1G_V1.01.14.002_20260422.bin
- The patch script named ha1g_patch_portable.py from this repository
- Python installed on your computer

## Get and check the original firmware

1. Download the official HA1G firmware from:
   https://www.ailunce.com/Supports/HA1G/Software

2. If the download is a ZIP file, extract it and locate the .bin firmware file.

3. The firmware file must be named:
   HA1G_V1.01.14.002_20260422.bin

4. In PowerShell, check the original file's SHA-256 by typing this command
   and pressing Enter:

   Get-FileHash .\HA1G_V1.01.14.002_20260422.bin -Algorithm SHA256

5. The original file's hash must be:
   267bee83b844d99f76a008ab2698a822c78fd8fecc27ab6cd79e4f869e8f2d77

   If it does not match, stop. Do not use that firmware with this patch.

## Get the patch script

1. In this repository, open the patches folder.
2. Click ha1g_patch_portable.py.
3. Click Raw and save the file as ha1g_patch_portable.py.
4. Put the script and original .bin firmware file in the same folder.

## Run the patch

1. Open the folder containing both files in File Explorer.
2. Click the folder address bar, type powershell, and press Enter.
3. Type this command and press Enter:

   python ha1g_patch_portable.py HA1G_V1.01.14.002_20260422.bin

4. If Windows does not recognize python, try:

   py ha1g_patch_portable.py HA1G_V1.01.14.002_20260422.bin

5. If successful, the script creates:

   HA1G_V1.01.14.002_20260422_zone_scan_UNTESTED.bin

## Check the patched file

In PowerShell, type this command and press Enter:

Get-FileHash .\HA1G_V1.01.14.002_20260422_zone_scan_UNTESTED.bin -Algorithm SHA256

The patched file's hash must be:

3588067262b9f807bef3689be5dddadf84ff7a7e4d5ce4ec080a3c1a0028b8d1

If the script reports an error or the hash does not match, do not flash the
file.

If the hash matches, follow the instructions in docs/flashing.md.

## Test status

The filename contains UNTESTED because that name was chosen before testing.
The maintainer reports successfully flashing and using this patched firmware
on one HA1G. This does not guarantee compatibility with every radio, hardware
revision, region, or codeplug.
