from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import date
from typing import List

# Inicializar la app con metadata
app = FastAPI(
    title="Hotel Boutique LuxuryStay API",
    description="""
    API para gestión de reservas del **Hotel Boutique LuxuryStay** 🏨✨
    
    - Crear reservas
    - Listar reservas
    - Ver disponibilidad
    """,
    version="1.0.0",
    contact={
        "name": "LuxuryStay Soporte",
        "email": "support@luxurystay.com",
    },
    openapi_tags=[
        {"name": "Reservas", "description": "Operaciones relacionadas con las reservas."}
    ],
)

# Schema de reserva
class ReservaSchema(BaseModel):
    cliente: str
    habitacion: str
    fecha_inicio: date
    fecha_fin: date

# Base de datos temporal en memoria
reservas_db: List[ReservaSchema] = []

# Crear reserva
@app.post("/reservas", response_model=ReservaSchema, tags=["Reservas"])
def crear_reserva(reserva: ReservaSchema):
    for r in reservas_db:
        if r.habitacion == reserva.habitacion and not (
            reserva.fecha_fin <= r.fecha_inicio or reserva.fecha_inicio >= r.fecha_fin
        ):
            raise HTTPException(
                status_code=400, detail="Habitación no disponible en ese rango de fechas"
            )
    reservas_db.append(reserva)
    return reserva

# Listar reservas
@app.get("/reservas", response_model=List[ReservaSchema], tags=["Reservas"])
def listar_reservas():
    return reservas_db

# Ver disponibilidad de habitaciones
@app.get("/disponibilidad", tags=["Reservas"])
def ver_disponibilidad(fecha_inicio: date, fecha_fin: date):
    habitaciones = ["Suite Deluxe", "Habitación Doble", "Habitación Individual"]
    disponibles = []

    for habitacion in habitaciones:
        disponible = True
        for r in reservas_db:
            if r.habitacion == habitacion and not (
                fecha_fin <= r.fecha_inicio or fecha_inicio >= r.fecha_fin
            ):
                disponible = False
                break
        if disponible:
            disponibles.append(habitacion)

    return {"disponibles": disponibles}
