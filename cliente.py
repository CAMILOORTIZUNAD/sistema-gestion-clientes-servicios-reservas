from clases.entidad_base import EntidadBase

class Cliente(EntidadBase):
    def __init__(self, id_cliente, nombre, email, telefono):
        super().__init__(id_cliente)
        self._nombre = nombre
        self._email = email
        self._telefono = telefono
    
    def get_nombre(self):
        return self._nombre
    
    def set_nombre(self, nombre):
        if not nombre or len(nombre.strip()) == 0:
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nombre
    
    def get_email(self):
        return self._email
    
    def set_email(self, email):
        if "@" not in email or "." not in email:
            raise ValueError("Email inválido")
        self._email = email
    
    def mostrar_info(self):
        return f"Cliente: {self._nombre} | Email: {self._email} | Tel: {self._telefono}"