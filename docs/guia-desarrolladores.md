# De una historia a una pull request

Concreta un ejemplo con el Product Owner y define la respuesta y el error esperados. Parte de develop actualizado y abre una rama por historia. Para US-01, Kevin puede empezar por el caso de email duplicado. US-07 avanza en paralelo. US-05 requiere socios y US-02 debe coordinar la cancelación de reservas.

El router ya define el prefijo. Declara la ruta relativa en app/socios.py. Ejemplo didáctico para el futuro:

```python
from pydantic import BaseModel, EmailStr

class DatosAlta(BaseModel):
    nombre: str
    apellidos: str
    email: EmailStr

@router.post("", status_code=201)
def alta(datos: DatosAlta):
    try:
        with conexion() as db:
            return db.execute(
                "INSERT INTO gofit.socios (nombre, apellidos, email) "
                "VALUES (%s, %s, %s) RETURNING id",
                (datos.nombre, datos.apellidos, datos.email),
            ).fetchone()
    except psycopg.errors.UniqueViolation:
        raise HTTPException(status_code=409, detail="Email ya registrado")
```

Importa psycopg y HTTPException al incorporar este ejemplo. El bloque externo captura el error después del rollback. Los parámetros se pasan separados del SQL. Para buscar, editar y dar de baja, las sentencias de referencia son:

```python
db.execute("SELECT id FROM gofit.socios WHERE id = %s", (socio_id,))
db.execute("UPDATE gofit.socios SET telefono = %s WHERE id = %s", (telefono, socio_id))
db.execute("UPDATE gofit.socios SET activo = false WHERE id = %s", (socio_id,))
```

La última sentencia es el borrado lógico. Para la historia completa añade la cancelación de reservas futuras en la misma transacción. Comprueba si la fila existe. Prueba con TestClient la respuesta correcta, la validación 422 y el conflicto 409. En integración usa una base aislada. Nunca interpolar entradas en SQL.

```bash
git switch develop
git pull --ff-only
git switch -c feature/US-01-alta-socio
python -m pytest -v
git add app/socios.py tests/test_socios.py
git commit -m "feat: registrar socios con email único"
git push -u origin feature/US-01-alta-socio
```

Abre PR hacia develop, enlaza la historia, copia los resultados y solicita una revisión. El revisor debe poder ejecutar la prueba desde cero y explicar la transacción.
