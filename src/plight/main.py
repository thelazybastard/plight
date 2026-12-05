import argparse
from tabulate import tabulate
import datetime
import sqlite3


PATH_TO_DATABASE = "./src/plight/database/plight_database.db"

class CouldNotStoreMood(Exception):
    pass

def main() -> None:
    parser = argparse.ArgumentParser(
        "plight",
        description = "Plight allows you to document your mood at the end of the day, and generates plots and data based on it.",
    )

    # TODO: REDO PARSER LOGIC
    parser.add_argument("-a", "--add", type = str, help = "Add your mood after the flag")
    parser.add_argument("-v", "--version", action = "version", version = "%(prog)s 0.1.0", help = "Display current version.")
    parser.add_argument("-l", "--list", action = "store_true", help = "List all logged entries")
    parser.add_argument("-c", "--chart", type = str, help = "Displays a chart of your activity for the day/week/month/year")
    parser.add_argument("-p", "--purge", action = "store_true", help = "Deletes all logged entries")


    args = parser.parse_args()

    print(args.add)

    store_mood(str(args.add))
    purge_database()
    
    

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
    connection = sqlite3.connect(PATH_TO_DATABASE)
    cursor = connection.cursor()

    cursor.execute(
        """CREATE TABLE IF NOT EXISTS
        mood(date TEXT, hour TEXT, mood TEXT)"""
    )

    if text in MOOD:
        year, hour = get_time()

        if confirm_storage():
            cursor.execute("INSERT INTO mood VALUES (?, ?, ?)", (year, hour, text))     
            connection.commit()
    else:
        raise CouldNotStoreMood("Could not store mood!")


def get_time():
    current_time = str(datetime.datetime.now())

    year, time = current_time.split(" ")

    # return year and hour
    return (year, time.split(":")[0])

def confirm_storage():
    preferable_responses = ['y', 'n']
   
    while True:
        first_response = input("ARE YOU SURE THIS IS HOW YOU ARE FEELING? (y/n): ").lower()
        if first_response not in preferable_responses:
            continue
        elif first_response == preferable_responses[1]:
            break

        second_response = input("ARE YOU ABSOLUTELY SURE?(y/n): ").lower()
        if second_response not in preferable_responses:
            continue
        elif second_response == preferable_responses[1]:
            break

        third_response = input("THIS GENUINELY CANNOT BE UNDONE!(y/n): ").lower()
        if third_response not in preferable_responses:
            continue
        elif third_response == preferable_responses[1]:
            break

        return True
    
    return False

def list_moods():
    connection = sqlite3.connect(PATH_TO_DATABASE)
    cursor = connection.cursor()

    result = cursor.execute("SELECT * FROM mood")

    headers = []
    for header in cursor.description:
        headers.append(header[0])

    table = []
    for data in result.fetchall():
        table.append(list(data))

    return tabulate(table, headers, tablefmt = "outline")

def purge_database():
    confirm = input("WARNING: ALL DATA WILL BE DELETED!: TYPE OUT 'I UNDERSTAND': ")

    if confirm.lower() == "i understand":
        connection = sqlite3.connect(PATH_TO_DATABASE)
        connection.cursor().execute("DROP TABLE mood")




