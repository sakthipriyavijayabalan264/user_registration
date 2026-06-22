from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

 
db = mysql.connector.connect(
    host="localhost",
    user="root",         
    password="root",    
    database="profiledb"
)

cursor = db.cursor()

@app.route('/')
def home():
    return render_template('register.html')   
@app.route('/register', methods=['POST'])
def register():
     
    name = request.form['name']
    email = request.form['email']
    password = request.form['password']
    phone = request.form['phone']

    
    sql = """
    INSERT INTO users (name, email, password, phone)
    VALUES (%s, %s, %s, %s)
    """
    values = (name, email, password, phone)

    try:
        cursor.execute(sql, values)
        db.commit()
        return "✅ Registration Successful"
    except Exception as e:
        return f"❌ Error: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True)