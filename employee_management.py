"""
Employee Management System
Created by: Nisha Singh

Features:
- Add Employee
- View Employee
- Search Employee
- Update Employee
- Delete Employee
- File Saving System
"""

import random
import random

employees = []

# Load previous data if file exists
try:
    with open("employees.txt", "r") as file:
        lines = file.readlines()

        for line in lines:
            data = line.strip().split(",")

            employee = {
                "id": random.randint(1000, 9999),
                "name": data[0],
                "age": data[1],
                "department": data[2]
            }

            employees.append(employee)

except FileNotFoundError:
    pass


def save_data():
    with open("employees.txt", "w") as file:
        for emp in employees:
            file.write(
                emp["name"] + "," +
                emp["age"] + "," +
                emp["department"] + "\n"
            )


while True:
    print("\n===== Employee Management System =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Delete Employee")
    print("5. Update Employee")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter employee name: ")
        age = input("Enter employee age: ")
        department = input("Enter department: ")

        employee = {
            "id": random.randint(1000, 9999),
            "name": name,
            "age": age,
            "department": department
        }

        employees.append(employee)
        save_data()

        print(name, "added successfully!")

    elif choice == "2":
        print("\nEmployee List:")

        if len(employees) == 0:
            print("No employees found.")

        else:
            for emp in employees:
                print("----------------")
                print("ID:", emp["id"])
                print("Name:", emp["name"])
                print("Age:", emp["age"])
                print("Department:", emp["department"])

    elif choice == "3":
        search_name = input("Enter employee name to search: ")

        found = False

        for emp in employees:
            if emp["name"].lower() == search_name.lower():
                print("\nEmployee Found!")
                print("ID:", emp["id"])
                print("Name:", emp["name"])
                print("Age:", emp["age"])
                print("Department:", emp["department"])
                found = True

        if found == False:
            print("Employee not found.")

    elif choice == "4":
        delete_name = input("Enter employee name to delete: ")

        found = False

        for emp in employees:
            if emp["name"].lower() == delete_name.lower():
                employees.remove(emp)
                save_data()

                print(delete_name, "deleted successfully!")
                found = True
                break

        if found == False:
            print("Employee not found.")

    elif choice == "5":
        update_name = input("Enter employee name to update: ")

        found = False

        for emp in employees:
            if emp["name"].lower() == update_name.lower():

                new_age = input("Enter new age: ")
                new_department = input("Enter new department: ")

                emp["age"] = new_age
                emp["department"] = new_department

                save_data()

                print("Employee updated successfully!")
                found = True
                break

        if found == False:
            print("Employee not found.")

    elif choice == "6":
        print("Data saved successfully!")
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")