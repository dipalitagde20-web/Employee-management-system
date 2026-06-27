import mysql.connector

# DB Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="database"
)

cursor = conn.cursor()

def show_data():
    print("\n--- Employee Table Data ---")
    cursor.execute("SELECT * FROM employee")
    rows = cursor.fetchall()
    
    if len(rows) == 0:
        print("No data found")
    else:
        for row in rows:
            print(f"SR: {row[0]}, Name: {row[1]}, Address: {row[2]}, City: {row[3]}")

def insert_data():
    name = input("Enter Name: ")
    Address = input("Enter Address: ")
    city = input("Enter City: ")
    
    sql = "INSERT INTO employee (name, address, city) VALUES (%s, %s, %s)"
    values = (name, Address, city)
    
    cursor.execute(sql, values)
    conn.commit()
    print("✅ Record Inserted Successfully")

def update_data():
    sr = int(input("Enter SR to update: "))
    name = input("Enter New Name: ")
    age = int(input("Enter New Address: "))
    city = input("Enter New City: ")
    
    sql = "UPDATE employee SET name=%s, age=%s, city=%s WHERE sr=%s"
    values = (name, address, city, sr)
    
    cursor.execute(sql, values)
    conn.commit()
    
    if cursor.rowcount > 0:
        print("✅ Record Updated Successfully")
    else:
        print("❌ Record Not Found")

def delete_data():
    sr = int(input("Enter SR to delete: "))
    
    sql = "DELETE FROM employee WHERE sr=%s"
    cursor.execute(sql, (sr,))
    conn.commit()
    
    if cursor.rowcount > 0:
        print("✅ Record Deleted Successfully")
    else:
        print("❌ Record Not Found")

# Main Program Loop
while True:
    show_data()
    
    print("\nWhat do you want to do?")
    print("1. Insert")
    print("2. Update")
    print("3. Delete")
    print("4. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == '1':
        insert_data()
    elif choice == '2':
        update_data()
    elif choice == '3':
        delete_data()
    elif choice == '4':
        print("Exiting program...")
        break
    else:
        print("Invalid choice")

# Close connection
cursor.close()
conn.close()