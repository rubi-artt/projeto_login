from fastapi import APIRouter
from services.auth_service import AuthService

router = APIRouter()
auth = AuthService()

@router.post('/login')
def login(payload: dict):
    return auth.login(payload['cpf'], payload['password'])
