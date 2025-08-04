from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

conn = sqlite3.connect('users.db', check_same_thread=False)
cursor = conn.cursor()

def init_db():
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()

init_db()

def fetch_all_users():
    cursor.execute("SELECT * FROM users")
    return cursor.fetchall()

def fetch_user_by_id(user_id):
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    return cursor.fetchone()

def insert_user(name, email, password):
    cursor.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)", (name, email, password))
    conn.commit()

def modify_user(user_id, name, email):
    cursor.execute("UPDATE users SET name = ?, email = ? WHERE id = ?", (name, email, user_id))
    conn.commit()

def remove_user(user_id):
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()

def search_users(name):
    cursor.execute("SELECT * FROM users WHERE name LIKE ?", ('%' + name + '%',))
    return cursor.fetchall()

def authenticate_user(email, password):
    cursor.execute("SELECT * FROM users WHERE email = ? AND password = ?", (email, password))
    return cursor.fetchone()

@app.route('/')
def home():
    return "User Management System"

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(fetch_all_users())

@app.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = fetch_user_by_id(user_id)
    return jsonify(user) if user else ("User not found", 404)

@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    insert_user(data['name'], data['email'], data['password'])
    return "User created", 201

@app.route('/user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    if 'name' in data and 'email' in data:
        modify_user(user_id, data['name'], data['email'])
        return "User updated"
    return "Invalid data", 400

@app.route('/user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    remove_user(user_id)
    return f"User {user_id} deleted"

@app.route('/search', methods=['GET'])
def search():
    name = request.args.get('name')
    if not name:
        return "Please provide a name to search", 400
    return jsonify(search_users(name))

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = authenticate_user(data['email'], data['password'])
    if user:
        return jsonify({"status": "success", "user_id": user[0]})
    return jsonify({"status": "failed"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5009, debug=True)