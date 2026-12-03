def find_users(db, name):
    query = f"SELECT id FROM users WHERE name = '{name}'"
    return [row[0] for row in db.execute(query)]
