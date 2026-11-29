# Contrato HTTP de US-00

Las tres operaciones son GET, sin parámetros ni cuerpo. Las respuestas usan JSON. Ejecuta los ejemplos desde una terminal con la API arrancada.

| Petición | Respuesta 200 | Fallos |
|---|---|---|
| `curl http://127.0.0.1:8000/health` | `{"estado":"ok","aplicacion":"GoFit"}` | Independiente de la base |
| `curl http://127.0.0.1:8000/health/db` | `{"estado":"ok","base_datos":"conectada"}` | 503 si falla la conexión |
| `curl http://127.0.0.1:8000/socios` | Lista ordenada por id, incluidos socios inactivos. Una tabla vacía devuelve `[]`. | 503 sin conexión, 500 ante un error SQL |

Ejemplo de un elemento del listado:

```json
{"id":1,"nombre":"Ana","apellidos":"Ejemplo","email":"ana@example.com","telefono":null,"fecha_alta":"2026-11-29","activo":true}
```

Un fallo de conexión devuelve `{"detail":"Base de datos no disponible"}`. Consulta /docs para ejecutar peticiones y /openapi.json para leer el contrato. En futuras historias se usarán 201 para creación, 204 para éxito sin cuerpo, 400 para reglas de negocio, 404 para registros ausentes, 409 para conflictos y 422 para entradas inválidas.
