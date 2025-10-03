import pytest
from app.hotel import Reserva, verificar_disponibilidad

def test_duracion_estadia():
    reserva = Reserva("Juan", "Suite Deluxe", "2025-10-10", "2025-10-15")
    assert reserva.duracion_estadia() == 5

def test_disponibilidad_habitacion_libre():
    reservas = [Reserva("Maria", "Suite Deluxe", "2025-10-01", "2025-10-05")]
    assert verificar_disponibilidad("Suite Deluxe", reservas, "2025-10-10", "2025-10-15")

def test_disponibilidad_habitacion_ocupada():
    reservas = [Reserva("Carlos", "Suite Deluxe", "2025-10-10", "2025-10-15")]
    assert not verificar_disponibilidad("Suite Deluxe", reservas, "2025-10-12", "2025-10-14")
