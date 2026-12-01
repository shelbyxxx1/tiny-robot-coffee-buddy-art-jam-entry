import base64
import os
import shutil

from image_data import DATA_B64


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    with os.scandir(output_dir) as entries:
        for entry in entries:
            if entry.is_dir(follow_symlinks=False):
                shutil.rmtree(entry.path)
            else:
                os.unlink(entry.path)

    image_bytes = base64.b64decode(DATA_B64)
    with open(os.path.join(output_dir, "entry.png"), "wb") as output:
        output.write(image_bytes)


if __name__ == "__main__":
    main()
