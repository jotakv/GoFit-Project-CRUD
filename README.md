# GoFit · API de gestión del gimnasio

Proyecto académico de Factoría F5. La base común ofrece FastAPI, Swagger, cinco módulos y PostgreSQL mediante Psycopg 3. El objetivo es aprender a escribir SQL y probar una API en equipo.

El código está en app/, los tres scripts ordenados en sql/, las pruebas en tests/, las guías en docs/ y la integración continua en .github/workflows/. Trabajamos en ramas por historia y abrimos PR hacia develop.

[Arquitectura](docs/arquitectura.md) · [Modelo de datos](docs/diagrama-bd.md) · [Contrato HTTP](docs/api.md) · [Guía del equipo](docs/guia-desarrolladores.md) · [Informe US-00](docs/informe-implementacion-US00.md)


Necesitas Git, Python 3.12 y acceso a la terminal. Para inicializar una base vacía instala también el cliente PostgreSQL (psql). Abre una terminal en la carpeta donde guardas tus proyectos.

```bash
git clone https://github.com/jotakv/GoFit-Project-CRUD.git
cd GoFit-Project-CRUD
git switch chore/US-00-setup
```

En Windows PowerShell, ejecuta:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

En Linux o macOS:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Copia el ejemplo solo en la primera instalación. Edita .env localmente. En Supabase abre Connect en el proyecto rtdbmimdwyvdflegewom. Copia la URI PostgreSQL Direct o Session pooler, sustituye el marcador por la contraseña PostgreSQL codificada para URI y usa sslmode=require. El host directo facilitado es db.rtdbmimdwyvdflegewom.supabase.co, puerto 5432, usuario y base postgres. Si tu red solo admite IPv4, copia los parámetros exactos del Session pooler. Las claves HTTP pertenecen a otra interfaz.

### Preparar una base vacía de desarrollo

Confirma el host, la base, el propietario del entorno y la autorización. Si ya existe el esquema gofit, compara las tablas, columnas, claves e índices con sql/01 y sql/02 antes de acordar una migración aditiva. El siguiente comando prepara una base vacía en una sola transacción y solicita la contraseña sin guardarla en el historial. Sustituye HOST, USUARIO y BASE. Para Supabase exige TLS con el parámetro de conexión sslmode=require.

```bash
psql "host=HOST port=5432 user=USUARIO dbname=BASE sslmode=require" -W -X -1 -v ON_ERROR_STOP=1 -f sql/01_tablas.sql -f sql/02_relaciones.sql -f sql/03_datos.sql
```

### Arrancar y comprobar

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --reload
```

Abre http://127.0.0.1:8000/docs. Despliega GET /socios, pulsa **Try it out** y luego **Execute**. Con la semilla verás dos socios. En una segunda terminal con el entorno activado ejecuta `python -m pytest -v`. Para incluir integración define TEST_DATABASE_URL en el entorno con la URI de una base aislada inicializada con los tres scripts. Sin ella pytest omite esa prueba.

| Síntoma | Comprobación |
|---|---|
| Python no encuentra app | Ejecuta Uvicorn desde la carpeta que contiene requirements.txt. |
| PowerShell bloquea la activación | Ejecuta los comandos usando .\.venv\Scripts\python.exe en lugar de python. |
| /health responde y /health/db devuelve 503 | Revisa DATABASE_URL, contraseña codificada, acceso de red y parámetros de Connect. |
| /health/db responde pero /socios devuelve 500 | Comprueba esquema, columnas y permiso SELECT del usuario. |
| El esquema ya existe | Detén la inicialización. Contrasta el catálogo y prepara una migración revisada. |

## Enunciado original del bootcamp

# 🚀 Proyecto: Sistema de Gestión Personalizado

## 📋 Planteamiento

Eres parte de un equipo de desarrollo en una consultora tecnológica especializada en soluciones para pequeñas y medianas empresas. Tu equipo ha sido contactado por un emprendedor local que necesita digitalizar y optimizar la gestión de su negocio.

El cliente puede tener cualquier tipo de negocio: una escuela, una tienda en línea, un gimnasio, un restaurante, etc. El desafío es crear una solución personalizada que se adapte a las necesidades específicas del negocio elegido.

## 🎯 Objetivo

Desarrollar una API REST y una base de datos SQL que permitan al cliente gestionar eficientemente su negocio, reemplazando los métodos manuales actuales y preparando el negocio para un crecimiento futuro.

## 🛠️ Requisitos Técnicos

1. Base de datos SQL (PostgreSQL, MySQL, etc.) o NoSQL (MongoDB, Supabase, etc.)
2. API REST (usando Flask, FastAPI, Django REST Framework, etc.)
3. Documentación completa de la API
4. Tests unitarios y de integración
5. Control de versiones con Git y GitHub
6. Gestión del proyecto con metodologías ágiles (SCRUM)

## 📅 Plazos

Dos semanas.

## 📦 Entregables

1. Diagrama ER de la base de datos
2. Repositorio en GitHub con código fuente
3. Documentación de la API (Swagger o similar)
4. Suite de tests completa y pasando
5. Documento de retrospectiva del proyecto
6. Tablero Kanban (Trello, Jira, etc.) con historias de usuario

## 🏆 Niveles de Entrega

###  🟢 Nivel Esencial

- Mínimo 3 tablas relacionadas en la base de datos
- API REST con operaciones CRUD básicas
- Tests unitarios para cada endpoint
- Documentación en Markdown
- Gestión de proyecto con Kanban
- Variables de entorno para datos sensibles
- Logging básico
- Manejo de excepciones simple

### 🟡 Nivel Medio

- Estructura de base de datos más compleja (5+ tablas)
- Documentación interactiva (Swagger)
- Manejo avanzado de errores con códigos HTTP apropiados
- Exportación de datos a CSV
- Filtrado y paginación en endpoints GET

### 🟠 Nivel Avanzado

- Autenticación con JWT
- Roles de usuario y permisos
- Caché de respuestas para optimizar rendimiento
- Implementación de websockets para actualizaciones en tiempo real

### 🔴 Nivel Experto

- Contenedorización con Docker
- Despliegue en la nube (AWS, Google Cloud, etc.)
- Integración con servicios externos (pagos, notificaciones, etc.)
- Interfaz de usuario básica (web o móvil)

## 🌟 Competencias:
- Diseñar y gestionar bases de datos
- Diseñar de back-end de aplicaciones
- Implementar tests de calidad
- Gestionar equipos técnicos
- Configura y automatiza su entorno de trabajo
