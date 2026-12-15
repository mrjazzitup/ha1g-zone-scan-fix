# HA1G Patched Firmware Flashing Instructions

## Warning

This is unofficial community firmware. The maintainer reports successfully
flashing and using it on one HA1G. That does not guarantee compatibility with
every radio, hardware revision, region, or codeplug.

Save your codeplug and keep the original official firmware before proceeding.

## Check the patched firmware file

The patched firmware filename is:

`HA1G_V1.01.14.002_20260422_zone_scan_UNTESTED.bin`

Its SHA-256 must be:

`3588067262b9f807bef3689be5dddadf84ff7a7e4d5ce4ec080a3c1a0028b8d1`

Do not flash the file if its SHA-256 does not match.

## Flash the radio

1. Charge the radio battery.
2. Connect the programming cable and open the official Ailunce/Retevis CPS.
3. Select the correct COM port.
4. Open the CPS firmware-update function and choose the patched `.bin` file above.
5. Put the radio into firmware-download mode as described in the official update guide.
6. Start the update and wait for the CPS to report completion.
7. Do not disconnect the cable, remove power, or interrupt the update.
8. Let the radio restart before using it.

Official update guide:

https://www.ailunce.com/Assets/file/Ailunce-HA1G-HA1UV-Firmware-Update-Operation.pdf

## Check operation

Test Scan, the Up/Down buttons, and the channel knob in several zones, including
your airband zones. Confirm that scanning and channel navigation stay within
the selected zone. Repeat after restarting the radio.

## If something goes wrong

If the CPS rejects the file, stop; do not force the update. If the radio becomes
unresponsive, do not try random firmware files. If it remains programmable, use
the official CPS procedure to restore the original firmware. Recovery is not
guaranteed.
