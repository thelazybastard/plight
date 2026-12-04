import argparse
import re
import datetime
import sqlite3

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

def store_mood(text) -> None:
    words = re.findall(r"\w+", text)

    connection = sqlite3.connect("./src/plight/database/plight_database.db")
    cursor = connection.cursor()

    cursor.execute(
        """CREATE TABLE IF NOT EXISTS
        mood(date TEXT, hour TEXT, mood TEXT)"""
    )

    for word in words:
        if word in MOOD:
            year, hour = get_time()

            cursor.execute(f"INSERT INTO mood VALUES ('{year}', '{hour}', '{word}')")     
            connection.commit()
            
            break
    else:
        raise CouldNotStoreMood("Could not store mood!")


def get_time():
    current_time = str(datetime.datetime.now())

    year, time = current_time.split(" ")

    # return year and hour
    return (year, time.split(":")[0])



