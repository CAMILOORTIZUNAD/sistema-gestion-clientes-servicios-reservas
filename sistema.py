import os
import logging
from datetime import datetime
from excepciones.excepciones_personalizadas import *
from clases.cliente import Cliente
from clases.reserva_sala import ReservaSala
from clases.alquiler_equipo import AlquilerEquipo
from clases.asesoria_especializada import AsesoriaEspecializada
from clases.reserva import Reserva

class Sistema:
    def __init__(self):
        self._clientes = []
        self._servicios = []
        self._reservas = []
        self._configurar_logging()
    
    def _configurar_logging(self):
     """Configura el sistema de logs para errores y eventos"""
    # Obtener la ruta donde está este archivo (sistema.py)
    ruta_actual = os.path.dirname(os.path.abspath(__file__))
    
    # Subir un nivel para salir de la carpeta 'clases' y llegar a la raíz del proyecto
    ruta_proyecto = os.path.dirname(ruta_actual)
    
    # Crear la carpeta logs dentro del proyecto
    ruta_logs = os.path.join(ruta_proyecto, 'logs')
    
    if not os.path.exists(ruta_logs):
        os.makedirs(ruta_logs)
    
    # Ruta completa del archivo de log
    archivo_log = os.path.join(ruta_logs, 'errores.log')
    
    logging.basicConfig(
        filename=archivo_log,
        level=logging.ERROR,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    def registrar_cliente(self, id_cliente, nombre, email, telefono):
        try:
            if not id_cliente or len(id_cliente.strip()) == 0:
                raise ClienteInvalidoError("El ID del cliente no puede estar vacio")
            if not nombre or len(nombre.strip()) == 0:
                raise ClienteInvalidoError("El nombre no puede estar vacio")
            if "@" not in email or "." not in email:
                raise ClienteInvalidoError(f"Email invalido: {email}")
            
            cliente = Cliente(id_cliente, nombre, email, telefono)
            self._clientes.append(cliente)
            print(f"DEBUG: Cliente {nombre} registrado exitosamente")
            return f"Cliente {nombre} registrado con exito"
        except ClienteInvalidoError as e:
            logging.error(f"Error al registrar cliente: {e}")
            return f"Error: {e}"
        except Exception as e:
            logging.error(f"Error inesperado al registrar cliente: {e}")
            return f"Error inesperado: {e}"
    
    def crear_servicio(self, tipo, codigo, nombre, duracion, costo_base, **kwargs):
        try:
            if duracion <= 0:
                raise DuracionInvalidaError("La duracion debe ser mayor a 0 horas")
            if costo_base <= 0:
                raise CalculoCostoError("El costo base debe ser mayor a 0")
            
            if tipo == "sala":
                servicio = ReservaSala(codigo, nombre, duracion, costo_base, 
                                       kwargs.get('tipo_sala', 'normal'), 
                                       kwargs.get('capacidad', 10))
            elif tipo == "equipo":
                servicio = AlquilerEquipo(codigo, nombre, duracion, costo_base,
                                         kwargs.get('tipo_equipo', 'general'),
                                         kwargs.get('cantidad', 1))
            elif tipo == "asesoria":
                servicio = AsesoriaEspecializada(codigo, nombre, duracion, costo_base,
                                                kwargs.get('tema_asesoria', 'general'),
                                                kwargs.get('nivel_experto', 'junior'))
            else:
                raise ServicioNoDisponibleError(f"Tipo de servicio no reconocido: {tipo}")
            
            self._servicios.append(servicio)
            print(f"DEBUG: Servicio {nombre} creado exitosamente")
            return f"Servicio '{nombre}' creado con exito"
        except (DuracionInvalidaError, CalculoCostoError, ServicioNoDisponibleError) as e:
            logging.error(f"Error al crear servicio: {e}")
            return f"Error: {e}"
        except Exception as e:
            logging.error(f"Error inesperado al crear servicio: {e}")
            return f"Error inesperado: {e}"
    
    def realizar_reserva(self, codigo_reserva, id_cliente, codigo_servicio, duracion):
        try:
            cliente = None
            for c in self._clientes:
                if c.get_id() == id_cliente:
                    cliente = c
                    break
            
            if not cliente:
                raise ReservaInvalidaError(f"Cliente con ID {id_cliente} no encontrado")
            
            servicio = None
            for s in self._servicios:
                if s.get_id() == codigo_servicio:
                    servicio = s
                    break
            
            if not servicio:
                raise ServicioNoDisponibleError(f"Servicio con codigo {codigo_servicio} no encontrado")
            
            if duracion <= 0:
                raise DuracionInvalidaError("La duracion debe ser mayor a 0 horas")
            
            reserva = Reserva(codigo_reserva, cliente, servicio, duracion)
            self._reservas.append(reserva)
            print(f"DEBUG: Reserva {codigo_reserva} creada exitosamente")
            return f"Reserva {codigo_reserva} creada exitosamente"
        except (ReservaInvalidaError, ServicioNoDisponibleError, DuracionInvalidaError) as e:
            logging.error(f"Error al crear reserva: {e}")
            return f"Error: {e}"
        except Exception as e:
            logging.error(f"Error inesperado al crear reserva: {e}")
            return f"Error inesperado: {e}"
    
    def confirmar_reserva(self, codigo_reserva):
        for reserva in self._reservas:
            if reserva._codigo_reserva == codigo_reserva:
                try:
                    resultado = reserva.confirmar_reserva()
                    print(f"DEBUG: Reserva {codigo_reserva} confirmada")
                    return f"{resultado}"
                except Exception as e:
                    logging.error(f"Error al confirmar reserva {codigo_reserva}: {e}")
                    return f"Error: {e}"
        error_msg = f"Reserva {codigo_reserva} no encontrada"
        logging.error(error_msg)
        return error_msg
    
    def mostrar_resumen(self):
        resumen = "\n" + "="*50 + "\n"
        resumen += f"CLIENTES: {len(self._clientes)}\n"
        resumen += f"SERVICIOS: len({self._servicios})\n"
        resumen += f"RESERVAS: {len(self._reservas)}\n"
        resumen += "="*50
        return resumen