from db import execute, fetch_all, fetch_one


class User:
    @staticmethod
    def find_by_email(email):
        return fetch_one('SELECT * FROM users WHERE email = :email', email=email)


class Session:
    @staticmethod
    def create(token, user_id):
        execute('INSERT INTO sessions (token, user_id) VALUES (:token, :user_id)',
                token=token, user_id=user_id)

    @staticmethod
    def find_by_token(token):
        return fetch_one('SELECT * FROM sessions WHERE token = :token', token=token)

    @staticmethod
    def delete(token):
        execute('DELETE FROM sessions WHERE token = :token', token=token)


class Note:
    @staticmethod
    def find_by_user(user_id):
        return fetch_all('SELECT * FROM notes WHERE user_id = :user_id', user_id=user_id)
