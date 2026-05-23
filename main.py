from clases.sistema import Sistema

def main():
    print("=" * 70)
    print("SISTEMA INTEGRAL DE GESTION DE CLIENTES, SERVICIOS Y RESERVAS")
    print("=" * 70)
    
    sistema = Sistema()
    
    print("\n[1] REGISTRO DE CLIENTES")
    print("-" * 50)
    print(sistema.registrar_cliente("C001", "Ana Lopez", "ana@mail.com", "555-1111"))
    print(sistema.registrar_cliente("C002", "Carlos Ruiz", "carlos@mail.com", "555-2222"))
    print(sistema.registrar_cliente("C003", "", "vacio@mail.com", "555-3333"))
    print(sistema.registrar_cliente("C004", "Maria", "correo-invalido", "555-4444"))
    
    print("\n[2] CREACION DE SERVICIOS")
    print("-" * 50)
    print(sistema.crear_servicio("sala", "S001", "Sala VIP", 3, 100, tipo_sala="vip", capacidad=15))
    print(sistema.crear_servicio("sala", "S002", "Sala Ejecutiva", 2, 80, tipo_sala="ejecutiva", capacidad=10))
    print(sistema.crear_servicio("equipo", "E001", "Proyector", 2, 40, tipo_equipo="proyector", cantidad=2))
    print(sistema.crear_servicio("asesoria", "A001", "Python Avanzado", 4, 60, tema_asesoria="Python", nivel_experto="senior"))
    print(sistema.crear_servicio("equipo", "E002", "Laptop", 0, 50))
    print(sistema.crear_servicio("sala", "S003", "Sala", -1, 100))
    print(sistema.crear_servicio("xxx", "X001", "Tipo desconocido", 2, 50))
    
    print("\n[3] REALIZAR RESERVAS")
    print("-" * 50)
    print(sistema.realizar_reserva("R001", "C001", "S001", 2))
    print(sistema.realizar_reserva("R002", "C002", "S002", 3))
    print(sistema.realizar_reserva("R003", "C001", "E001", 1))
    print(sistema.realizar_reserva("R004", "C002", "A001", 2))
    print(sistema.realizar_reserva("R005", "C999", "S001", 2))
    print(sistema.realizar_reserva("R006", "C001", "X999", 2))
    print(sistema.realizar_reserva("R007", "C002", "S001", -2))
    print(sistema.realizar_reserva("R008", "C001", "S001", 0))
    
    print("\n[4] CONFIRMAR RESERVAS")
    print("-" * 50)
    print(sistema.confirmar_reserva("R001"))
    print(sistema.confirmar_reserva("R002"))
    print(sistema.confirmar_reserva("R003"))
    print(sistema.confirmar_reserva("R999"))
    
    print("\n[5] RESUMEN FINAL DEL SISTEMA")
    print("-" * 50)
    print(sistema.mostrar_resumen())
    
    print("\n[6] INFORMACION ADICIONAL")
    print("-" * 50)
    print("Los errores han sido registrados en: logs/errores.log")
    
    print("\n" + "=" * 70)
    print("SIMULACION COMPLETADA CON EXITO")
    print("El sistema manejo todos los errores sin detenerse")
    print("=" * 70)

if __name__ == "__main__":
    main()