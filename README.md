# PowerLab - Sistema de Gestión para Cadena de Gimnasios

## Descripción del Proyecto

PowerLab es un sistema computacional desarrollado en Python para la gestión administrativa de una cadena de gimnasios llamada "PowerLab". El sistema permite administrar sucursales (hasta 30), instructores con múltiples especialidades (CrossFit, HIIT, TRX, Pesas, Spinning, Cardio, Yoga, Zumba), clientes asignados a instructores y sucursales, mediciones periódicas con cálculos automáticos (IMC, categoría de IMC, ingesta de proteínas, vasos de agua diarios), historial de hasta 10 mediciones por cliente, generación de rutinas de ejercicios actuales divididas en áreas corporales (pecho y tríceps, bíceps, piernas y espalda), y administración de clases grupales (hasta 8 por sucursal) con matrícula de clientes (máximo 3 por cliente, respetando cupos).

Este proyecto aplica principios de Programación Orientada a Objetos (POO), utiliza arreglos unidimensionales (vectores), referencias entre clases y una base de datos MySQL para persistencia. Se implementa una interfaz de usuario en consola para interactuar de forma intuitiva.

## Estructura del Proyecto

```
powerlab/
├── main.py
├── manager.py
├── requirements.txt
├── models/
│   ├── __init__.py
│   ├── sucursal.py
│   ├── instructor.py
│   ├── cliente.py
│   ├── medicion.py
│   ├── clase_grupal.py
│   ├── rutina.py
│   └── ejercicio.py
├── services/
│   ├── __init__.py
│   ├── metrics.py
│   └── repository_mysql.py
├── sql/
│   └── schema.sql
```

