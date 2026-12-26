"""The convert command: kilometers to miles."""
import sys

from mini_converter import km_to_miles


def main() -> None:
    km = float(sys.argv[1])
    print(f"{km} km = {km_to_miles(km)} miles")
