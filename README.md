# Hotel Boutique LuxuryStay API

## 🚀 Instalación
```bash
git clone <repositorio>
cd 3147246-Diaz-Brandon-fastapi-semana8
python -m venv venv
source venv/Scripts/activate   # Windows
# o
source venv/bin/activate       # Linux/Mac
pip install -r requirements.txt

uvicorn app.main:app --reload

Accede a:

Swagger UI: http://127.0.0.1:8000/docs

Redoc: http://127.0.0.1:8000/redoc

 Funcionalidades

POST /reservas → crear una reserva

GET /reservas → listar reservas

GET /disponibilidad → ver habitaciones disponibles