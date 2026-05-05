from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('./app.db')
    return conn,  conn.cursor()


@app.route("/", methods=['GET'])
def main():
    conn, db = get_db()

    db.execute("SELECT * FROM users")
    users = db.fetchall()
    return jsonify({
        "users": f"{users}"
    })


@app.route('/<name>')
def putdata(name):
    conn, db = get_db()

    db.execute(f"INSERT INTO users VALUES ('{name}')")
    conn.commit()
    return jsonify({
        "msg": f"secsesfuly made {name} in database"
    })

if __name__ == "__main__":
    app.run(debug=True)