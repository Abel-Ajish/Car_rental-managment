import mysql.connector

mydbint = mysql.connector.connect(host='localhost', user='root', password='12345678')
mycursor = mydbint.cursor()

try:  # check if database exists or not, if not create a new database
    mycursor.execute("CREATE DATABASE car_rental")
    print("Database created successfully")
except:
    print("Database already exists")
mycursor.execute("USE car_rental")

try:  # check if table exists or not, if not create a new table
    mycursor.execute("CREATE TABLE IF NOT EXISTS car (car_no INT PRIMARY KEY, make VARCHAR(255), year INT, brand VARCHAR(255), price INT, qnty INT)")
    mycursor.execute("CREATE TABLE IF NOT EXISTS member (member_no INT PRIMARY KEY, name VARCHAR(255), phone VARCHAR(15), age INT, car_no INT)")
    print("Table created successfully")
except:
    print("Table already exists")


# option 0 (show cars available)
def show_cars_available():
    print("Show cars available")
    mycursor.execute("SELECT * FROM car_rental.car")
    result = mycursor.fetchall()
    if result:
        for row in result:
            print(row)
    else:
        print("No cars available in the database.")


# option 1 (add a new data) function to add a new member or car
def add_data():
    print("Add a new Data")
    print("1. Add a new member")
    print("2. Add a new car")
    print("3. Back to main menu")
    try:
        choice = int(input("Enter your choice: "))
    except:
        print("Invalid input. Please enter a number.")
        return

    if choice == 1:
        add_member()
    elif choice == 2:
        add_car()
    elif choice == 3:
        return
    else:
        print("Invalid choice")


def add_member():  # function to add a new member
    print("Add a new member")
    try:
        member_no = int(input("Enter member number: "))
        name = input("Enter member name: ")
        phone = input("Enter member phone number: ")
        age = int(input("Enter member age: "))
        car_no = int(input("Enter member car number (0 if none): "))
    except:
        print("Invalid input. Please enter valid numeric values.")
        return

    try:
        query = "INSERT INTO car_rental.member (member_no, name, phone, age, car_no) VALUES (%s, %s, %s, %s, %s)"
        val = (member_no, name, phone, age, car_no)
        mycursor.execute(query, val)
        mydbint.commit()
        print("Member added successfully")
    except:
        print("Error: Member number may already exist.")


def add_car():  # function to add a new car
    print("Add a new car")
    try:
        car_no = int(input("Enter car number: "))
        make = input("Enter car make: ")
        year = int(input("Enter car year: "))
        brand = input("Enter car brand: ")
        price = int(input("Enter price per day: "))
        qnty = int(input("Enter number of cars: "))
    except:
        print("Invalid input. Please enter valid numeric values.")
        return

    try:
        query = "INSERT INTO car_rental.car (car_no, make, year, brand, price, qnty) VALUES (%s, %s, %s, %s, %s, %s)"
        val = (car_no, make, year, brand, price, qnty)
        mycursor.execute(query, val)
        mydbint.commit()
        print("Car added successfully")
    except:
        print("Error: Car number may already exist.")


# option 2 (search) function to search for a member or car
def search():
    print("Search")
    print("1. Search for a member")
    print("2. Search for a car")
    print("3. Back to main menu")
    try:
        choice = int(input("Enter your choice: "))
    except:
        print("Invalid input. Please enter a number.")
        return

    if choice == 1:
        search_member()
    elif choice == 2:
        search_car()
    elif choice == 3:
        return
    else:
        print("Invalid choice")


def search_member():  # function to search for a member
    print("Search for a member")
    try:
        member_no = int(input("Enter member number: "))
    except:
        print("Invalid input. Please enter a number.")
        return

    query = "SELECT * FROM car_rental.member WHERE member_no = %s"
    val = (member_no,)
    mycursor.execute(query, val)
    result = mycursor.fetchone()
    if result:
        print("Member found:", result)
    else:
        print("Member not found")


def search_car():  # function to search for a car
    print("Search for a car")
    try:
        car_no = int(input("Enter car number: "))
    except:
        print("Invalid input. Please enter a number.")
        return

    query = "SELECT * FROM car_rental.car WHERE car_no = %s"
    val = (car_no,)
    mycursor.execute(query, val)
    result = mycursor.fetchone()
    if result:
        print("Car found:", result)
    else:
        print("Car not found")


# option 3 (rent a car) function to rent a car
def rent_car():
    print("Rent a car")
    try:
        member_no = int(input("Enter member number: "))
    except:
        print("Invalid input. Please enter a number.")
        return

    mycursor.execute("SELECT * FROM car_rental.member WHERE member_no = %s", (member_no,))  # checks whether user exists or not
    member_result = mycursor.fetchone()
    if member_result:
        print("Member verified successfully")
    else:
        print("Member does not exist. Please register first.")
        return

    try:
        car_no = int(input("Enter car number: "))
    except:
        print("Invalid input. Please enter a number.")
        return

    query = "SELECT * FROM car_rental.car WHERE car_no = %s"
    val = (car_no,)
    mycursor.execute(query, val)
    result = mycursor.fetchone()
    if result:
        print("Car found:", result)
        qnty = result[5]
        if qnty > 0:
            qnty -= 1
            mycursor.execute("UPDATE car_rental.car SET qnty = %s WHERE car_no = %s", (qnty, car_no))
            mycursor.execute("UPDATE car_rental.member SET car_no = %s WHERE member_no = %s", (car_no, member_no))
            mydbint.commit()
            print("Car rented successfully")
            print("Daily rental rate:", result[4])
        else:
            print("Car not available")
    else:
        print("Car not found")


