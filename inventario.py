from producto import Producto

class Inventario:
    """
    Clase que gestiona una colección de productos.
    """

    def __init__(self):
        self.productos = []  # Lista de objetos Producto

    def agregar_producto(self, producto):
        """
        Agrega un producto si el ID no está repetido.
        """
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("⚠️ Error: Ya existe un producto con ese ID.")
                return
        self.productos.append(producto)
        print("✅ Producto agregado con éxito.")

    def eliminar_producto(self, id_producto):
        """
        Elimina un producto por su ID.
        """
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                print("🗑️ Producto eliminado con éxito.")
                return
        print("⚠️ Error: No se encontró el producto con ese ID.")

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        """
        Actualiza la cantidad o precio de un producto por su ID.
        """
        for p in self.productos:
            if p.get_id() == id_producto:
                if nueva_cantidad is not None:
                    p.set_cantidad(nueva_cantidad)
                if nuevo_precio is not None:
                    p.set_precio(nuevo_precio)
                print("🔄 Producto actualizado con éxito.")
                return
        print("⚠️ Error: No se encontró el producto con ese ID.")

    def buscar_producto(self, nombre):
        """
        Busca productos que contengan el nombre dado.
        """
        resultados = [p for p in self.productos if nombre.lower() in p.get_nombre().lower()]
        if resultados:
            print("🔎 Resultados de búsqueda:")
            for p in resultados:
                print(p)
        else:
            print("⚠️ No se encontraron productos con ese nombre.")

    def mostrar_productos(self):
        """
        Muestra todos los productos en el inventario.
        """
        if not self.productos:
            print("📦 El inventario está vacío.")
        else:
            print("📋 Lista de productos en el inventario:")
            for p in self.productos:
                print(p)
