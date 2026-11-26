"""Copy the pre-written voicemail greeting into the output directory."""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(
        os.path.join(here, "entry.txt"),
        os.path.join(out_dir, "entry.txt"),
    )


if __name__ == "__main__":
    main()


# Why this file stays this small: the greeting was already chosen word
# for word before the program ever runs, so the only honest work left
# here is to carry it over untouched. Anything fancier — rendering the
# line on the fly, or tweaking it at runtime — would risk changing the
# exact words the caller is meant to hear.
