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
        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        try:
            self.cursor.execute("""
                    INSERT INTO contacts (contact_id, first_name, last_name, phone, email, company, job_title, city, created_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (contact_id, first_name, last_name, phone, email, company, job_title, city, created_at))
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
    
    def search_contact(self, contact_id: str=None, first_name: str = None, last_name: str = None, phone_number: str = None, email: str = None):

        contact = None

        if contact_id:
            self.cursor.execute("SELECT * FROM contacts WHERE contact_id=?", (contact_id,))
            contact = self.cursor.fetchone()

        elif first_name:
            self.cursor.execute("SELECT * FROM contacts WHERE first_name=?", (first_name,))
            contact = self.cursor.fetchone()

        elif last_name:
            self.cursor.execute("SELECT * FROM contacts WHERE last_name=?", (last_name,))
            contact = self.cursor.fetchone()

        elif phone_number:
            self.cursor.execute("SELECT * FROM contacts WHERE phone=?", (phone_number,))
            contact = self.cursor.fetchone()

        elif email:
            self.cursor.execute("SELECT * FROM contacts WHERE email=?", (email,))
            contact = self.cursor.fetchone()

        if not contact:
            return []
        
        contact = Contact(contact_id=contact[0],
                          first_name=contact[1],
                          last_name=contact[2],
                          phone_number=contact[3],
                          email=contact[4],
                          company=contact[5],
                          job_title=contact[6],
                          city=contact[7],
                          date=contact[8]    
                        )
        return contact
    
    def update_contact(self, contact_id: str, first_name: str=None, last_name: str=None, phone: str=None, email: str=None, company: str=None, job_title: str=None, city: str=None):

        contact = self.search_contact(contact_id=contact_id)
        if not contact:
            return False
        else:
            first_name = first_name or None
            last_name = last_name or None
            phone = phone or None
            email = email or None
            company = company or None
            job_title = job_title or None
            city = city or None
            try:
                self.cursor.execute("""
                    UPDATE contacts
                    SET first_name = COALESCE(?, first_name),
                    last_name = COALESCE(?, last_name),
                    phone = COALESCE(?, phone),
                    email = COALESCE(?, email),
                    company = COALESCE(?, company),
                    job_title = COALESCE(?, job_title),
                    city = COALESCE(?, city)
                WHERE contact_id = ?
            """, (first_name, last_name, phone, email, company, job_title, city, contact_id))
            
                self.connection.commit()
                return True
            except sqlite3.Error:
                return False
            
    def delete_contact(self, contact_id):

        contact = self.search_contact(contact_id=contact_id)
        if not contact:
            return False

        self.cursor.execute("DELETE FROM contacts WHERE contact_id = ?", (contact_id,))
        self.connection.commit()
        return True
    
    def filter_contacts(self, company: str = None, city: str = None, job_title: str = None):

        if company is not None:
            self.cursor.execute("SELECT * FROM contacts WHERE company = ?", (company,))
            rows = self.cursor.fetchall()

            if not rows:
                return []

            company_contacts = []
            for row in rows:
                company_contact = Contact(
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
                company_contacts.append(company_contact)
            return company_contacts
        
        elif city is not None:
            self.cursor.execute("SELECT * FROM contacts WHERE city = ?", (city,))
            rows = self.cursor.fetchall()

            if not rows:
                return []

            city_contacts = []
            for row in rows:
                city_contact = Contact(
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
                city_contacts.append(city_contact)
            return city_contacts
        
        elif job_title is not None:
            self.cursor.execute("SELECT * FROM contacts WHERE job_title = ?", (job_title,))
            rows = self.cursor.fetchall()

            if not rows:
                return []

            job_title_contacts = []
            for row in rows:
                job_title_contact = Contact(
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
                job_title_contacts.append(job_title_contact)
            return job_title_contacts
        
    def sort_contacts(self, first_name: bool = False, last_name: bool = None, company : bool = None, date: bool = None, direction: str = "ASC"):

        self.cursor.execute("SELECT * FROM contacts")
        rows = self.cursor.fetchall()

        if not rows:
            return []

        contacts = [
            Contact(
                contact_id=row[0],
                first_name=row[1],
                last_name=row[2],
                phone_number=row[3],
                email=row[4],
                company=row[5],
                job_title=row[6],
                city=row[7],
                date=row[8]
            )
            for row in rows
        ]

        reverse = direction == "DESC"

        if first_name:
            return sorted(contacts, key=lambda c: c.first_name, reverse=reverse)

        elif last_name:
            return sorted(contacts, key=lambda c: c.last_name, reverse=reverse)

        elif company:
            return sorted(contacts, key=lambda c: c.company, reverse=reverse)

        elif date:
            return sorted(contacts, key=lambda c: c.date, reverse=reverse)

        else:
            return contacts
        
    def contact_statistics(self):
        
        self.cursor.execute("SELECT COUNT(contact_id) FROM contacts")
        contact_result = self.cursor.fetchone()
        total_contacts = contact_result[0] if contact_result else 0

            
        self.cursor.execute("SELECT COUNT(DISTINCT company) FROM contacts")
        company_result = self.cursor.fetchone()
        total_companies = company_result[0] if company_result else 0

        self.cursor.execute("SELECT COUNT(DISTINCT city) FROM contacts")
        unique_city_count = self.cursor.fetchone()
        total_cities = unique_city_count[0] if unique_city_count else 0

        self.cursor.execute("SELECT * FROM contacts ORDER BY created_at DESC LIMIT 1")
        newest_row = self.cursor.fetchone()
        newest_contact = Contact(
            contact_id=newest_row[0],
            first_name=newest_row[1],
            last_name=newest_row[2],
            phone_number=newest_row[3],
            email=newest_row[4],
            company=newest_row[5],
            job_title=newest_row[6],
            city=newest_row[7],
            date=newest_row[8]
        ) if newest_row else None

        self.cursor.execute("SELECT * FROM contacts ORDER BY created_at ASC LIMIT 1")
        oldest_row = self.cursor.fetchone()
        oldest_contact = Contact(
            contact_id=oldest_row[0],
            first_name=oldest_row[1],
            last_name=oldest_row[2],
            phone_number=oldest_row[3],
            email=oldest_row[4],
            company=oldest_row[5],
            job_title=oldest_row[6],
            city=oldest_row[7],
            date=oldest_row[8]
        ) if oldest_row else None

        return {
            "contacts": total_contacts,
            "companies": total_companies,
            "cities": total_cities,
            "newest_contact": newest_contact,
            "oldest_contact": oldest_contact,
        }
    

        



            

        
        
