# Ailunce HA1G Zone/Scan Firmware Research

This independent community project documents a reproducible Ailunce HA1G
firmware behavior involving zone selection, channel navigation, and scan-list
handling.

This project is not affiliated with, sponsored by, or endorsed by Retevis or
Ailunce.

## Reported behavior

Users reported that selecting a zone and pressing Scan could scan channels from
another zone.

In airband zones, pressing Scan, using the channel arrows, or turning the
channel knob could also enter an unrelated scan list.

The intended behavior is that scanning and channel navigation remain within the
currently selected zone and its programmed channels.

## Patch status

The patch was analyzed and tested in emulation and with synthetic zone/channel
cases. The maintainer has also flashed the patched image to an HA1G and reports
that it operates correctly in the described use cases.

This is user-reported physical validation on one radio, not manufacturer
certification or a guarantee for every hardware revision, region, or codeplug.
Flashing can disable a radio. Keep the original firmware and a working
programming cable available.


## Supported firmware

The patch applies only to this exact original firmware:

Filename:

HA1G_V1.01.14.002_20260422.bin

Original SHA-256:

267bee83b844d99f76a008ab2698a822c78fd8fecc27ab6cd79e4f869e8f2d77

Experimental patched output SHA-256:

3588067262b9f807bef3689be5dddadf84ff7a7e4d5ce4ec080a3c1a0028b8d1

Do not apply the patch to a different firmware version or hardware revision.

## Documentation

- Flashing instructions: `docs/flashing.md`
- Testing instructions: `docs/testing.md`
- Recovery instructions: `docs/recovery.md`
- Firmware hashes: `evidence/firmware-hashes.txt`

## Support history

The maintainer reported this behavior to Retevis repeatedly beginning in March
2026 and requested a firmware correction.

This project records the reported behavior, analysis, testing material, and
community patch.

Any published correspondence should have names, email addresses, order
numbers, and other private information removed.

## Development disclosure

Firmware analysis, reverse engineering, patch generation, testing scripts, and
documentation were performed with assistance from OpenAI ChatGPT.

The project maintainer supplied the firmware, codeplug, reported symptoms, and
testing requirements, and reviewed the resulting changes.

ChatGPT assisted with technical analysis and code generation. It did not
independently own, test, certify, or endorse the resulting firmware.

OpenAI, ChatGPT, Retevis, and Ailunce have not endorsed, certified, or tested
this project.

## Copyright and licensing

The original Ailunce/Retevis firmware is treated as proprietary copyrighted
software.

No public redistribution license was located.

The license in this repository applies only to original documentation and
scripts created for this project. It does not grant rights to copy, modify, or
redistribute proprietary Ailunce/Retevis firmware.

Users should obtain the official firmware directly from Ailunce and apply any
patch only if legally permitted in their jurisdiction.

## Official references

- https://www.ailunce.com/Supports/HA1G/Software
- https://www.ailunce.com/Assets/file/Ailunce-HA1G-HA1UV-Firmware-Update-Operation.pdf

## Disclaimer

Use this material at your own risk.

No guarantee is made that the patch will work on any particular radio, firmware
version, hardware revision, region, or codeplug.

Verify all radio operation and regulatory requirements before transmitting.
