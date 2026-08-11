from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='Rahul@12',  # replace with your MySQL root password
        database='business_manager'
    )
@app.route('/')
def home():
    return redirect('/customers')

@app.route('/customers')
def customers():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM customers")
    customers = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('customers.html', customers=customers)

@app.route('/add_customer', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':
        name = request.form['name']
        address = request.form['address']
        phone = request.form['phone']
        email = request.form['email']

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO customers (name, address, phone, email) VALUES (%s, %s, %s, %s)",
            (name, address, phone, email)
        )
        conn.commit()
        cursor.close()
        conn.close()
        return redirect('/customers')

    return render_template('add_customer.html')

@app.route('/edit_customer/<int:id>', methods=['GET', 'POST'])
def edit_customer(id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        name = request.form.get('name')
        address = request.form.get('address')
        phone = request.form.get('phone')
        email = request.form.get('email')

        if not name or not address:
            return "Name and Address are required", 400

        cursor.execute(
            "UPDATE customers SET name=%s, address=%s, phone=%s, email=%s WHERE id=%s",
            (name, address, phone, email, id)
        )
        conn.commit()
        cursor.close()
        conn.close()
        return redirect('/customers')

    cursor.execute("SELECT * FROM customers WHERE id = %s", (id,))
    customer = cursor.fetchone()
    cursor.close()
    conn.close()

    if customer is None:
        return "Customer not found", 404

    return render_template('edit_customer.html', customer=customer)

@app.route('/delete_customer/<int:id>', methods=['POST'])
def delete_customer(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM customers WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/customers')

if __name__ == '__main__':
    app.run(debug=True)
