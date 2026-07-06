from datetime import datetime
import uuid

class Contact:

    def __init__(self, first_name: str, last_name: str,  phone_number: str, contact_id: str = None, email: str = None, company: str = None, job_title: str = None, city:str = None, date: datetime = None):
        self.contact_id = contact_id if contact_id else str(uuid.uuid4())
        self.first_name = first_name
        self.last_name = last_name
        self.phone_number  = phone_number
        self.email = email
        self.company = company
        self.job_title = job_title
        self.city = city
        self.date = date

    def __str__(self):
        return f"Contact ID: {self.contact_id} | First Name: {self.first_name} | Last Name: {self.last_name} | Phone Number: {self.phone_number} | Email: {self.email} | Company: {self.company} | Job Title: {self.job_title} | City: {self.city} | Date: {self.date}"
    
    def display_contact(self):
        print(self)
    
    def to_dict(self):
        return {
            "first_name": self.first_name,
            "last_name": self.last_name,
            "phone_number": self.phone_number,
            "contact_id": self.contact_id,
            "email": self.email,
            "company": self.company,
            "job_title": self.job_title,
            "city": self.city,
            "date": self.date
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(data["first_name"], data["last_name"], data["phone_number"], data["contact_id"], data["email"], data["company"], data["job_title"], data["city"], data["date"])
    
