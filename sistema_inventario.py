class Producto:
    """Clase para representar un producto en el inventario."""
    
    def __init__(self, nombre, precio, cantidad):
        """
        Constructor del Producto con validaciones.
        
        Args:
            nombre (str): Nombre del producto
            precio (float): Precio unitario del producto
            cantidad (int): Cantidad disponible del producto
            
        Raises:
            ValueError: Si el nombre está vacío, precio es negativo o cantidad es negativa
            TypeError: Si los tipos de datos no son correctos
        """
        # Validación de tipos
        if not isinstance(nombre, str):
            raise TypeError("El nombre debe ser una cadena de texto (str)")
        if not isinstance(precio, (int, float)):
            raise TypeError("El precio debe ser un número (int o float)")
        if not isinstance(cantidad, int):
            raise TypeError("La cantidad debe ser un número entero (int)")
        
        # Validación de valores
        if not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío")
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa")
        
        self.nombre = nombre.strip()
        self.precio = float(precio)
        self.cantidad = cantidad
    
    def actualizar_precio(self, nuevo_precio):
        """
        Actualiza el precio del producto.
        
        Args:
            nuevo_precio (float): El nuevo precio del producto
            
        Raises:
            ValueError: Si el precio es negativo
            TypeError: Si el tipo de dato no es correcto
        """
        if not isinstance(nuevo_precio, (int, float)):
            raise TypeError("El precio debe ser un número (int o float)")
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo")
        
        self.precio = float(nuevo_precio)
        print(f"✓ Precio del producto '{self.nombre}' actualizado a ${self.precio:.2f}")
    
    def actualizar_cantidad(self, nueva_cantidad):
        """
        Actualiza la cantidad del producto.
        
        Args:
            nueva_cantidad (int): La nueva cantidad del producto
            
        Raises:
            ValueError: Si la cantidad es negativa
            TypeError: Si el tipo de dato no es correcto
        """
        if not isinstance(nueva_cantidad, int):
            raise TypeError("La cantidad debe ser un número entero (int)")
        if nueva_cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa")
        
        self.cantidad = nueva_cantidad
        print(f"✓ Cantidad del producto '{self.nombre}' actualizada a {self.cantidad} unidades")
    
    def calcular_valor_total(self):
        """
        Calcula el valor total del producto (precio × cantidad).
        
        Returns:
            float: El valor total del producto
        """
        return self.precio * self.cantidad
    
    def __str__(self):
        """
        Representación en string del producto.
        
        Returns:
            str: Información formateada del producto
        """
        valor_total = self.calcular_valor_total()
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f} | Cantidad: {self.cantidad} | Valor Total: ${valor_total:.2f}"


class Inventario:
    """Clase para gestionar una colección de productos."""
    
    def __init__(self):
        """Constructor del Inventario que inicializa una lista vacía de productos."""
        self.productos = []
    
    def agregar_producto(self, producto):
        """
        Añade un producto al inventario.
        
        Args:
            producto (Producto): Objeto de tipo Producto a añadir
            
        Raises:
            TypeError: Si el objeto no es de tipo Producto
        """
        if not isinstance(producto, Producto):
            raise TypeError("El objeto debe ser de tipo Producto")
        
        # Verificar si el producto ya existe
        for prod in self.productos:
            if prod.nombre.lower() == producto.nombre.lower():
                raise ValueError(f"El producto '{producto.nombre}' ya existe en el inventario")
        
        self.productos.append(producto)
        print(f"✓ Producto '{producto.nombre}' agregado al inventario")
    
    def buscar_producto(self, nombre):
        """
        Busca un producto por su nombre (búsqueda insensible a mayúsculas/minúsculas).
        
        Args:
            nombre (str): El nombre del producto a buscar
            
        Returns:
            Producto: El producto encontrado o None si no existe
        """
        if not isinstance(nombre, str):
            raise TypeError("El nombre debe ser una cadena de texto (str)")
        
        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower().strip():
                return producto
        
        return None
    
    def calcular_valor_inventario(self):
        """
        Calcula el valor total de todos los productos en el inventario.
        
        Returns:
            float: El valor total del inventario
        """
        return sum(producto.calcular_valor_total() for producto in self.productos)
    
    def listar_productos(self):
        """
        Muestra todos los productos del inventario de forma formateada.
        """
        if not self.productos:
            print("\n📭 El inventario está vacío\n")
            return
        
        print("\n" + "="*100)
        print(f"{'INVENTARIO DE PRODUCTOS':^100}")
        print("="*100)
        
        for i, producto in enumerate(self.productos, 1):
            print(f"{i}. {producto}")
        
        print("="*100 + "\n")


