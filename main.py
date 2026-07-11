from Contact_Manager import Contact_Manager
from Database import Database

db = Database()
contactManager = Contact_Manager(db)

while True:

    print("\n=====================================")
    print("\n     Contact Management System       ")
    print("\n=====================================")
    print("\n1. Add Contact")
    print("\n2. View All Contacts")
    print("\n3. Search Contact")
    print("\n4. Update Contact")
    print("\n5. Delete Contact")
    print("\n6. Filter Contacts")
    print("\n7. Sort Contacts")
    print("\n8. Contact Statistics")
    print("\n9. Exit")

    choice = input("\nPlease enter option (1-9): ")

    if choice == "1":
        first_name = ""
        while first_name == "":
            first_name = input("\nEnter the First name of the contact: ")
        
        last_name = ""
        while last_name == "":
            last_name = input("\nEnter the Last name of the contact: ")

        phone_number = "";
        while phone_number == "":
            phone_number = input("\nEnter the phone number of the contact: ")
        
        email = ""
        while email == "":
            email = input("\nEnter the email of the contact: ")

        company = ""
        while company == "":
            company = input("\nEnter the company name of the contact: ")
        
        job_title = ""
        while job_title == "":
            job_title = input("\nEnter the job title of the contact: ")

        city = ""
        while city == "":
            city = input("\nEnter the city of the contact: ")

        contact = contactManager.add_contact(
            first_name=first_name,
            last_name=last_name,
            phone=phone_number,
            email=email,
            company=company,
            job_title=job_title,
            city=city
        )

        if contact:
            print(f"Contact {first_name} added successfully!")
        else:
            print(f"Contact {first_name} can't be added, please try again!")
        
    elif choice == "2":

        contacts = contactManager.view_contacts()

        if not contacts:
            print("No contacts exist yet. Start adding it using option 1.")
        else:
            for contact in contacts:
                print("\nContacts and their details: ")
                print("\n------------------------------------")
                print(f"\nContact ID : {contact.contact_id}")
                print(f"\nName : {contact.first_name} {contact.last_name}")
                print(f"\nPhone : {contact.phone_number}")
                print(f"\nEmail : {contact.email}")
                print(f"\nCompany : {contact.company}")
                print(f"\nCity : {contact.city}")
                print("\n------------------------------------")

    elif choice == "3":

        print("Please enter either of Contact ID, First Name, Last Name, Phone Number or email using which you want to search particular contact details: ")

        contact_id = input("\nEnter the contact ID using which you want to search a contact (Keep it blank to skip it): ").strip()

        first_name = input("\nEnter the First Name using which you want to search a contact (Keep it blank to skip it): ").strip()

        last_name = input("\nEnter the Last Name using which you want to search a contact (Keep it blank to skip it): ").strip()

        phone_number = input("\nEnter the Phone number using which you want to search a contact (Keep it blank to skip it): ").strip()

        email = input("\nEnter the Email using which you want to search a contact (Keep it blank to skip it): ").strip()

        search_contact = contactManager.search_contact(
            contact_id=contact_id,
            first_name=first_name,
            last_name=last_name,
            phone_number=phone_number,
            email=email
        )

        if not search_contact:
            print("No contact details found. Please add it using ")
        else:
            print("\nSearched contact details: ")
            print("\nContacts and their details: ")
            print("\n------------------------------------")
            print(f"\nContact ID : {search_contact.contact_id}")
            print(f"\nName : {search_contact.first_name} + {search_contact.last_name}")
            print(f"\nPhone : {search_contact.phone_number}")
            print(f"\nEmail : {search_contact.email}")
            print(f"\nCompany : {search_contact.company}")
            print(f"\nCity : {search_contact.city}")
            print("\n------------------------------------")
    
    elif choice == "4":

        contact_id = ""
        while contact_id == "":
            contact_id = input("Please enter the contact Id of the one which you wannt to update: ").strip()
        
        first_name = input(f"\nEnter the updated First Name for the contact ID {contact_id} (Keep it blank to skip it): ").strip()

        last_name = input(f"\nEnter the updated Last Name for the contact ID {contact_id} (Keep it blank to skip it): ").strip()

        phone_number = input(f"\nEnter the updated Phone Number for the contact ID {contact_id} (Keep it blank to skip it): ").strip()

        email = input(f"\nEnter the updated Email for the contact ID {contact_id} (Keep it blank to skip it): ").strip()

        company = input(f"\nEnter the updated Company for the contact ID {contact_id} (Keep it blank to skip it): ").strip()

        job_title = input(f"\nEnter the updated Job Title for the contact ID {contact_id} (Keep it blank to skip it): ").strip()

        city = input(f"\nEnter the updated City for the contact ID {contact_id} (Keep it blank to skip it): ").strip()

        updated_contact = contactManager.update_contact(
            contact_id=contact_id,
            first_name=first_name,
            last_name=last_name,
            phone=phone_number,
            email=email,
            company=company,
            job_title=job_title,
            city=city
        )

        if updated_contact:
            print(f"Details have been updated for {contact_id}")
        else:
            print(f"{contact_id} doesn't exist; please add contact first!")
    
    elif choice == "5":

        contact_id = ""
        while contact_id == "":
            contact_id = input("Please enter the contact Id of the one which you wannt to delete: ").strip()
        
        surety = input(f"Are you sure you want to delete this contact: {contact_id}? (Y/N): ").strip()

        if surety.lower() == "y":
            deleted = contactManager.delete_contact(contact_id=contact_id)
            if deleted:
                print(f"\nContact {contact_id} deleted successfully!")
            else:
                print(f"\n{contact_id} doesn't exist; nothing to delete.")
        elif surety.lower() == "n":
            print(f"\nNot deleting contact {contact_id}")
        
    elif choice == "6":
        
        print("\nA. Company")
        print("\nB. City")
        print("\nC. Job Title")
        option = input("Please select which filter you want to apply from above (A, B or C): ").strip()

        if option == "A":
            company = ""
            while company == "":
                company = input("Please enter the name of company of which you want to see all contacts: ").strip()
            
            company_contacts = contactManager.filter_contacts(
                company=company
            )

            print(f"\nShow all contacts at {company}:")
            for company_contact in company_contacts:
                print("\n------------------------------------")
                print(f"\nContact ID : {company_contact.contact_id}")
                print(f"\nName : {company_contact.first_name} + {company_contact.last_name}")
                print(f"\nPhone : {company_contact.phone_number}")
                print(f"\nEmail : {company_contact.email}")
                print(f"\nCompany : {company_contact.company}")
                print(f"\nCity : {company_contact.city}")
                print("\n------------------------------------")

        elif option == "B":
            city = ""
            while city == "":
                city = input("Please enter the name of city of which you want to see all contacts: ").strip()

            city_contacts = contactManager.filter_contacts(
                city=city
            )

            print(f"\nShow all contacts at {city}:")

            for city_contact in city_contacts:
                print("\n------------------------------------")
                print(f"\nContact ID : {city_contact.contact_id}")
                print(f"\nName : {city_contact.first_name} + {city_contact.last_name}")
                print(f"\nPhone : {city_contact.phone_number}")
                print(f"\nEmail : {city_contact.email}")
                print(f"\nCompany : {city_contact.company}")
                print(f"\nCity : {city_contact.city}")
                print("\n------------------------------------")

        elif option == "C":
            job_title = ""
            while job_title == "":
                job_title = input("Please enter the job title of which you want to see all contacts: ").strip()

            job_title_contacts = contactManager.filter_contacts(
                job_title=job_title
            )

            print(f"\nShow all contacts with Job Title: {job_title}:")

            for job_title_contact in job_title_contacts:
                print("\n------------------------------------")
                print(f"\nContact ID : {job_title_contact.contact_id}")
                print(f"\nName : {job_title_contact.first_name} + {job_title_contact.last_name}")
                print(f"\nPhone : {job_title_contact.phone_number}")
                print(f"\nEmail : {job_title_contact.email}")
                print(f"\nCompany : {job_title_contact.company}")
                print(f"\nCity : {job_title_contact.city}")
                print("\n------------------------------------")

        else:
            print("\n Invalid option. Please select from A, B or C!")
    
    elif choice == "7":
        print("\nA. First Name")
        print("\nB. Last Name")
        print("\nC. Company")
        print("\nD. Date Created")
        option = input("Please select how you want to sort from above (A, B, C or D): ").strip()

        if option == "A":
            
            direction = input("\n In Which direction (Ascending or Descending) you want to see sorted contacts? Answer (ASC/DESC): ").strip()

            sorted_first_name_contacts = contactManager.sort_contacts(first_name=True, direction=direction)

            print(f"\nShow all contacts with First Name sorted:")

            for sorted_first_name_contact in sorted_first_name_contacts:
                print("\n------------------------------------")
                print(f"\nContact ID : {sorted_first_name_contact.contact_id}")
                print(f"\nName : {sorted_first_name_contact.first_name} + {sorted_first_name_contact.last_name}")
                print(f"\nPhone : {sorted_first_name_contact.phone_number}")
                print(f"\nEmail : {sorted_first_name_contact.email}")
                print(f"\nCompany : {sorted_first_name_contact.company}")
                print(f"\nCity : {sorted_first_name_contact.city}")
                print("\n------------------------------------")

        elif option == "B":
            
            direction = input("\n In Which direction (Ascending or Descending) you want to see sorted contacts? Answer (ASC/DESC): ").strip()

            sorted_last_name_contacts = contactManager.sort_contacts(last_name=True, direction=direction)

            print(f"\nShow all contacts with Last Name sorted:")

            for sorted_last_name_contact in sorted_last_name_contacts:
                print("\n------------------------------------")
                print(f"\nContact ID : {sorted_last_name_contact.contact_id}")
                print(f"\nName : {sorted_last_name_contact.first_name} + {sorted_last_name_contact.last_name}")
                print(f"\nPhone : {sorted_last_name_contact.phone_number}")
                print(f"\nEmail : {sorted_last_name_contact.email}")
                print(f"\nCompany : {sorted_last_name_contact.company}")
                print(f"\nCity : {sorted_last_name_contact.city}")
                print("\n------------------------------------")
        
        elif option == "C":

            direction = input("\n In Which direction (Ascending or Descending) you want to see sorted contacts? Answer (ASC/DESC): ").strip()

            sorted_company_contacts = contactManager.sort_contacts(company=True, direction=direction)

            print(f"\nShow all contacts with company sorted:")

            for sorted_company_contact in sorted_company_contacts:
                print("\n------------------------------------")
                print(f"\nContact ID : {sorted_company_contact.contact_id}")
                print(f"\nName : {sorted_company_contact.first_name} + {sorted_company_contact.last_name}")
                print(f"\nPhone : {sorted_company_contact.phone_number}")
                print(f"\nEmail : {sorted_company_contact.email}")
                print(f"\nCompany : {sorted_company_contact.company}")
                print(f"\nCity : {sorted_company_contact.city}")
                print("\n------------------------------------")
        
        elif option == "D":

            direction = input("\n In Which direction (Ascending or Descending) you want to see sorted contacts? Answer (ASC/DESC): ").strip()

            sorted_date_created_contacts = contactManager.sort_contacts(date=True, direction=direction)

            print(f"\nShow all contacts with date sorted:")

            for sorted_date_created_contact in sorted_date_created_contacts:
                print("\n------------------------------------")
                print(f"\nContact ID : {sorted_date_created_contact.contact_id}")
                print(f"\nName : {sorted_date_created_contact.first_name} + {sorted_date_created_contact.last_name}")
                print(f"\nPhone : {sorted_date_created_contact.phone_number}")
                print(f"\nEmail : {sorted_date_created_contact.email}")
                print(f"\nCompany : {sorted_date_created_contact.company}")
                print(f"\nCity : {sorted_date_created_contact.city}")
                print("\n------------------------------------")

        else:
            print("\nInvalid option. Please select from A, B, C or D!")
    
    elif choice == "8":

        contact_stats = contactManager.contact_statistics()

        print("\nContact Statistics: ")
        print(f"\nTotal Contacts: {contact_stats['contacts']}")
        print(f"\nCompanies: {contact_stats['companies']}")
        print(f"\nCities: {contact_stats['cities']}")
        print(f"\nNewest: {contact_stats['newest_contact']}")
        print(f"\nOldest: {contact_stats['oldest_contact']}")
    
    elif choice == "9":
        print("\nExiting the app, Good Byee!")
        break
    else:
        print("\nInvalid option, please select options from (1-9).")

