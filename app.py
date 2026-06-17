from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)


# MySQL Connection

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345",
        database="jewellery_db"
    )

    print("MySQL Connected Successfully!")

except Exception as e:
    print("Connection Error:", e)



# Home Page

@app.route('/')
def home():
    return "Vaishnavi Jewels + MySQL Connected!"



# Register User

@app.route('/register', methods=['POST'])
def register():

    fullname = request.form['fullname']
    email = request.form['email']
    password = request.form['password']


    cursor = db.cursor()


    sql = """
    INSERT INTO users(fullname,email,password)
    VALUES(%s,%s,%s)
    """


    values = (fullname,email,password)


    cursor.execute(sql,values)

    db.commit()


    return "Registration Successful!"




# Login User

@app.route('/login', methods=['POST'])
def login():

    email = request.form['email']
    password = request.form['password']


    cursor = db.cursor(dictionary=True)


    sql = """
    SELECT * FROM users 
    WHERE email=%s AND password=%s
    """


    cursor.execute(sql,(email,password))


    user = cursor.fetchone()


    if user:
        return "Login Successful!"
    else:
        return "Invalid Email or Password"





# Add Product (Admin)

@app.route('/add_product', methods=['POST'])
def add_product():


    product_name = request.form['product_name']
    price = request.form['price']
    image = request.form['image']


    cursor = db.cursor()


    sql = """
    INSERT INTO products(product_name,price,image)
    VALUES(%s,%s,%s)
    """


    cursor.execute(sql,
    (product_name,price,image))


    db.commit()


    return "Product Added Successfully!"





# Show All Products From Database

@app.route('/products')
def products():


    cursor = db.cursor(dictionary=True)


    cursor.execute(
        "SELECT * FROM products"
    )


    data = cursor.fetchall()


    return jsonify(data)






# Add Product To Cart

@app.route('/add_cart/<int:product_id>')
def add_cart(product_id):


    cursor = db.cursor()


    sql = """
    INSERT INTO cart(user_id,product_id)
    VALUES(%s,%s)
    """


    # testing user id
    values = (1,product_id)


    cursor.execute(sql,values)


    db.commit()


    return "Product Added To Cart 🛒"







# View Cart

@app.route('/cart')
def cart():


    cursor = db.cursor(dictionary=True)



    sql = """

    SELECT 
    products.product_name,
    products.price,
    products.image

    FROM cart

    JOIN products

    ON cart.product_id = products.id

    """


    cursor.execute(sql)


    data = cursor.fetchall()


    return jsonify(data)







if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)