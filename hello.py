import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Print a Hello World greeting.")
    version = Path(__file__).with_name("version.txt").read_text().strip()
    parser.add_argument("--version", action="version", version=version)
    parser.parse_args()
    print("Hello, World!")


if __name__ == "__main__":
    main()
