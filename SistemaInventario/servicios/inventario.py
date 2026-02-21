import os
from modelos.producto import Producto

class Inventario:

    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        self.cargar_desde_archivo()

    # ===============================
    # CARGAR INVENTARIO DESDE ARCHIVO
    # ===============================
    def cargar_desde_archivo(self):
        try:
            if not os.path.exists(self.archivo):
                # Si el archivo no existe lo crea
                with open(self.archivo, "w", encoding="utf-8"):
                    pass
                print(" Archivo inventario.txt creado.")
                return

            with open(self.archivo, "r", encoding="utf-8") as archivo:
                for linea in archivo:
                    datos = linea.strip().split(",")

                    if len(datos) != 4:
                        continue  # Ignora líneas corruptas

                    id_producto, nombre, cantidad, precio = datos
                    producto = Producto(
                        id_producto,
                        nombre,
                        int(cantidad),
                        float(precio)
                    )
                    self.productos.append(producto)

            print(" Inventario cargado correctamente.")

        except FileNotFoundError:
            print("  Archivo no encontrado.")
        except PermissionError:
            print("  No tienes permisos para leer el archivo.")
        except Exception as e:
            print(f"  Error inesperado al cargar archivo: {e}")

    # ===============================
    # GUARDAR INVENTARIO EN ARCHIVO
    # ===============================
    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w", encoding="utf-8") as archivo:
                for producto in self.productos:
                    linea = f"{producto.id},{producto.nombre},{producto.cantidad},{producto.precio}\n"
                    archivo.write(linea)

            print("💾 Inventario guardado en archivo correctamente.")

        except PermissionError:
            print(" No tienes permisos para escribir en el archivo.")
        except Exception as e:
            print(f" Error al guardar archivo: {e}")

    # ===============================
    # AÑADIR PRODUCTO
    # ===============================
    def añadir_producto(self, producto):
        self.productos.append(producto)
        self.guardar_en_archivo()
        print("  Producto añadido exitosamente.")

    # ===============================
    # ELIMINAR PRODUCTO
    # ===============================
    def eliminar_producto(self, id_producto):
        for producto in self.productos:
            if producto.id == id_producto:
                self.productos.remove(producto)
                self.guardar_en_archivo()
                print("  Producto eliminado correctamente.")
                return

        print("  Producto no encontrado.")

    # ===============================
    # ACTUALIZAR PRODUCTO
    # ===============================
    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        for producto in self.productos:
            if producto.id == id_producto:

                if nueva_cantidad is not None:
                    producto.cantidad = nueva_cantidad

                if nuevo_precio is not None:
                    producto.precio = nuevo_precio

                self.guardar_en_archivo()
                print(" Producto actualizado correctamente.")
                return

        print(" Producto no encontrado.")

    # ===============================
    # BUSCAR PRODUCTO
    # ===============================
    def buscar_producto(self, nombre):
        return [p for p in self.productos if nombre.lower() in p.nombre.lower()]

    # ===============================
    # MOSTRAR INVENTARIO
    # ===============================
    def mostrar_inventario(self):
        if not self.productos:
            print(" Inventario vacío.")
            return

        for producto in self.productos:
            print(producto)