# BecasYs

Aplicación de escritorio para registrar y buscar verificaciones de becas y socios de un fondo becario. Está hecha en Python, con CustomTkinter para las pantallas y SQLite para los datos.

Es un proyecto de cuando trabajé en Foro Productivo, a fines de 2025. Participé en el análisis (mundo del problema, requerimientos funcionales y no funcionales), el diseño y el desarrollo. **Quedó sin terminar por falta de tiempo.**

![Búsqueda de registros](docs/busqueda.png)

## Qué hace

- **Ingreso con usuario y contraseña**, con dos roles: administrador y becaria.
- **Carga y edición de verificaciones:** nombre, DNI, tipo de trámite, estado y observaciones.
- **Búsqueda** por nombre, DNI, tipo de trámite y estado. Con doble clic se abre el registro para editarlo.
- **Administración**, solo para el administrador: alta y baja de usuarios, cambio de contraseña y exportación de las verificaciones a CSV.
- **Importación de una planilla de Excel** con los socios, para verla en una tabla.

| Menú principal | Carga de una verificación | Socios importados desde Excel |
| --- | --- | --- |
| ![Menú principal](docs/menu.png) | ![Formulario de carga](docs/formulario.png) | ![Tabla con los socios importados](docs/importar-excel.png) |

Los datos de las capturas son inventados.

## Cómo ejecutarla

Hace falta Python 3.10 o más nuevo. En Linux, además, el paquete `python3-tk`.

```bash
git clone https://github.com/IGNACIOBONGIOVANNI/becasys.git
cd becasys
pip install -r requirements.txt
python run.py
```

La primera vez crea la base en `data/app.db` y un usuario de prueba: `admin`, con contraseña `admin123`.

## Cómo está organizada

| Archivo | Qué contiene |
| --- | --- |
| `run.py` | Punto de entrada |
| `becasys/app.py` | Ventana principal y cambio de pantallas |
| `becasys/database.py` | Tablas, usuarios, verificaciones, búsqueda y exportación |
| `becasys/styles.py` | Colores, tipografías y estilo de las tablas |
| `becasys/ui/` | Una clase por pantalla: ingreso, menú, formulario, búsqueda, socios y administración |

## Qué quedó pendiente

- Guardar en la base los socios que se importan desde Excel. Hoy solo se muestran en pantalla.
- Registrar los pagos y los padrinos.
- Pasar de SQLite a MySQL.
- Reforzar las contraseñas antes de un uso real: hoy se guardan con SHA-256 sin sal y hay un administrador por defecto.

El código es el de diciembre de 2025, con un solo arreglo posterior: la importación de Excel fallaba porque `pandas` se importaba dentro de otra función.