def obtener_entrada_flotante(mensaje):
    """
    Obtiene una entrada flotante válida del usuario.
    
    Args:
        mensaje (str): El mensaje a mostrar al usuario
        
    Returns:
        float: El número ingresado por el usuario
    """
    while True:
        try:
            valor = float(input(mensaje))
            if valor < 0:
                print("❌ Error: El valor no puede ser negativo. Intente de nuevo.")
                continue
            return valor
        except ValueError:
            print("❌ Error: Ingrese un número válido. Intente de nuevo.")


def obtener_entrada_entero(mensaje):
    """
    Obtiene una entrada entera válida del usuario.
    
    Args:
        mensaje (str): El mensaje a mostrar al usuario
        
    Returns:
        int: El número entero ingresado por el usuario
    """
    while True:
        try:
            valor = int(input(mensaje))
            if valor < 0:
                print("❌ Error: La cantidad no puede ser negativa. Intente de nuevo.")
                continue
            return valor
        except ValueError:
            print("❌ Error: Ingrese un número entero válido. Intente de nuevo.")


def menu_principal():
    """
    Función que muestra el menú principal y procesa las opciones del usuario.
    """
    inventario = Inventario()
    
    print("\n" + "="*50)
    print(f"{'SISTEMA DE INVENTARIO':^50}")
    print("="*50 + "\n")
    
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Agregar producto")
        print("2. Buscar producto")
        print("3. Listar productos")
        print("4. Calcular valor total del inventario")
        print("5. Salir")
        print("-" * 25)
        
        opcion = input("Seleccione una opción (1-5): ").strip()
        
        if opcion == "1":
            try:
                nombre = input("Ingrese el nombre del producto: ").strip()
                if not nombre:
                    print("❌ Error: El nombre no puede estar vacío.")
                    continue
                
                precio = obtener_entrada_flotante("Ingrese el precio del producto: $")
                cantidad = obtener_entrada_entero("Ingrese la cantidad del producto: ")
                
                producto = Producto(nombre, precio, cantidad)
                inventario.agregar_producto(producto)
            
            except ValueError as e:
                print(f"❌ Error de valor: {e}")
            except TypeError as e:
                print(f"❌ Error de tipo: {e}")
        
        elif opcion == "2":
            try:
                nombre_buscar = input("Ingrese el nombre del producto a buscar: ").strip()
                if not nombre_buscar:
                    print("❌ Error: Ingrese un nombre válido.")
                    continue
                
                producto_encontrado = inventario.buscar_producto(nombre_buscar)
                
                if producto_encontrado:
                    print(f"\n✓ Producto encontrado:")
                    print(f"  {producto_encontrado}\n")
                else:
                    print(f"\n❌ El producto '{nombre_buscar}' no existe en el inventario.\n")
            
            except TypeError as e:
                print(f"❌ Error de tipo: {e}")
        
        elif opcion == "3":
            inventario.listar_productos()
        
        elif opcion == "4":
            valor_total = inventario.calcular_valor_inventario()
            print(f"\n💰 Valor total del inventario: ${valor_total:.2f}\n")
        
        elif opcion == "5":
            print("\n👋 ¡Hasta luego!")
            break
        
        else:
            print("\n❌ Opción no válida. Por favor, seleccione una opción entre 1 y 5.")


if __name__ == "__main__":
    menu_principal()
