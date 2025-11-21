from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
import requests

BACKEND_LOGIN_URL = 'http://127.0.0.1:8000/login'

def login_view(request):
    message = None
    if request.method == 'POST':
        cpf = request.POST.get('cpf', '')
        password = request.POST.get('password', '')
        try:
            resp = requests.post(BACKEND_LOGIN_URL, json={'cpf': cpf, 'password': password}, timeout=5)
            data = resp.json()
            if data.get('status') == 'success':
                message = ('success', 'Login bem-sucedido — cargo: {}'.format(data['data'].get('role')))
            else:
                message = ('error', data.get('message', 'Erro'))
        except Exception as e:
            message = ('error', 'Erro ao conectar com backend: {}'.format(e))
    return render(request, 'login.html', {'message': message})
