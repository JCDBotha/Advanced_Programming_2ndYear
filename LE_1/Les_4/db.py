# Maak verbinding met API en skep 'n eenvoudige CRUD API vir gebruikers met FastAPI en SQLite.
# Connect to the API and create a simple CRUD API for users with FastAPI and SQLite.
import sqlite3

DATABASE_NAAM = "database.db"

def kry_verbinding():
    verbinding = sqlite3.connect(DATABASE_NAAM)
    verbinding.row_factory = sqlite3.Row  # Laat kolomme by naam lees
    return verbinding

def skep_tabel():
    verbinding = kry_verbinding()
    verbinding.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE, 
            hashed_password TEXT NOT NULL) 
    """)

    # Let op: e-pos moet uniek wees, verhoed dat dieselfde e-posadres vir verskeie gebruikers gebruik word
    # gehashte wagwoord vir authentication

    
    verbinding.commit()
    verbinding.close()