- **main.py**: Punto de entrada con la interfaz de consola y menú interactivo.
- **manager.py**: Clase que coordina operaciones entre el repositorio y los cálculos métricos.
- **requirements.txt**: Dependencias del proyecto.
- **models/**: Clases que representan las entidades del dominio (Sucursal, Instructor, Cliente, Medición, Clase Grupal, Rutina, Ejercicio).
- **services/**: Servicios para cálculos métricos (metrics.py) y conexión a la base de datos (repository_mysql.py).
- **sql/**: Script para crear la base de datos y tablas en MySQL.

## 🛠️ 1. Requisitos Previos

Asegúrate de tener instalados los siguientes componentes. Las instrucciones varían según tu sistema operativo (Mac, Linux o Windows).

### Instalar Python 3.10 o Superior
- **Mac**: Usa Homebrew (instálalo desde https://brew.sh si no lo tienes). Ejecuta: `brew install python@3.12`. Verifica con `python3 --version`.
- **Linux**: Usa el gestor de paquetes. En Ubuntu/Debian: `sudo apt update && sudo apt install python3.12`. En Fedora: `sudo dnf install python3.12`. Verifica con `python3 --version`.
- **Windows**: Descarga el instalador desde https://www.python.org/downloads/. Marca "Add Python to PATH" durante la instalación. Verifica en CMD o PowerShell con `python --version`.

Si tienes múltiples versiones, usa `python3` en Mac/Linux o crea un alias en Windows.

### Instalar MySQL Community Server y MySQL Workbench
- **Mac**: Descarga MySQL Community Server y Workbench desde https://dev.mysql.com/downloads/mysql/ y https://dev.mysql.com/downloads/workbench/. Instala via DMG. Configura la contraseña root durante la instalación.
- **Linux**: En Ubuntu/Debian: `sudo apt update && sudo apt install mysql-server mysql-workbench`. En Fedora: `sudo dnf install mysql-server mysql-workbench`. Inicia el servicio: `sudo systemctl start mysqld` y configura root con `sudo mysql_secure_installation`.
- **Windows**: Descarga e instala MySQL Installer desde https://dev.mysql.com/downloads/installer/. Selecciona MySQL Server y Workbench. Configura la contraseña root durante la instalación.

Recuerda tu usuario (por defecto "root") y contraseña de MySQL. Si usas un usuario diferente, anótalo.

### Otras Consideraciones
- Asegúrate de que MySQL esté corriendo: En Mac/Linux: `mysql -u root -p`. En Windows: Usa Workbench o CMD con `mysql -u root -p`.
- Si tienes problemas con puertos (default 3306), verifica con `netstat` o `lsof` (Mac/Linux) o `netstat -ano` (Windows).

## 🗂️ 2. Crear la Carpeta del Proyecto

Abre una terminal (Terminal en Mac/Linux, CMD o PowerShell en Windows):
- `mkdir powerlab`
- `cd powerlab`

En Windows, si usas PowerShell, los comandos son los mismos. Si CMD, usa `md powerlab` para crear la carpeta.

## 📦 3. Crear la Estructura de Carpetas y Archivos

Dentro de `powerlab/`, crea las subcarpetas:
- **Mac/Linux**: `mkdir models services sql`
- **Windows**: `md models services sql`

Luego, crea los archivos vacíos (o copia el contenido después):
- **Mac/Linux**: `touch main.py manager.py requirements.txt models/__init__.py models/sucursal.py ...` (lista todos los archivos).
- **Windows**: Usa un editor como Notepad o VS Code para crearlos, o en PowerShell: `New-Item main.py, manager.py, ...`.

La estructura completa es como se muestra arriba.

## 📜 4. Copiar el Contenido de los Archivos

Copia el código proporcionado en los archivos correspondientes:
- `main.py`, `manager.py`, `requirements.txt`: Contenido general.
- `services/__init__.py`, `services/metrics.py`, `services/repository_mysql.py`: Servicios.
- `sql/schema.sql`: Script SQL.
- Para `models/`: Define clases como Sucursal, Instructor (con vector de especialidades), Cliente (con referencia a Instructor y Sucursal), Medicion (con cálculos), ClaseGrupal (con vector de clientes matriculados, max 3 por cliente), Rutina (vector de ejercicios por área), Ejercicio.

Si no tienes el código de models/, impleméntalos basados en POO: usa listas para vectores, referencias entre objetos.

## 🗄️ 5. Crear la Base de Datos en MySQL

1. Abre MySQL Workbench y conéctate con tu usuario (root) y contraseña.
2. Crea una nueva conexión si es necesario (localhost, puerto 3306).
3. Ejecuta el script:
   - Opción 1: En una pestaña de query, copia y pega el contenido de `schema.sql`.
   - Opción 2: Usa SOURCE: `SOURCE /ruta/completa/a/powerlab/sql/schema.sql;`
     - **Mac/Linux**: La ruta es absoluta, e.g., `/Users/tuusuario/powerlab/sql/schema.sql`.
     - **Windows**: Usa backslashes o dobles: `C:\\Users\\tuusuario\\powerlab\\sql\\schema.sql`.

Esto crea la BD `powerlab` con tablas para sucursales, instructores, especialidades, clientes, mediciones, clases y matrículas.

Verifica: Ejecuta `SHOW TABLES;` en Workbench.

## 📦 6. Instalar Dependencias de Python

Dentro de la carpeta `powerlab/`:
- **Mac/Linux/Windows**: `pip install -r requirements.txt` (o `pip3` si es necesario).

Esto instala `mysql-connector-python`. Si tienes virtualenv, actívalo primero: `python -m venv venv`, `source venv/bin/activate` (Mac/Linux) o `venv\Scripts\activate` (Windows).

## ⚙️ 7. Configurar Conexión a MySQL

En `services/repository_mysql.py` o `main.py`, edita:
- `RepositorioMySQL(user="root", password="tu_password", database="powerlab")`
- Cambia `"tu_password"` por tu contraseña real. Si el host no es localhost o puerto diferente, agrégalo (e.g., host="127.0.0.1", port=3306).
- En Windows, si usas autenticación Windows, ajusta según sea necesario.

Prueba la conexión ejecutando un script simple o maneja errores en el código.

## ▶️ 8. Ejecutar el Programa

- **Mac/Linux**: `python3 main.py`
- **Windows**: `python main.py`

Si hay errores de conexión, verifica MySQL running y credenciales.

## 🖥️ 9. Uso desde Consola

El menú se muestra:
```
--- PowerLab ---
1. Crear sucursal
2. Listar sucursales
3. Crear instructor
4. Crear cliente
5. Registrar medición
0. Salir
```

### Ejemplo de Flujo Detallado
1. **Crear Sucursal (1)**:
   - Código: S01 (único).
   - Provincia: San José.
   - Cantón: Central.
   - Correo: sj@powerlab.com.
   - Teléfono: 2222-2222.
   - Mensaje: "Sucursal creada."

2. **Listar Sucursales (2)**: Muestra lista con detalles.

3. **Crear Instructor (3)**:
   - Cédula: 123456789 (única).
   - Nombre: Ana Pérez.
   - Teléfono: 8888-8888.
   - Correo: ana@correo.com.
   - Fecha nacimiento: 1985-05-05 (YYYY-MM-DD).
   - Especialidades: CrossFit,HIIT (separadas por coma, vector).

4. **Crear Cliente (4)**:
   - Cédula: 222222222.
   - Nombre: Luis Gómez.
   - Teléfono: 9999-9999.
   - Correo: luis@correo.com.
   - Fecha nacimiento: 1995-07-10.
   - Sexo: M (M/F).
   - Instructor: 123456789 (existente).
   - Sucursal: S01 (existente).
   - Fecha inscripción: Automática (hoy).

5. **Registrar Medición (5)**:
   - Cédula cliente: 222222222.
   - Peso: 80 (kg).
   - Estatura: 1.75 (m).
   - Grasa %: 20.
   - Músculo %: 35.
   - (Sistema calcula IMC, categoría, proteínas, agua; max 10 por cliente).

Para clases y rutinas: Extiende el menú si implementado (no en base actual).

## ✅ 10. Verificar Datos en MySQL Workbench

En Workbench, ejecuta queries:
- `SELECT * FROM sucursales;`
- `SELECT * FROM instructores;`
- `SELECT * FROM especialidades;`
- `SELECT * FROM clientes;`
- `SELECT * FROM mediciones;`
- `SELECT * FROM clases;`
- `SELECT * FROM clases_clientes;`

¡Verás los registros insertados desde la app! Usa filtros como `WHERE cedula_cliente = '222222222';` para historial.

👉 Con estos pasos ya puedes:
- Correr `main.py` con menú interactivo.
- Crear y gestionar entidades.
- Persistir y consultar en MySQL.
- Extender para rutinas, clases y reportes (agrega opciones al menú).

Si errores: Verifica paths, permisos (chmod en Linux/Mac), firewall en Windows para MySQL.

## Contribuciones y Licencia
Proyecto académico. Para mejoras, contacta al autor. Sin licencia específica, uso educativo.

**Estudiante:** Jason Jesús Barrantes Sánchez  
**Universidad:** Lead University  
**Curso:** Minería de Datos, 3er cuatrimestre de 2025  
**Profesor:** Juan Murillo Morera
