from cliente import Cliente

clientes_registrados = {}

def registrar_cliente():
    
    nombre_usuario = input("Ingresa tu nombre de usuario: ")

    if nombre_usuario in clientes_registrados:
        print("Este nombre de usuario ya está registrado.")
        return

    contrasena = input("Ingresa tu contraseña: ")
    email = input("Ingresa tu correo electrónico: ")
    direccion = input("Ingresa tu dirección (opcional): ")

    nuevo_cliente = Cliente(nombre_usuario, contrasena, email, direccion)
    clientes_registrados[nombre_usuario] = nuevo_cliente
    print(f"Usuario {nuevo_cliente.nombre_usuario} registrado con éxito.")

def mostrar_clientes():
    
    if not clientes_registrados:
        print("No hay clientes registrados.")
        return

    print("\nClientes registrados:")
    for nombre_usuario, cliente in clientes_registrados.items():
        print(cliente) # Usa el método __str__ de la clase Cliente

def login_cliente():
    
    nombre_usuario = input("Ingresa tu nombre de usuario: ")

    if nombre_usuario not in clientes_registrados:
        print("El usuario no existe.")
        return

    contrasena = input("Ingresa tu contraseña: ")

    if clientes_registrados[nombre_usuario].contrasena == contrasena:
        print(f"Bienvenido {nombre_usuario}!")
        # Aquí podrías agregar más opciones para el cliente logueado
        # Por ejemplo, actualizar su dirección o ver su historial de compras
        cliente_actual = clientes_registrados[nombre_usuario]
        print("\nOpciones del cliente:")
        print("1. Actualizar dirección")
        print("2. Ver historial de compras")
        opcion_cliente = input("Selecciona una opción (deja en blanco para volver al menú principal): ")

        if opcion_cliente == "1":
            nueva_direccion = input("Ingresa la nueva dirección: ")
            cliente_actual.actualizar_direccion(nueva_direccion)
        elif opcion_cliente == "2":
            cliente_actual.obtener_historial_compras()
    else:
        print("Contraseña incorrecta.")

def menu():
    
    while True:
        print("\n--- Sistema de Gestión de Clientes ---")
        print("1. Registrar cliente")
        print("2. Mostrar clientes registrados")
        print("3. Iniciar sesión")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_cliente()
        elif opcion == "2":
            mostrar_clientes()
        elif opcion == "3":
            login_cliente()
        elif opcion == "4":
            print("Gracias por usar el sistema.")
            break
        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")

if __name__ == "__main__":
    menu()