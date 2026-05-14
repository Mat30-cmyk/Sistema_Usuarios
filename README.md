# Sistema Modular de Configuración y Gestión de Usuarios

## Descripción

Este proyecto corresponde al desarrollo de la actividad **GA1-220501093-04-AA1-EV06 – Python avanzado: Entornos Virtuales, Gestión de Dependencias, Variables de Entorno y Modularización**.

La aplicación fue desarrollada en Python utilizando una estructura modular profesional, implementando buenas prácticas relacionadas con:

- Entornos virtuales
- Gestión de dependencias
- Variables de entorno
- Modularización
- Manejo de excepciones
- Organización por paquetes y módulos

El sistema permite gestionar usuarios desde consola mediante funcionalidades como registro, listado y búsqueda de usuarios, validando correctamente los datos ingresados por el usuario.

---

# Objetivo

Desarrollar una aplicación modular en Python que permita gestionar usuarios desde consola utilizando:

- Entornos virtuales
- Gestión de dependencias
- Variables de entorno
- Módulos y paquetes
- Manejo estructurado del proyecto

---

# Estructura del Proyecto

```bash
sistema_usuarios/
│
├── app/
│   │── __init__.py
│   │
│   ├── usuarios/
│   │   │── __init__.py
│   │   │── gestor.py
│   │   └── validaciones.py
│   │
│   └── config/
│       │── __init__.py
│       └── settings.py
│
├── images/
│
├── .env
├── .env.example
├── main.py
├── requirements.txt
└── README.md
```

---

# Cómo crear el entorno virtual

## Crear entorno virtual

```bash
py -m venv Sistema_Usuarios
```

## Activar entorno virtual en Windows

```bash
.\Sistema_Usuarios\Scripts\activate
```

Cuando el entorno virtual se activa correctamente, la terminal mostrará algo similar a:

```bash
(Sistema_Usuarios)
```

---

# Cómo instalar dependencias

## Instalar python-dotenv

```bash
pip install python-dotenv
```

## Generar archivo requirements.txt

```bash
pip freeze > requirements.txt
```

## Instalar dependencias desde requirements.txt

```bash
pip install -r requirements.txt
```

---

# Cómo ejecutar el proyecto

Ejecutar el sistema desde la terminal:

```bash
py main.py
```

---

# Explicación de módulos y paquetes

## gestor.py

Este módulo se encarga de:

- Registrar usuarios
- Listar usuarios
- Buscar usuarios
- Gestionar la lógica principal del sistema

---

## validaciones.py

Este módulo contiene las validaciones necesarias para:

- Validar nombres vacíos
- Validar edades
- Controlar errores de entrada de datos

---

## settings.py

Este módulo permite:

- Leer variables de entorno
- Configurar parámetros del sistema
- Cargar configuraciones utilizando `python-dotenv`

---

# Variables de Entorno

El proyecto utiliza un archivo `.env` para almacenar configuraciones sensibles y parámetros generales del sistema.

## Archivo `.env`

```env
APP_NAME=Sistema Usuarios
APP_VERSION=1.0
ADMIN_USER=admin
```

## Lectura de variables en Python

```python
import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME")
APP_VERSION = os.getenv("APP_VERSION")
ADMIN_USER = os.getenv("ADMIN_USER")
```

---

# Capturas

## Crear entorno virtual

![Crear entorno virtual](/images/crear_entorno.png)

---

## Activar entorno virtual

![Activar entorno](/images/activar_entorno.png)

### debe aparecer:

![Activar entorno](/images/visualizacion.png)

---

## Desactivar entorno virtual

![Desactivar entorno](/images/desactivar_entorno.png)

### debe desaparecer el `(Sistema_Usuarios)`:

![Desactivar entorno](/images/visualizacion_desactivar_entorno.png)

---

## Instalación de dependencias

![Instalación dependencias](/images/pip_install.png)

---

## Archivo requirements.txt

![Requirements](/images/requirements.png)

---

## Ejecución del sistema

![Sistema ejecutándose](/images/ejecucion_sistema.png)

---

## Variables de entorno funcionando

![Variables de entorno](/images/variables_entorno_1.png)

---

![Variables de entorno](/images/variables_entorno_2.png)

---

![Variables de entorno](/images/variables_entorno_1.png)

---

# Reflexión Final

El desarrollo de este proyecto permitió fortalecer competencias relacionadas con la organización y estructuración profesional de aplicaciones en Python, aplicando conceptos fundamentales utilizados en entornos reales de desarrollo backend.

La implementación de entornos virtuales facilitó el aislamiento de dependencias del proyecto, evitando conflictos entre librerías y garantizando un entorno de trabajo más controlado y estable. Asimismo, el uso de `requirements.txt` permitió gestionar las dependencias de manera organizada y reproducible.

Por otra parte, la modularización del sistema contribuyó a separar responsabilidades en diferentes módulos y paquetes, mejorando la legibilidad, mantenibilidad y escalabilidad del código. Esta organización permite que futuras funcionalidades puedan integrarse de forma más sencilla y ordenada.

El uso de variables de entorno mediante `python-dotenv` también representó una práctica importante dentro del desarrollo seguro de aplicaciones, ya que permite gestionar configuraciones sensibles sin exponer información directamente en el código fuente.

Finalmente, esta actividad permitió afianzar buenas prácticas de desarrollo en Python, fortalecer el manejo de dependencias y comprender la importancia de construir proyectos con una estructura limpia, reutilizable y orientada a estándares profesionales de desarrollo de software.

---

# Video de Reflexión

Link del video en YouTube:

```txt
falta el video por que lo voy arealizar despues
```