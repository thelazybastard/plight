import sys
import argparse

def main() -> None:
    parser = argparse.ArgumentParser(
        "plight",
        description = "Plight allows you to document your mood at the end of the day, and generates plots and data based on it.",
    )

    parser.add_argument("-a", "--add", type = str, help = "Add your mood after the flag", required = True)
    parser.add_argument("-v", "--version", action = "version", version = "%(prog)s 0.1.0", help = "Display current version")

    args = parser.parse_args()

    print(args.add)

MOOD = (
    "joy",
    "trust",
    "fear",
    "surprise",
    "sadness",
    "disgust",
    "anger",
    "anticipation",
)


