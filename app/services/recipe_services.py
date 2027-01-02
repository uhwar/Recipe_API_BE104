import sqlite3


def fetch_recipes_for_user(db, user):
    if user is None:
        return db.execute(
            "SELECT * FROM recipes WHERE is_public = 1 ORDER BY id"
        ).fetchall()
    elif user["role"] == "admin":
        return db.execute("SELECT * FROM recipes ORDER BY id").fetchall()
    else:
        return db.execute(
            "SELECT * FROM recipes WHERE is_public = 1 OR user_id = ? ORDER BY id",
            (user["id"],),
        ).fetchall()
