"""Shortcut: `python3 -m bench.run` runs BB-Text (bench/text/run.py). BB-Screen lives in bench/screen/."""
import sys

from bench.text.run import main

if __name__ == '__main__':
    sys.exit(main())
