def find_users(db, name):
    return [row[0] for row in db.execute("SELECT id FROM users WHERE name = ?", (name,))]
