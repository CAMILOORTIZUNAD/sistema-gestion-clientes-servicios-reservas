from abc import ABC, abstractmethod
from datetime import datetime

class EntidadBase(ABC):
    def __init__(self, id_entidad):
        self._id_entidad = id_entidad
        self._fecha_creacion = datetime.now()
    
    @abstractmethod
    def mostrar_info(self):
        pass
    
    def get_id(self):
        return self._id_entidad
    
    def get_fecha_creacion(self):
        return self._fecha_creacion