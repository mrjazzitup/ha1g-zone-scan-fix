# Ailunce HA1G Zone/Scan Firmware Research

This independent community project documents a reported HA1G firmware problem
with zone selection, channel navigation, and scanning.

This project is not affiliated with, sponsored by, or endorsed by Retevis or
Ailunce.

## Reported behavior

Users reported that pressing Scan could scan channels from another zone. In
airband zones, pressing Scan, using the channel arrows, or turning the channel
knob could also enter an unrelated scan list.

## Patch status

The patch was analyzed and tested in emulation with multiple zone and channel
layouts. The maintainer also flashed the patched image to an HA1G and reports
that it works for the described problem.

The physical test was on one radio. It is not manufacturer certification or a
guarantee for every hardware revision, region, or codeplug.

## Instructions and files

- [Create the patched firmware file](docs/patching.md)
- [Flash the radio](docs/flashing.md)
- [Testing instructions](docs/testing.md)
- [Recovery instructions](docs/recovery.md)
- [Firmware hashes](evidence/firmware-hashes.txt)
- [Patch script](patches/ha1g_patch_portable.py)

The complete firmware binary is not included. Obtain the official firmware
from Ailunce and use the patch script in this repository.

## Supported firmware and SHA-256 hashes

The patch script accepts only this original firmware:

Filename: HA1G_V1.01.14.002_20260422.bin

Original SHA-256:
267bee83b844d99f76a008ab2698a822c78fd8fecc27ab6cd79e4f869e8f2d77

Patched firmware SHA-256:
3588067262b9f807bef3689be5dddadf84ff7a7e4d5ce4ec080a3c1a0028b8d1

Do not use the patch on a different firmware version.

## Support history

The maintainer reports contacting Retevis repeatedly beginning in March 2026
to request a firmware correction. This repository documents the reported
problem, the patch, and the maintainer's test result.

Remove names, email addresses, order numbers, and other private information
before publishing any correspondence.

## Development disclosure

Firmware analysis, reverse engineering, patch generation, testing scripts, and
documentation were created with assistance from OpenAI ChatGPT. The maintainer
provided the firmware, codeplug, reported symptoms, and test requirements, and
reviewed the changes.

OpenAI, ChatGPT, Retevis, and Ailunce have not endorsed or certified this
project.

## Copyright and licensing

The original Ailunce/Retevis firmware is treated as proprietary copyrighted
software. No public redistribution license was located.

The LICENSE in this repository applies only to original project materials. It
does not grant rights to copy, modify, or redistribute the original firmware.

## Official references

- https://www.ailunce.com/Supports/HA1G/Software
- https://www.ailunce.com/Assets/file/Ailunce-HA1G-HA1UV-Firmware-Update-Operation.pdf

## Disclaimer

Use this material at your own risk. The patch is not guaranteed to work with
every radio, firmware version, hardware revision, region, or codeplug. Check
radio operation and applicable regulations before transmitting.
