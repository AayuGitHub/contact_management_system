import uuid
import sqlite3
from datetime import datetime
from Database import Database
from Contact import Contact

class Contact_Manager:

    def __init__(self, db: Database):
        self.db = db
        self.cursor = db.cursor
        self.connection = db.connection

    def add_contact(self, first_name: str, last_name: str, phone: str, email: str, company: str, job_title: str, city: str):

        contact_id = str(uuid.uuid4())
        created_at = datetime.now().strftime("%d-%m-%Y")

        try:
            self.cursor.execute("""
                    INSERT INTO contacts (contact_id, first_name, last_name, phone, email, company, job_title, city, created_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)        
                """), (contact_id, first_name, last_name, phone, email, company, job_title, city, created_at)
            self.connection.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def view_contacts(self):

        self.cursor.execute("""
                SELECT * from contacts ORDER BY first_name ASC
        """)
        rows = self.cursor.fetchall()

        if not rows:
            return []
        
        contacts = []
        for row in rows:
            contact = Contact(
                contact_id = row[0],
                first_name=row[1],
                last_name=row[2],
                phone_number=row[3],
                email=row[4],
                company=row[5],
                job_title=row[6],
                city=row[7],
                date=row[8]
            )
            contacts.append(contact)
        
        return contacts 
    
    def search_contact(self, contact_id: str):

        self.cursor.execute(f"SELECT * from contacts where contact_id=?")
        row = self.cursor.fetchone()

        if not row:
            return []
        
        contact = Contact(contact_id=row[0],
                          first_name=row[1],
                          last_name=row[2],
                          phone_number=row[3],
                          email=row[4],
                          company=row[5],
                          job_title=row[6],
                          city=row[7],
                          date=row[8]    
                        )
        return contact
    
    def update_contact(self, contact_id: str, first_name: str=None, last_name: str=None, phone: str=None, email: str=None, company: str=None, job_title: str=None, city: str=None):

        contact = self.search_contact(contact_id=contact_id)
        if not contact:
            return False
        else:
            try:
                self.cursor.execute("""
                    UPDATE contacts
                    SET first_name = COALESCE(?, first_name),
                    last_name = COALESCE(?, last_name),
                    phone = COALESCE(?, phone),
                    email = COALESCE(?, email),
                    company = COALESCE(?, company),
                    job_title = COALESCE(?, job_title),
                    city = COALESEC(?, city)
                WHERE contact_id = ?
            """, (first_name, last_name, phone, email, company, job_title, city, contact_id))
            
                self.connection.commit()
                return True
            except sqlite3.Error:
                return False

    