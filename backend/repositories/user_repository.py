from database.connection import DatabaseConnection
from models.user import User

class UserRepository:
    def __init__(self):
        self.db = DatabaseConnection().get_connection()

    def find_by_cpf(self, cpf):
        cursor = self.db.cursor()
        cursor.execute('SELECT * FROM users WHERE cpf = ?', (cpf,))
        row = cursor.fetchone()
        if row:
            return User(*row)
        return None
