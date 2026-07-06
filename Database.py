import sqlite3
from datetime import datetime

class Database:

    def __init__(self, db_name: str = "contacts.db"):
        self.db_name = db_name
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self._create_table()

    def _create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS contacts (
                contact_id  TEXT     PRIMARY KEY,      
                first_name  TEXT     NOT NULL,   
                last_name   TEXT     NOT NULL,
                phone       TEXT     UNIQUE NOT NULL,
                email       TEXT     UNIQUE_NOT_NULL,
                company     TEXT     NOT NULL,
                job_title   TEXT     NOT NULL,
                city        TEXT     NOT NULL,
                created_at  TEXT     NOT NULL
            )
        """)
        self.connection.commit()

    def close(self):
        self.connection.close()
        print("\n[System] Database connection closed.")
        