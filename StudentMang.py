# Name:Nikhil Ughade
# Enrollment:0157CS231122
# Batch:Batch - 6 (MTF) 
# Batch Time:  12:10 PM


# Student Management System
# work flow-->

''' student choose any of the 6 option listed
    student register by entering their data/info
    then using the login option the user login
    after login user can view their profile
    user has the option to update the profile
    and simply log out  
'''
students = {}  # Dictionary to store all students: {username: {info}}
current_user = None  # global variable to keep a track of userlogin for login/update/view profile function 


def register():
    print("\n===== STUDENT REGISTRATION =====")
    # using strip method to remove traling and leading spaces
    username = input("Enter Username: ").strip()
    
    if username in students:
        print("Username already exists! plz try again .")
        return

    password = input("Enter Password: ").strip()
    name = input("Enter Full Name: ").strip()
    age = input("Enter Age: ").strip()
    gender = input("Enter Gender: ").strip()
    email = input("Enter Email: ").strip()
    phone = input("Enter Phone Number: ").strip()
    college = input("Enter College: ").strip()
    branch = input("Enter Branch: ").strip()
    roll_no = input("Enter Roll Number: ").strip()
    year = input("Enter Year of Admission: ").strip()


    # Storing register's data in dictionary named students
    students[username] = {
        "password": password,
        "name": name,
        "age": age,
        "gender": gender,
        "email": email,
        "phone": phone,
        "college": college,
        "branch": branch,
        "roll_no": roll_no,
        "year": year,
    }

    print(f"\nRegistration successful for {name}!\n")


def login():
    global current_user
    print("\n<-----  STUDENT LOGIN ------>")
    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()

    if username in students and students[username]["password"] == password:
        current_user = username
        print(f"\n Welcome, {students[username]['name']}!\n")
    else:
        print(" Invalid username or password!\n")


def show_profile():
    if current_user is None:
        print("Please login first to view your profile.\n")
        return

    print("\n<----- STUDENT PROFILE ------>")
    studentData = students[current_user]
    for key, value in studentData.items():
        if key != "password":
            print(f"{key.capitalize()}: {value}")
    print()


def update_profile():
    if current_user is None:
        print(" Please login first to update your profile.\n")
        return
    
    studentData = students[current_user]  # point to same memory location/object
    print("\n<----- UPDATE PROFILE ------>")
    print("Leave blank to keep old value.\n")

    for field in studentData:
        if field == "password":
            continue
        new_value = input(f"Enter new {field.capitalize()} ({studentData[field]}): ").strip()
        if new_value:
            studentData[field] = new_value

    print("\n Profile updated successfully!\n")


def logout():
    global current_user
    if current_user:
        print(f"{students[current_user]['name']} has logged out.\n")
        current_user = None
    else:
        print(" No user is currently logged in.\n")


def main():
    while True:
        print("<-----  STUDENT MANAGEMENT SYSTEM ----->")
        print("1. Register")
        print("2. Login")
        print("3. Show Profile")
        print("4. Update Profile")
        print("5. Logout")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            show_profile()
        elif choice == "4":
            update_profile()
        elif choice == "5":
            logout()
        elif choice == "6":
            print(" Exiting system. Goodbye!")
            break
        else:
            print(" Invalid choice. Please try again.\n")


# Run the system
main()