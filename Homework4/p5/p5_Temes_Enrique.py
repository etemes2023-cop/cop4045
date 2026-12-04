"""A small Flask comment board backed by a local SQLite database."""

from datetime import datetime
from pathlib import Path
import re
import sqlite3

from flask import Flask, redirect, render_template, request, session, url_for


app = Flask(__name__)
app.secret_key = "comment-board-development-key"
DATABASE = Path(__file__).with_name("comments.db")
HASHTAG_PATTERN = re.compile(r"(?<!\w)#[A-Za-z0-9_]+")


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute(
            """CREATE TABLE IF NOT EXISTS comments (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   author TEXT NOT NULL,
                   body TEXT NOT NULL,
                   created_at TEXT NOT NULL,
                   hashtags TEXT NOT NULL
               )"""
        )


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        action = request.form.get("action", "comment")
        if action == "set_name":
            name = request.form.get("name", "").strip()
            if name:
                session["name"] = name
            return redirect(url_for("index"))

        author = session.get("name")
        submitted_name = request.form.get("user_name", "").strip()
        if author and submitted_name:
            author = submitted_name
            session["name"] = submitted_name
        body = request.form.get("comment", "").strip()
        if author and body:
            submitted_tags = request.form.get("hashtags", "")
            hashtags = list(dict.fromkeys(
                HASHTAG_PATTERN.findall(submitted_tags)
                + HASHTAG_PATTERN.findall(body)
            ))
            created_at = datetime.now().astimezone().strftime("%m/%d/%Y %I:%M%p")
            with get_connection() as connection:
                connection.execute(
                    "INSERT INTO comments (author, body, created_at, hashtags) VALUES (?, ?, ?, ?)",
                    (author, body, created_at, ", ".join(hashtags)),
                )
        return redirect(url_for("index"))

    with get_connection() as connection:
        comments = connection.execute(
            "SELECT author, body, created_at, hashtags FROM comments ORDER BY id DESC"
        ).fetchall()
    return render_template(
        "index.html", comments=comments, name=session.get("name"), search=False,
        author_query="", items_query=""
    )


@app.route("/search", methods=["GET", "POST"])
def search():
    author_query = request.values.get("author", "").strip()
    items_query = request.values.get("items", "").strip()
    words = items_query.split()

    query = "SELECT author, body, created_at, hashtags FROM comments WHERE 1 = 1"
    parameters = []
    if author_query:
        query += " AND LOWER(author) = LOWER(?)"
        parameters.append(author_query)
    # Every entered word or hashtag must occur in the comment text. LIKE wildcards
    # are escaped so user input is treated literally.
    for word in words:
        escaped = word.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
        query += " AND body LIKE ? ESCAPE '\\' COLLATE NOCASE"
        parameters.append(f"%{escaped}%")
    query += " ORDER BY id DESC"

    with get_connection() as connection:
        comments = connection.execute(query, parameters).fetchall()
    return render_template(
        "search.html", comments=comments, name=session.get("name"), search=True,
        author_query=author_query, items_query=items_query
    )


initialize_database()


if __name__ == "__main__":
    app.run(debug=True)
