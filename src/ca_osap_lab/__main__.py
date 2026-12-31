"""Allow running as `python -m ca_osap_lab`."""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
