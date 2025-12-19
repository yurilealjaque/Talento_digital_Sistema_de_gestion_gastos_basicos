# Sistema de Gestión de Gastos (Python - Consola)

## Descripción General

Este programa es una aplicación de consola hecha en Python para administrar gastos básicos. Permite registrar gastos y manejarlos con operaciones CRUD (crear, leer, actualizar, eliminar). Además, permite guardar los gastos en un archivo CSV para no perderlos al cerrar el programa, y cargarlos nuevamente cuando el programa se vuelve a ejecutar.

## Funcionalidades Principales

1. **Crear gasto** (ID automático)
2. **Buscar gasto por ID**
3. **Editar gasto** (si dejas un campo vacío, se mantiene el valor actual)
4. **Borrar gasto** (pide confirmación antes de eliminar)
5. **Listar todos los gastos**
6. **Guardar en CSV** (genera/actualiza `gastos.csv`)
7. **Cargar desde CSV** (recupera los gastos guardados)

**Funcionalidad extra agregada (opcional):**
8. **Listar gastos por categoría** (filtra y muestra solo los gastos de una categoría)

## Cómo Funciona el Programa (Idea Central)

El programa guarda los gastos en memoria mientras está corriendo. Eso significa que si cierras el programa sin guardar, los datos se pierden. Para evitar esto, existe la opción de guardar en CSV y luego cargar.

### Flujo típico:

1. Creas gastos
2. Guardas (opción 6)
3. Sales (opción 0)
4. Al abrir de nuevo, cargas (opción 7) y sigues trabajando

## Estructura del Proyecto

El proyecto está dividido en módulos para mantener el código ordenado:

### `main.py`
Es el punto de entrada del programa. Llama al menú principal.

### `menu.py`
Muestra el menú y controla el flujo. Según la opción ingresada por el usuario, llama funciones del CRUD o del módulo CSV.

### `crud.py`
Contiene la lógica principal de gestión de gastos. Aquí se crean, buscan, editan, eliminan y listan los gastos.
También contiene funciones auxiliares para encontrar un gasto por ID o calcular el siguiente ID automático.

### `validaciones.py`
Contiene funciones que validan los datos ingresados por el usuario, por ejemplo:
- textos no vacíos
- monto numérico y mayor que 0
- ID numérico y mayor que 0
- fecha válida en formato YYYY-MM-DD (con datetime)

### `archivos_csv.py`
Se encarga de guardar los gastos en un archivo CSV y cargarlos desde ese archivo.

## Formato de Datos en Memoria

Los gastos se guardan en una lista, donde cada elemento es un diccionario que usa el ID como clave. Ejemplo:

```python
gastos = [
    {"1": {"descripcion": "Pan", "categoria": "comida", "monto": 1200.0, "fecha": "2025-12-18"}},
    {"2": {"descripcion": "Metro", "categoria": "transporte", "monto": 850.0, "fecha": "2025-12-18"}}
]
```

- El ID se guarda como texto (`"1"`, `"2"`, `"3"`...) porque se usa como clave del diccionario.
- El programa genera automáticamente el ID al crear un gasto.

## Cómo se Genera el ID

Cuando se crea un gasto, el programa calcula el siguiente ID usando el máximo ID existente y sumándole 1.
Si no hay gastos, el primer ID será 1.

## Cómo Usar el Programa (Paso a Paso Simple)

### 1. Ejecutar el programa:
```bash
python main.py
```

### 2. Crear un gasto:
- Elegir opción 1
- Ingresar descripción, categoría, monto y fecha
- El programa mostrará: "Gasto creado con ID: X" (ese X es el ID)

### 3. Buscar un gasto por ID:
- Elegir opción 2
- Escribir el ID que te salió al crear o que viste en la lista

### 4. Listar todos:
- Elegir opción 5
- Te muestra todos los gastos y sus IDs

### 5. Guardar en CSV:
- Elegir opción 6
- Se crea o actualiza el archivo `gastos.csv`

### 6. Cargar desde CSV:
- Elegir opción 7
- El programa lee `gastos.csv` y carga la lista en memoria

## Archivo CSV (Cómo se Guarda)

Cada gasto se guarda como una línea en un archivo llamado `gastos.csv` usando separador `;`.

**Ejemplo de línea:**
```
id;descripcion;categoria;monto;fecha
1;Pan;comida;1200.0;2025-12-18
```

## Validación de Fecha con Datetime

Para asegurar que la fecha sea real y no solo un formato, se usa `datetime.strptime` con el formato `%Y-%m-%d`.
Esto evita fechas inválidas como `2025-13-90`.

## Requisitos

- Python 3
- No se usan librerías externas

## Mejoras Futuras (Ideas Opcionales)

- Mostrar total gastado
- Total por categoría
- Buscar por palabra en descripción
- Listar por rango de fechas
- Usar el módulo `csv` de Python para escribir/leer CSV de forma más robusta
- Cambiar estructura interna a diccionario para búsquedas más rápidas