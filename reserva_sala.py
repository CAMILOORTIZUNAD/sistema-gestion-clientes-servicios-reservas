from clases.servicio import Servicio

class ReservaSala(Servicio):
    def __init__(self, codigo, nombre_servicio, duracion, costo_base, tipo_sala, capacidad):
        super().__init__(codigo, nombre_servicio, duracion, costo_base)
        self._tipo_sala = tipo_sala
        self._capacidad = capacidad
    
    def calcular_costo(self):
        """Calcula el costo total del servicio aplicando multiplicadores según tipo de sala"""
        multiplicador = 1.0
        if self._tipo_sala.lower() == "vip":
            multiplicador = 2.5
        elif self._tipo_sala.lower() == "ejecutiva":
            multiplicador = 1.8
        elif self._tipo_sala.lower() == "normal":
            multiplicador = 1.0
        else:
            raise ValueError(f"Tipo de sala no reconocido: {self._tipo_sala}")
        
        costo_total = self._costo_base * multiplicador * self._duracion
        return round(costo_total, 2)
    
    def describir(self):
        return (f"Reserva de Sala: {self._nombre_servicio} | "
                f"Tipo: {self._tipo_sala} | Capacidad: {self._capacidad} personas | "
                f"Duración: {self._duracion}h | Costo estimado: ${self.calcular_costo()}")
    
    def mostrar_info(self):
        return f"[ReservaSala] {self.describir()}"