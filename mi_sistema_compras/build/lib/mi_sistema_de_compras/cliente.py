class Cliente:
   
    def __init__(self, nombre_usuario, contrasena, email, direccion=""):
        
        self.nombre_usuario = nombre_usuario
        self.contrasena = contrasena
        self.email = email
        self.direccion = direccion
        self.compras_realizadas = [] 

    def __str__(self):
        
        return f"Cliente: {self.nombre_usuario} (Email: {self.email})"

    def actualizar_direccion(self, nueva_direccion):
        
        self.direccion = nueva_direccion
        print(f"Dirección de {self.nombre_usuario} actualizada a: {self.direccion}")

    def agregar_compra(self, producto, cantidad, precio):
      
        compra = {"producto": producto, "cantidad": cantidad, "precio": precio, "total": cantidad * precio}
        self.compras_realizadas.append(compra)
        print(f"Se agregó la compra de {cantidad}x {producto} para {self.nombre_usuario}.")

    def obtener_historial_compras(self):
        
        if not self.compras_realizadas:
            print(f"El cliente {self.nombre_usuario} no tiene compras registradas.")
            return

        print(f"\nHistorial de compras de {self.nombre_usuario}:")
        for i, compra in enumerate(self.compras_realizadas):
            print(f"  Compra {i+1}: Producto: {compra['producto']}, Cantidad: {compra['cantidad']}, Precio Unitario: ${compra['precio']:.2f}, Total: ${compra['total']:.2f}")