# option 4 (return a car) function to return a car with bill
def return_car():
    print("Return a car")
    try:
        member_no = int(input("Enter member number: "))
        car_no = int(input("Enter car number: "))
    except:
        print("Invalid input. Please enter valid numeric values.")
        return

    query = "SELECT * FROM car_rental.member WHERE member_no = %s"
    val = (member_no,)
    mycursor.execute(query, val)
    member_result = mycursor.fetchone()
    if member_result:
        print("Member found:", member_result)
    else:
        print("Member not found")
        return

    if member_result[4] != car_no:
        print("This member has not rented car number", car_no)
        return

    query = "SELECT * FROM car_rental.car WHERE car_no = %s"
    val = (car_no,)
    mycursor.execute(query, val)
    car_result = mycursor.fetchone()
    if car_result:
        print("Car found:", car_result)
        try:
            days = int(input("Enter number of days rented: "))
            if days <= 0:
                print("Number of days must be greater than 0.")
                return
        except:
            print("Invalid input. Please enter a number.")
            return

        price = car_result[4]
        total_bill = price * days

        qnty = car_result[5] + 1
        mycursor.execute("UPDATE car_rental.car SET qnty = %s WHERE car_no = %s", (qnty, car_no))
        mycursor.execute("UPDATE car_rental.member SET car_no = %s WHERE member_no = %s", (0, member_no))
        mydbint.commit()

        print("--------------------------------")
        print("         CAR RENTAL BILL        ")
        print("--------------------------------")
        print("Member No.   :", member_result[0])
        print("Member Name  :", member_result[1])
        print("Car No.      :", car_result[0])
        print("Car Details  :", car_result[3], car_result[1], f"({car_result[2]})")
        print("Price / Day  :", price)
        print("Days Rented  :", days)
        print("--------------------------------")
        print("Total Amount :", total_bill)
        print("--------------------------------")
        print("Car returned successfully")
    else:
        print("Car not found")


# option 5 (update member details) function to update member details
def update_member():
    print("Update member details")
    try:
        member_no = int(input("Enter member number: "))
    except:
        print("Invalid input. Please enter a number.")
        return

    query = "SELECT * FROM car_rental.member WHERE member_no = %s"
    val = (member_no,)
    mycursor.execute(query, val)
    result = mycursor.fetchone()
    if result:
        print("Member found:", result)
        try:
            name = input("Enter new member name: ")
            phone = input("Enter new member phone number: ")
            age = int(input("Enter new member age: "))
            car_no = int(input("Enter new member car number: "))
        except:
            print("Invalid input. Please enter valid numeric values.")
            return

        query = "UPDATE car_rental.member SET name = %s, phone = %s, age = %s, car_no = %s WHERE member_no = %s"
        val = (name, phone, age, car_no, member_no)
        mycursor.execute(query, val)
        mydbint.commit()
        print("Member details updated successfully")
    else:
        print("Member not found")


# option 6 (delete a member) function to delete a member
def delete_member():
    print("Delete a member")
    try:
        member_no = int(input("Enter member number: "))
    except:
        print("Invalid input. Please enter a number.")
        return

    query = "SELECT * FROM car_rental.member WHERE member_no = %s"
    val = (member_no,)
    mycursor.execute(query, val)
    result = mycursor.fetchone()
    if result:
        print("Member found:", result)
        query = "DELETE FROM car_rental.member WHERE member_no = %s"
        val = (member_no,)
        mycursor.execute(query, val)
        mydbint.commit()
        print("Member deleted successfully")
    else:
        print("Member not found")


# option 7 (view reports) function to view reports
def view_reports():
    while True:
        print("View reports")
        print("1. View all members")
        print("2. View all cars")
        print("3. Back to main menu")
        try:
            choice = int(input("Enter your choice: "))
        except:
            print("Invalid input. Please enter a number.")
            continue

        if choice == 1:
            view_all_members()
            break
        elif choice == 2:
            view_all_cars()
            break
        elif choice == 3:
            break
        else:
            print("Invalid choice")


def view_all_members():  # function to view all members
    mycursor.execute("SELECT * FROM car_rental.member")
    result = mycursor.fetchall()
    if result:
        for row in result:
            print(row)
    else:
        print("No members found.")


def view_all_cars():  # function to view all cars
    mycursor.execute("SELECT * FROM car_rental.car")
    result = mycursor.fetchall()
    if result:
        for row in result:
            print(row)
    else:
        print("No cars found.")


# option 8 (exit) function to exit the program
def exit_program():
    print("Exiting the program")
    mycursor.close()
    mydbint.close()  # close the database connection


# main menu loop
while True:
    print("--------------------------------")
    print("Welcome to Car Rental Management System")
    print("Choose your option")
    print("--------------------------------")
    print("0. Show cars available")
    print("1. Add a new Data")
    print("2. Search")
    print("3. Rent a car")
    print("4. Return a car")
    print("5. Update member details")
    print("6. Delete a member")
    print("7. View reports")
    print("8. Exit")
    print("--------------------------------")
    try:
        choice = int(input("Enter your choice: "))
    except:
        print("Invalid input. Please enter a number.")
        continue

    print("You selected option:", choice)
    print("--------------------------------")

    if choice == 0:
        show_cars_available()
    elif choice == 1:
        add_data()
    elif choice == 2:
        search()
    elif choice == 3:
        rent_car()
    elif choice == 4:
        return_car()
    elif choice == 5:
        update_member()
    elif choice == 6:
        delete_member()
    elif choice == 7:
        view_reports()
    elif choice == 8:
        exit_program()
        break
    else:
        print("Invalid choice")