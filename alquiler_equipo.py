from clases.servicio import Servicio

class AlquilerEquipo(Servicio):
    def __init__(self, codigo, nombre_servicio, duracion, costo_base, tipo_equipo, cantidad):
        super().__init__(codigo, nombre_servicio, duracion, costo_base)
        self._tipo_equipo = tipo_equipo
        self._cantidad = cantidad
    
    def calcular_costo(self):
        """Costo base * cantidad de equipos * duración"""
        return round(self._costo_base * self._cantidad * self._duracion, 2)
    
    def describir(self):
        return (f"Alquiler de Equipo: {self._nombre_servicio} | "
                f"Tipo: {self._tipo_equipo} | Cantidad: {self._cantidad} | "
                f"Duración: {self._duracion}h | Costo estimado: ${self.calcular_costo()}")
    
    def mostrar_info(self):
        return f"[AlquilerEquipo] {self.describir()}"