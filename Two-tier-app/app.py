from flask import Flask, render_template, request, jsonify
import mysql.connector
import os

app = Flask(__name__)

# MySQL connection details from environment variables
DB_HOST = os.getenv("DB_HOST", "mysqldb")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "root")
DB_NAME = os.getenv("DB_NAME", "devops")

def get_db_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

@app.route("/")
def index():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS messages (id INT AUTO_INCREMENT PRIMARY KEY, message TEXT)")
        conn.commit()

        cursor.execute("SELECT message FROM messages ORDER BY id DESC")
        messages = cursor.fetchall()

        cursor.close()
        conn.close()
    except Exception as e:
        messages = [(f"Database error: {e}",)]

    return render_template("index.html", messages=messages)

@app.route("/submit", methods=["POST"])
def submit():
    new_message = request.form.get("new_message", "").strip()

    if not new_message:
        return jsonify({"error": "Message cannot be empty"}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO messages (message) VALUES (%s)", (new_message,))
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        return jsonify({"error": f"Database error: {e}"}), 500

    return jsonify({"message": new_message})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

