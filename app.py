from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

# -----------------------------
# Initialize Database
# -----------------------------
def init_db():
    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS coffees(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            description TEXT,
            votes INTEGER DEFAULT 0
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM coffees")
    count = cursor.fetchone()[0]

    if count == 0:
        coffees = [
            ("Cappuccino", "Rich espresso with steamed milk foam", 0),
            ("Latte", "Creamy milk with smooth espresso", 0),
            ("Espresso", "Strong and bold coffee shot", 0),
            ("Mocha", "Chocolate flavored coffee delight", 0),
            ("Cold Brew", "Cold steeped refreshing coffee", 0),
            ("Americano", "Espresso mixed with hot water", 0)
        ]

        cursor.executemany(
            "INSERT INTO coffees(name, description, votes) VALUES(?,?,?)",
            coffees
        )

    conn.commit()
    conn.close()


init_db()

# -----------------------------
# Home Page
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -----------------------------
# Get Coffee List
# -----------------------------
@app.route("/get_coffees")
def get_coffees():

    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id,name,description,votes
        FROM coffees
        ORDER BY votes DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    coffees = []

    for row in rows:
        coffees.append({
            "id":row[0],
            "name":row[1],
            "description":row[2],
            "votes":row[3]
        })

    return jsonify(coffees)


# -----------------------------
# Vote
# -----------------------------
@app.route("/vote/<int:id>", methods=["POST"])
def vote(id):

    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE coffees SET votes=votes+1 WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return jsonify({"success":True})


if __name__ == "__main__":
    app.run(debug=True)