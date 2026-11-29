# US-00 · Informe de implementación

Base funcional lista para revisión por Lia. Se validaron instalación, API, SQL y CI. Queda pendiente la verificación en el proyecto Supabase indicado y la reproducción por otro integrante.

### Origen y entrega

Repositorio jotakv/GoFit-Project-CRUD. Al iniciar, main apuntaba a 28de141, precedido por 609cf72. Solo README.md estaba versionado. No había develop, rama US-00, variables de ejemplo ni PR abierta. La búsqueda de issues por US-00 no devolvió resultados. Se creó develop en el mismo commit y se publicaron cambios únicamente en chore/US-00-setup. La [PR #1](https://github.com/jotakv/GoFit-Project-CRUD/pull/1) queda en borrador. [Primera ejecución de CI aprobada](https://github.com/jotakv/GoFit-Project-CRUD/actions/runs/46275571543).

### Inventario

README.md incorpora instrucciones y conserva el enunciado previo. Los demás archivos del árbol son nuevos.

```text
README.md
.env.example
.gitignore
requirements.txt
app/
  __init__.py  main.py  database.py  socios.py  membresias.py
  entrenadores.py  clases.py  inscripciones.py
sql/
  01_tablas.sql  02_relaciones.sql  03_datos.sql
tests/
  __init__.py  conftest.py  test_database.py  test_health.py  test_socios.py
docs/
  arquitectura.md  diagrama-bd.md  api.md  instalacion.md
  guia-desarrolladores.md  informe-implementacion-US00.md
.github/
  workflows/ci.yml
  pull_request_template.md
```

### Fuentes y decisiones

El mensaje identifica dos veces jotakv como destino; la referencia anterior a gabrielq03 se sustituyó. El ejemplo breve muestra psycopg2, mientras que la arquitectura, los criterios y el patrón transaccional exigen Psycopg 3. Se adoptó el controlador de la especificación completa. El plan esencial y las guías anteriores contemplaban planes, más tablas, ORM y Docker. La arquitectura actual usa cinco tablas, Python síncrono y SQL explícito. Del documento US00 de base de datos se conservan los tres scripts y el flujo por PR. El documento funcional orienta las siguientes historias; prevalece la doble comprobación de cobertura solicitada para reservas.

### Validación y bloqueos

Python 3.12.14 en entorno limpio, compilación correcta. PostgreSQL 16.2 vacío aceptó los tres scripts en una transacción. Se crearon cinco tablas, cuatro FK, cinco índices explícitos y nueve registros ficticios. Uvicorn devolvió 200 en /health, /health/db, /socios, /docs y /openapi.json. Pytest ejecutó diez casos, incluidos fallo de conexión, error SQL saneado, lista vacía y lectura real. Todos aprobaron. Starlette emitió un aviso de deprecación de AnyIO en TestClient. El pipeline repite la integración en PostgreSQL efímero.

El proyecto rtdbmimdwyvdflegewom no figuraba entre los accesibles. Falta una conexión PostgreSQL autorizada con contraseña; no se inspeccionaron sus tablas ni se aplicaron scripts remotos. Cuando haya acceso, consultar information_schema.columns, table_constraints, key_column_usage y pg_indexes para gofit. Comparar tipos, defaults, nulabilidad, índices y FK con sql/01 y sql/02; revisar diferencias con Lia antes de preparar una migración aditiva. Un nombre de proyecto coincidente no acredita identidad. Rotar la clave secreta compartida previamente. El fichero .env está excluido de Git.

### Aceptación

| Criterio | Estado | Evidencia | Observaciones |
|---|---|---|---|
| CA-01 Estructura común | Verificado | app/ y cinco módulos | — |
| CA-02 Instalación | Verificado | Entorno limpio Python 3.12.14 | — |
| CA-03 Arranque | Verificado | Uvicorn en localhost | — |
| CA-04 Swagger | Verificado | /docs 200 | — |
| CA-05 Salud API | Verificado | /health 200 y JSON probado | — |
| CA-06 Conexión reutilizable | Verificado | conexion(), zona horaria contrastada en PG16 | Entorno aislado. Supabase pendiente. |
| CA-07 Salud DB | Verificado | 200 con PostgreSQL local y 503 con fallo simulado | Entorno aislado. Supabase pendiente. |
| CA-08 Cinco tablas | Verificado | DDL y semillas aplicados desde cero | Entorno aislado. Supabase pendiente. |
| CA-09 Consulta socios | Verificado | HTTP 200 con datos reales de la base de pruebas | Entorno aislado. Supabase pendiente. |
| CA-10 Entorno privado | Verificado | git check-ignore .env y ejemplo ficticio | — |
| CA-11 Routers | Verificado | Cinco módulos registrados | — |
| CA-12 Pruebas | Verificado | 10 aprobadas | — |
| CA-13 CI de PR | Verificado | Ejecución 46275571543 aprobada hacia develop | — |
| CA-14 Documentación | Verificado | README y seis documentos técnicos | — |
| CA-15 Reproducibilidad por otro integrante | Pendiente de confirmación | Instalación Linux comprobada; pendiente repetición por un compañero en su equipo | — |

### Arranque y siguientes historias

Sigue [la instalación](instalacion.md), ejecuta `python -m uvicorn app.main:app --host 127.0.0.1 --reload` y comprueba /docs. US-01 puede comenzar con el modelo de entrada y pruebas de alta y duplicado. US-07 puede avanzar en paralelo. Antes de US-02 y US-05 acordar fechas efectivas, historial y cancelación de inscripciones. El CRUD restante, autenticación y despliegue quedan fuera de esta entrega.
