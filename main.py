import base64
import os
import shutil
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from image_data import DATA_B64


def main():
    image_bytes = base64.b64decode(DATA_B64)
    if not image_bytes.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("PNG signature check failed")
    if len(image_bytes) < 33 or image_bytes[8:16] != b"\x00\x00\x00\rIHDR":
        raise SystemExit("PNG IHDR chunk check failed")
    width, height = struct.unpack(">II", image_bytes[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(
            f"PNG dimensions check failed: expected 1024x1024, got {width}x{height}"
        )
    if len(image_bytes) > 1048576:
        raise SystemExit(
            f"PNG size check failed: {len(image_bytes)} bytes exceeds 1048576"
        )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    with os.scandir(output_dir) as entries:
        for entry in entries:
            if entry.is_dir(follow_symlinks=False):
                shutil.rmtree(entry.path)
            else:
                os.unlink(entry.path)

    output_path = os.path.join(output_dir, "entry.png")
    with open(output_path, "wb") as output:
        output.write(image_bytes)
    print(f"wrote {output_path} ({len(image_bytes)} bytes, 1024x1024)")


if __name__ == "__main__":
    main()
