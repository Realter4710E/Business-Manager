import mysql.connector

# Database connection setup
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Rahul@12",  # enter your password here
        database="business_manager"
    )
def add_customer():
    name = input("Customer Name: ")
    phone = input("Phone: ")
    email = input("Email: ")
    address = input("Address: ")
    
    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO customers (name, phone, email, address) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (name, phone, email, address))
    conn.commit()
    print("Customer added successfully.")
    cursor.close()
    conn.close()

def list_customers():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, phone, email, address FROM customers")
    rows = cursor.fetchall()
    print("\nCustomers:")
    for row in rows:
        print(f"ID: {row[0]}, Name: {row[1]}, Phone: {row[2]}, Email: {row[3]}, Address: {row[4]}")
    cursor.close()
    conn.close()

def add_product():
    name = input("Product Name: ")
    description = input("Description: ")
    price = float(input("Price: "))
    stock = int(input("Stock Quantity: "))
    
    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO products (name, description, price, stock) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (name, description, price, stock))
    conn.commit()
    print("Product added successfully.")
    cursor.close()
    conn.close()

def list_products():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, description, price, stock FROM products")
    rows = cursor.fetchall()
    print("\nProducts:")
    for row in rows:
        print(f"ID: {row[0]}, Name: {row[1]}, Description: {row[2]}, Price: {row[3]}, Stock: {row[4]}")
    cursor.close()
    conn.close()

def menu():
    while True:
        print("\n--- Business Manager ---")
        print("1. Add Customer")
        print("2. List Customers")
        print("3. Add Product")
        print("4. List Products")
        print("5. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            add_customer()
        elif choice == "2":
            list_customers()
        elif choice == "3":
            add_product()
        elif choice == "4":
            list_products()
        elif choice == "5":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    menu()