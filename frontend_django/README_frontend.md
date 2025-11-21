Django frontend (templates) that posts login credentials to the FastAPI backend.
How it works:
- Start the FastAPI backend first (uvicorn backend.main:app --reload)
- Then start this Django app:
    pip install -r requirements.txt
    python manage.py runserver 8001
- Open http://127.0.0.1:8001/ and use CPF 12345678900 / senha 1234

Notes:
- The Django view sends the credentials server-side to the backend using the requests library.
- This avoids CORS and allows the Django page to display the backend message.
