from clases.servicio import Servicio

class AsesoriaEspecializada(Servicio):
    def __init__(self, codigo, nombre_servicio, duracion, costo_base, tema_asesoria, nivel_experto):
        super().__init__(codigo, nombre_servicio, duracion, costo_base)
        self._tema_asesoria = tema_asesoria
        self._nivel_experto = nivel_experto
    
    def calcular_costo(self):
        """Costo base * multiplicador según nivel de especialización"""
        multiplicador = 1.0
        if self._nivel_experto.lower() == "senior":
            multiplicador = 2.0
        elif self._nivel_experto.lower() == "intermedio":
            multiplicador = 1.5
        elif self._nivel_experto.lower() == "junior":
            multiplicador = 1.0
        else:
            raise ValueError(f"Nivel de experto no reconocido: {self._nivel_experto}")
        
        return round(self._costo_base * multiplicador * self._duracion, 2)
    
    def describir(self):
        return (f"Asesoría Especializada: {self._nombre_servicio} | "
                f"Tema: {self._tema_asesoria} | Nivel experto: {self._nivel_experto} | "
                f"Duración: {self._duracion}h | Costo estimado: ${self.calcular_costo()}")
    
    def mostrar_info(self):
        return f"[AsesoriaEspecializada] {self.describir()}"