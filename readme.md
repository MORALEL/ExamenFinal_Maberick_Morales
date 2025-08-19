## Requisitos
- Python 3.x
- pyodbc (solo si se usa sqlserver.py)
- SQL Server con la base de datos ExamenFinal y tabla estudiante


## Descripción de Archivos

### `simulacion.py`
Contiene la clase `BaseDatosSimulada`, que simula una base de datos con registros de mensajes y misiones. Útil para pruebas sin conexión a una base de datos real.

- `calcular_pk(consecutivo)`: Calcula una clave primaria basada en un número.
- `obtener_mensaje_por_pk(pk)`: Devuelve un mensaje y sus misiones por ID.

### `sqlserver.py`
Permite conectarse a una base de datos SQL Server y recuperar mensajes reales.

- `conexion()`: Establece conexión con la base de datos `ExamenFinal`.
- `calcular_pk(consecutivo)`: Igual que en la simulación.
- `obtener_mensaje_por_pk(cursor, pk)`: Recupera mensaje y misiones desde la tabla `estudiante`.

### `utils.py`
Funciones auxiliares para transformar los mensajes según las misiones:

- `normalizar_espacios(texto)`: Elimina espacios extra.
- `capitalizar_titulo(texto)`: Convierte el texto a formato título.
- `verificar_punto_final(texto)`: Añade punto final si falta.
- `eliminar_caracteres_especiales(texto)`: Elimina caracteres especiales al inicio y final.
- `reemplazar_guiones_por_espacios(texto)`: Convierte guiones en espacios.
