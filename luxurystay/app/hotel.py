from datetime import datetime

class Reserva:
    def __init__(self, cliente: str, habitacion: str, fecha_inicio: str, fecha_fin: str):
        self.cliente = cliente
        self.habitacion = habitacion
        self.fecha_inicio = datetime.strptime(fecha_inicio, "%Y-%m-%d")
        self.fecha_fin = datetime.strptime(fecha_fin, "%Y-%m-%d")

    def duracion_estadia(self):
        return (self.fecha_fin - self.fecha_inicio).days

def verificar_disponibilidad(habitacion: str, reservas: list, fecha_inicio: str, fecha_fin: str) -> bool:
    """Revisa si la habitación está libre en el rango dado"""
    inicio = datetime.strptime(fecha_inicio, "%Y-%m-%d")
    fin = datetime.strptime(fecha_fin, "%Y-%m-%d")
    for r in reservas:
        if r.habitacion == habitacion and not (fin <= r.fecha_inicio or inicio >= r.fecha_fin):
            return False
    return True
