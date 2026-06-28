"""
INTENTIONALLY VULNERABLE sample app for GHAS code-scanning practice.
DO NOT deploy. Each function is a CodeQL target.
"""
import os
import sqlite3
import subprocess
from flask import Flask, request

app = Flask(__name__)


@app.route("/user")
def get_user():
    # CWE-89: SQL Injection — user input concatenated into a query
    user_id = request.args.get("id")
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE id = '" + user_id + "'"
    cursor.execute(query)
    return str(cursor.fetchall())


@app.route("/ping")
def ping():
    # CWE-78: OS Command Injection — user input passed to a shell
    host = request.args.get("host")
    return subprocess.check_output("ping -c 1 " + host, shell=True)


@app.route("/read")
def read_file():
    # CWE-22: Path Traversal — unsanitized path
    name = request.args.get("name")
    with open(os.path.join("/data", name)) as f:
        return f.read()


if __name__ == "__main__":
    # CWE-489: debug mode in production
    app.run(debug=True)
