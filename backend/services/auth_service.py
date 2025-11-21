from repositories.user_repository import UserRepository
from services.strategies.password_strategy import PasswordStrategy
from factories.response_factory import ResponseFactory

class AuthService:
    def __init__(self):
        self.repo = UserRepository()
        self.strategy = PasswordStrategy()

    def login(self, cpf, password):
        user = self.repo.find_by_cpf(cpf)
        if not user:
            return ResponseFactory.error('Usuário não encontrado')

        if not self.strategy.authenticate(user, password):
            return ResponseFactory.error('Senha incorreta')

        return ResponseFactory.success({'cpf': user.cpf, 'role': user.role})
