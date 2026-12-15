import hashlib
import sys
from pathlib import Path

ORIGINAL_HASH = (
    "267bee83b844d99f76a008ab2698a822c78fd8fecc27ab6cd79e4f869e8f2d77"
)

PATCHED_HASH = (
    "3588067262b9f807bef3689be5dddadf84ff7a7e4d5ce4ec080a3c1a0028b8d1"
)

CHANGES = {
    0x109CC: "07e0",
    0x10A46: "cae7",
    0x34E08: "013806dd",
    0x3500A: "00f011ba",
    0x35020: "00bf00bf00bf",
    0x35076: "00bf00bf00bf",
    0x350E0: "99f89e0010b9d1480021817200bf",
    0x35118: "00bf00bf00bf",
    0x3540C: "0020f0814ff0ff33c6f81430f374f0752693adf89c30fff75dbe",
    0x35430: (
        "99f89e0020b1a06a90f85d10fff7e8bdd4f83c0110b3c189"
        "01b340291ed8103002460b4632f8025bb5f5806f16d8013bf8d1"
        "b9f8b0208a4228bf002230f81230289348f67c46c2f201063174"
        "4a00014606f1180003f0d7fffff7c0bffff740be"
    ),
}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def main():
    if len(sys.argv) != 2:
        raise SystemExit(
            "Usage: python ha1g_patch_portable.py ORIGINAL_FIRMWARE.bin"
        )

    source = Path(sys.argv[1])

    if not source.is_file():
        raise SystemExit(f"File not found: {source}")

    image = bytearray(source.read_bytes())

    actual_hash = sha256(image)

    if actual_hash != ORIGINAL_HASH:
        raise SystemExit(
            "拒 Patch stopped: this is not the exact supported firmware.\n"
            f"Expected SHA-256: {ORIGINAL_HASH}\n"
            f"Found SHA-256:    {actual_hash}"
        )

    for offset, replacement_hex in CHANGES.items():
        replacement = bytes.fromhex(replacement_hex)
        image[offset:offset + len(replacement)] = replacement

    result_hash = sha256(image)

    if result_hash != PATCHED_HASH:
        raise SystemExit(
            "Patch verification failed.\n"
            f"Expected SHA-256: {PATCHED_HASH}\n"
            f"Created SHA-256:  {result_hash}"
        )

    output = source.with_name(
        source.stem + "_zone_scan_UNTESTED" + source.suffix
    )

    if output.exists():
        raise SystemExit(
            f"Output already exists: {output}\n"
            "Rename or move it before running the patch again."
        )

    output.write_bytes(image)

    print("Patch completed successfully.")
    print(f"Output file: {output}")
    print(f"SHA-256: {result_hash}")


if __name__ == "__main__":
    main()
