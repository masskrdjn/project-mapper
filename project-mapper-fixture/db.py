from config import DATABASE_URL

SCHEMA = '''
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
);
CREATE TABLE sessions (
    token TEXT PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users (id)
);
CREATE TABLE notes (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users (id),
    body TEXT NOT NULL
);
'''

# driver représente l'adaptateur de base de données du projet fictif.
connection = driver.connect(DATABASE_URL)
execute = connection.execute
fetch_all = connection.fetch_all
fetch_one = connection.fetch_one
