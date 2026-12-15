# Flashing instructions

1. Obtain the official HA1G firmware from Ailunce.
2. Verify its SHA-256 hash against `evidence/firmware-hashes.txt`.
3. Keep an untouched backup of the original firmware.
4. Apply the experimental patch only to the exact supported firmware.
5. Use the official Ailunce/Retevis CPS firmware-update procedure.
6. Do not disconnect power or the programming cable during flashing.
7. Stop if the CPS rejects the image.

This patch is experimental and has not been physically verified.
