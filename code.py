import os

doc_path = os.path.expanduser('~/Documents')

if not os.path.exists(doc_path):
    os.makedirs(doc_path)

while True:
    print("\n------Student Record Menu------")
    print("A. Register Student")
    print("B. Open Student Record")
    print("C. Exit")

    choice = input("Enter your choice [A / B / C]: ").strip().upper()

    if choice == 'A':
        stud_id = int(input("Enter Student no.: "))
        stud_fname = input("Enter Student Full Name: ").strip()
        stud_course = input("Enter Program: ").strip().upper()
        stud_age = int(input("Enter Age: "))
        
        
        while True:
            stud_gender = input("Enter Gender [M/F]: ").strip().upper()
            if stud_gender not in ['M', 'F']:
                print("Enter M or F only!")
            else:
                break
        
        stud_bday = input("Enter Birthdate [Day / Month / Year]:").strip()
        
        while True:
            stud_contnum = input("Enter Contact Number: ").strip()
            if stud_contnum.isdigit() and len(stud_contnum) == 11:
                stud_contnum = int(stud_contnum)
                break  
            else:
                print("Will only accept 11 digits.")
          
        saved_records = [
            f"Student No.: {stud_id}\n",
            f"Full Name: {stud_fname}.",
            f"Program: {stud_course}",
            f"Age: {stud_age}",
            f"Gender: {stud_gender}",
            f"Birthday: {stud_bday}",
            f"Contact No.: {stud_contnum}"
        ]
        
        record_path = os.path.join(doc_path, f"{stud_id}.txt")
        with open(record_path, "w") as f:
            for line in saved_records:
                f.write(line + "\n")

        print(f"Student record saved to {record_path}")

    elif choice == 'B':
        stud_id = int(input("Enter ID: "))
        record_path = os.path.join(doc_path, f"{stud_id}.txt")
        try:
            with open(record_path, "r") as f:
                print(f"\n------Student Record for ID {stud_id}------")
                for line in f:
                    print(line.strip())
        except FileNotFoundError:
            print(f"No record found for Student ID {stud_id}.")

    elif choice == 'C':
        print("Program Exiting...")
        break

    else:
        print("Invalid choice. Please select A, B, or C.")
