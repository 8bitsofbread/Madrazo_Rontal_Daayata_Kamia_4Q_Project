import sqlite3
import re
from datetime import datetime

def add_student(): #Add student to table
    print("\n--- 1. Add Student ---")

    student_id = input("Student ID (20YY-XXX): ").strip()
    if not re.match(r"^20\d{2}-\d{3}$", student_id):
        print("\nWrong format! Use 20YY-XXX.")
        return
    
    with sqlite3.connect("students.db") as db:
        c = db.cursor()

        c.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        if c.fetchone():
            print("\nID already exists!")
            return

        first_name = input("First Name: ").strip().title()
        middle_name = input("Middle Name: ").strip().title()
        last_name = input("Last Name: ").strip().title()

        section = input("Section: ").strip().title()
        if not re.match(r"^(Dahlia|Kamia|Rosal|Sampaguita)$", section):
            print("\nWrong format! Use choices above")
            return

        gender = input("Gender (Male, Female, Others): ").strip().title()
        if not re.match(r"^(Male|Female|Others)$", gender):
            print("\nWrong Format! Use choices.")
            return

        birthdate = input("Birthdate (MM/DD/YYYY): ").strip()
        try:
            datetime.strptime(birthdate, "%m/%d/%Y")
        except:
            print("\nWrong format! Use MM/DD/YYYY or Invalid Date.")
            return

        place_of_birth = input("Place of Birth: ").strip().upper()

        email_address = input("Email: ").strip()
        if not re.match(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}(\.[A-Za-z]{2,})*$", email_address):
            print("\nInvalid Email! ")
            return

        contact_number = input("Phone# (+639 or 09): ").strip()
        if not re.match(r"^(\+639\d{9}|09\d{9})$", contact_number):
            print("Wrong Format! Use Philippine Number. ")
            return

        league_color = input("League Color: (Red, Blue, Yellow, or Green): ").strip().title()
        if not re.match(r"^(Red|Yellow|Green|Blue)$", league_color):
            print("Wrong Format! Use Red, Blue, Yellow, or Green. ")
            return

        try:
            c.execute("""
                INSERT INTO students (
                    id,
                    first_name,
                    middle_name,
                    last_name,
                    gender,
                    birthdate,
                    place_of_birth,
                    email_address,
                    contact_number,
                    section,
                    league_color
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                student_id,
                first_name,
                middle_name,
                last_name,
                gender,
                birthdate,
                place_of_birth,
                email_address,
                contact_number,
                section,
                league_color
            ))

            db.commit()
            print("\nStudent Saved Successfully!")

        except sqlite3.IntegrityError:
            print("\nDatabase error: ID already exists or constraint failed.")
            

def view_students(): #View table of students
    print("\n--- 2. View Students ---")

    with sqlite3.connect("students.db") as db:
        c = db.cursor()
        c.execute("SELECT * FROM students")
        rows = c.fetchall()
    
    if not rows: 
        print("Empty.")
    else:
        for r in rows:
            print(f"{r[0]}. {r[1]}  {r[2]}  {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | {r[8]} | {r[9]} | {r[10]}")
    
def update_student(): #Update values in table
    view_students()
    print("\n--- 3. Update Student ---")

    rid = input("Student ID to update: ").strip()
    if not re.match(r"^20\d{2}-\d{3}$", rid):
        print("\nWrong format! Use 20YY-XXX.")
        return

    with sqlite3.connect("students.db") as db:
        c = db.cursor()

        c.execute("SELECT * FROM students WHERE id = ?", (rid,))
        current = c.fetchone()

        if not current:
            print("\nStudent Not found")
            return

        print("\nPress Enter to keep current value.\n")

        fname = input("First Name: ").strip().title() or current[1]
        mname = input("Middle Name: ").strip().title() or current[2]
        lname = input("Last Name: ").strip().title() or current[3]

        sect = input("Section: ").strip().title() or current[9]
        if not re.match(r"^(Dahlia|Kamia|Rosal|Sampaguita)$", sect):
            print("\nWrong format! Use choices above. ")
            return

        gend = input("Gender (Male, Female, Others): ").strip().title() or current[4]
        if not re.match(r"^(Male|Female|Others)$", gend):
            print("\nWrong Format! Use choices above. ")
            return

        bdate = input("Birthdate (MM/DD/YYYY): ").strip() or current[5]
        try:
            datetime.strptime(bdate, "%m/%d/%Y")
        except:
            print("\nWrong format! Use MM/DD/YYYY or Invalid Date.")
            return

        birth_loc = input("Place of Birth: ").strip().upper() or current[6]

        email = input("Email: ").strip() or current[7]
        if not re.match(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}(\.[A-Za-z]{2,})*$", email):
            print("\nInvalid Email! ")
            return

        phone_num = input("Phone# (+639 or 09): ").strip() or current[8]
        if not re.match(r"^(\+639\d{9}|09\d{9})$", phone_num):
            print("Wrong Format! Use Philippine Number. ")
            return

        lg_color = input("League Color: (Red, Blue, Yellow, or Green): ").strip().title() or current[10]
        if not re.match(r"^(Red|Yellow|Green|Blue)$", lg_color):
            print("Wrong Format! Use Red, Blue, Yellow, or Green. ")
            return

        c.execute("""
            UPDATE students SET
                section = ?,
                first_name = ?,
                middle_name = ?,
                last_name = ?,
                gender = ?,
                birthdate = ?,
                place_of_birth = ?,
                email_address = ?,
                contact_number = ?,
                league_color = ?
            WHERE id = ?
        """, (
            sect,
            fname,
            mname,
            lname,
            gend,
            bdate,
            birth_loc,
            email,
            phone_num,
            lg_color,
            rid
        ))

        db.commit()
        print("\nUpdated! ")

def delete_student(): #Deletes students in table
    with sqlite3.connect("students.db") as db:
        c = db.cursor()

        view_students()
        print("\n--- 4. Delete Student ---")

        rid = input("Student ID to delete: ").strip()

        c.execute("SELECT * FROM students WHERE id = ?", (rid,))
        if not c.fetchone():
            print("\nStudent not found.")
            return

        c.execute("DELETE FROM students WHERE id = ?", (rid,))
        db.commit()

        print("\nDeleted! ")

while True:
    print("\n==========Student Information System==========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")
    opt = input("\nChoice: ")
    
    if opt == "1": add_student()
    elif opt == "2": view_students()
    elif opt == "3": update_student()
    elif opt == "4": delete_student()
    elif opt == "5": break
    else: print("Invalid choice.")