## 💾 Persistencia de Datos

El sistema ahora almacena la información en un archivo `inventario.txt`.

Características implementadas:

- Carga automática de datos al iniciar.
- Creación automática del archivo si no existe.
- Manejo de excepciones:
  - FileNotFoundError
  - PermissionError
  - Errores generales
- Notificación al usuario sobre éxito o fallo de operaciones.