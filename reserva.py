from datetime import datetime

class Reserva:
    def __init__(self, codigo_reserva, cliente, servicio, duracion):
        self._codigo_reserva = codigo_reserva
        self._cliente = cliente
        self._servicio = servicio
        self._duracion = duracion
        self._estado = "pendiente"
        self._fecha_reserva = datetime.now()
    
    def confirmar_reserva(self):
        if self._estado == "cancelada":
            raise Exception("No se puede confirmar una reserva cancelada")
        self._estado = "confirmada"
        return f"Reserva {self._codigo_reserva} confirmada"
    
    def cancelar_reserva(self):
        if self._estado == "confirmada":
            self._estado = "cancelada"
            return f"Reserva {self._codigo_reserva} cancelada"
        raise Exception("Solo se pueden cancelar reservas confirmadas")
    
    def procesar(self):
        if self._estado != "confirmada":
            raise Exception("Solo se pueden procesar reservas confirmadas")
        costo = self._servicio.calcular_costo()
        return f"Procesando reserva {self._codigo_reserva}. Costo total: ${costo}"
    
    def mostrar_resumen(self):
        return (f"Reserva: {self._codigo_reserva}\n"
                f"Cliente: {self._cliente.mostrar_info()}\n"
                f"Servicio: {self._servicio.describir()}\n"
                f"Estado: {self._estado}\n"
                f"Fecha: {self._fecha_reserva}")