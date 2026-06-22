from flask import Flask, request, render_template, jsonify
import mysql.connector

app = Flask(__name__)

# ---------- Database Connection ----------
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # MySQL username
        password="root",      # MySQL password
        database="fooddb"     # Database name
    )

# ---------- Routes ----------
@app.route("/")
def home():
    return render_template("index.html")   # Your frontend HTML file

@app.route("/order", methods=["POST"])
def order():
    selected_items = request.form.getlist("food")
    total_amount = 0
    order_details = []

    # Prices dictionary (can also be stored in DB)
    prices = {"Pizza": 150, "Burger": 100, "Coffee": 50}

    for item in selected_items:
        qty = int(request.form.get(f"qty_{item}", 1))
        amount = prices[item] * qty
        total_amount += amount
        order_details.append({"item": item, "qty": qty, "amount": amount})

        # Save to DB
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO orders (item_name, quantity, total_amount) VALUES (%s, %s, %s)",
            (item, qty, amount)
        )
        conn.commit()
        conn.close()

    return jsonify({"order": order_details, "final_total": total_amount})

if __name__ == "__main__":
    app.run(debug=True)







