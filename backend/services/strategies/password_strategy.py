from .base_strategy import AuthStrategy

class PasswordStrategy(AuthStrategy):
    def authenticate(self, user, password):
        return user.password == password
