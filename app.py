
from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "coffee.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS coffees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            votes INTEGER DEFAULT 0
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM coffees"
    ).fetchone()[0]

    if count == 0:
        coffees = [
            ("Espresso", "Strong and rich coffee"),
            ("Cappuccino", "Coffee with steamed milk foam"),
            ("Latte", "Smooth coffee with milk"),
            ("Mocha", "Chocolate flavoured coffee")
        ]

        conn.executemany(
            "INSERT INTO coffees (name, description) VALUES (?, ?)",
            coffees
        )

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/coffees")
def get_coffees():
    conn = get_db_connection()
    coffees = conn.execute(
        "SELECT * FROM coffees"
    ).fetchall()
    conn.close()

    return jsonify([dict(coffee) for coffee in coffees])


@app.route("/api/vote/<int:coffee_id>", methods=["POST"])
def vote(coffee_id):
    conn = get_db_connection()

    cursor = conn.execute(
        "UPDATE coffees SET votes = votes + 1 WHERE id = ?",
        (coffee_id,)
    )

    conn.commit()

    coffee = conn.execute(
        "SELECT * FROM coffees WHERE id = ?",
        (coffee_id,)
    ).fetchone()

    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Coffee not found"}), 404

    return jsonify({
        "message": "Vote recorded successfully!",
        "votes": coffee["votes"]
    })


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
