from abc import ABC, abstractmethod
from clases.entidad_base import EntidadBase

class Servicio(EntidadBase, ABC):
    def __init__(self, codigo, nombre_servicio, duracion, costo_base):
        super().__init__(codigo)
        self._nombre_servicio = nombre_servicio
        self._duracion = duracion
        self._costo_base = costo_base
    
    @abstractmethod
    def calcular_costo(self):
        pass
    
    @abstractmethod
    def describir(self):
        pass
    
    def mostrar_info(self):
        return f"Servicio: {self._nombre_servicio} | Duración: {self._duracion}h | Costo base: ${self._costo_base}"