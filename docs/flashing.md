# Flashing instructions

1. Obtain the official HA1G firmware from Ailunce.
2. Confirm that it matches the original SHA-256 value in
   `evidence/firmware-hashes.txt`.
3. Make an untouched backup copy of the original firmware.
4. Apply the patch only to the exact supported firmware version.
5. Use the official Ailunce/Retevis CPS firmware-update procedure.
6. Do not disconnect power or the programming cable during flashing.
7. Stop if the CPS rejects the image.
8. Keep the original firmware available for recovery.

The maintainer reports successful operation on one HA1G after flashing the
patched image.

This does not guarantee compatibility, regulatory compliance, or recoverability
on other radios.
