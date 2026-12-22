"""Ham verileri GitHub'dan indirir.

Kullanım:  python -m qrag.download [--data-dir data]
"""

import argparse

from .data import URLS, download


def main(argv=None) -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--data-dir", default="data")
    args = p.parse_args(argv)
    for key, path in download(args.data_dir, tuple(URLS)).items():
        print(f"{key:12s} → {path}")


if __name__ == "__main__":
    main()
