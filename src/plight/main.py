import argparse
import re

class CouldNotStoreMood(Exception):
    pass

def main() -> None:
    parser = argparse.ArgumentParser(
        "plight",
        description = "Plight allows you to document your mood at the end of the day, and generates plots and data based on it.",
    )

    parser.add_argument("-a", "--add", type = str, help = "Add your mood after the flag", required = True)
    parser.add_argument("-v", "--version", action = "version", version = "%(prog)s 0.1.0", help = "Display current version")

    args = parser.parse_args()

    try:
        store_mood(args.add)
    except CouldNotStoreMood as e:
        print(e)
        exit(1)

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

def store_mood(text) -> bool:
    words = re.findall(r"\w+", text)

    for word in words:
        if word in MOOD:
            # TODO: STORE DATA TO DATABASE
            break
    else:
        raise CouldNotStoreMood("Could not store mood!")

    return True


