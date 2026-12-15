# Flashing instructions

## Requirements

- Windows, macOS, or Linux computer
- Python 3 installed
- Official HA1G firmware file
- HA1G programming cable
- Official Ailunce/Retevis CPS software

## Create the patched firmware

Download the official firmware from Ailunce and verify that its SHA-256 matches
the value in `evidence/firmware-hashes.txt`.

Download the file `patches/ha1g_patch_portable.py` from this repository and place
it in the same folder as the original firmware.

Open a terminal or command prompt in that folder and run:

```text
python ha1g_patch_portable.py HA1G_V1.01.14.002_20260422.bin
