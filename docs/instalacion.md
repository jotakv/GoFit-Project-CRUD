# Instalación de GoFit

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
