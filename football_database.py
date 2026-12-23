import sqlite3
import csv

def create_database():
   

    connection = sqlite3.connect("football.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS players (
        name TEXT PRIMARY KEY NOT NULL,
        position TEXT NOT NULL,
        minutes INTEGER NOT NULL,
        goals INTEGER NOT NULL,
        assists INTEGER NOT NULL);
    """)

    connection.commit()

    connection.close()

def add_player(name, position, minutes, goals, assists):

    connection= sqlite3.connect("football.db")

    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO players(name,position,minutes,goals,assists)
            VALUES(?,?,?,?,?)
            """, (name,position,minutes,goals,assists))
        

        connection.commit()
        print(f"{name} successfully added!")
    except sqlite3.IntegrityError:
        print(f"{name} could not be added: database constraint violated.")

    finally:

        connection.close()


def import_players(filename):
    with open(filename,"r") as file:
        reader= csv.DictReader(file)
        
        for row in reader:

            name=row["name"].strip()
            position=row["position"].strip()
            minutes=int(row["minutes"])
            goals=int(row["goals"])
            assists=int(row["assists"])

            add_player(name,position,minutes,goals,assists)

if __name__ == "__main__":
    create_database()
    import_players("players.csv")
    
