# Cómo llega una petición a PostgreSQL

```mermaid
flowchart TD
    UI[Swagger UI] -->|HTTP local| U[Uvicorn]
    U --> A[FastAPI]
    A --> H[Estado]
    A --> S[Router de socios]
    A --> R[Otros cuatro routers]
    H -->|health/db| DB[database.py y Psycopg 3]
    S --> DB
    DB --> P[PostgreSQL en Supabase]
```

main.py crea la aplicación, registra routers y traduce excepciones. Cada entidad tiene un módulo con su prefijo. Socios ejecuta el SELECT y Pydantic valida la respuesta. Membresías, entrenadores, clases e inscripciones reservan su espacio para la siguiente historia. Swagger descubre operaciones registradas.

```mermaid
sequenceDiagram
    participant UI as Swagger
    participant API as FastAPI
    participant S as Socios
    participant P as PostgreSQL
    UI->>API: GET /socios
    API->>S: listar_socios()
    S->>P: Abrir conexión y fijar zona horaria
    S->>P: SELECT ordenado
    P-->>S: Filas
    S-->>API: Cerrar transacción y devolver lista
    API-->>UI: JSON validado
```

Una conexión dura una operación de negocio. Al entrar en `with conexion() as db` se fija Europe/Madrid. La salida normal confirma la transacción y cierra la conexión. Una excepción provoca rollback y cierre. Mantén todas las sentencias de una operación dentro del mismo bloque. READ COMMITTED utiliza una nueva vista de datos confirmados en cada sentencia.

### US-10 y la última plaza

En una transacción, bloquea primero el socio y después la fila de la clase mediante SELECT FOR UPDATE. Tras adquirir los bloqueos, consulta en otra sentencia la cobertura de membresía y cuenta inscripciones vigentes por clase y fecha. Si hay plaza, inserta y confirma. La segunda petición espera y vuelve a contar después del primer commit. Todos los escritores que afectan al aforo deben seguir el mismo protocolo. El índice único parcial impide duplicar una reserva vigente. La atomicidad conserva el estado si una validación falla. Para membresías sin solapamientos, serializa las modificaciones por socio.

### Decisiones del equipo

Se mantienen cinco tablas, módulos síncronos y SQL directo para practicar SQL y transacciones. ORM, capas genéricas, frontend, autenticación y despliegue público quedan fuera de US-00. La baja lógica conserva el historial. En historias posteriores se comprobará cobertura tanto al reservar como al celebrar la clase. Acordar si pueden cubrir ambas fechas membresías sucesivas, cuándo surte efecto una cancelación y cómo reconciliar vencimientos. La baja de un socio y la pérdida de cobertura deben cancelar las inscripciones futuras afectadas dentro de la misma transacción. Antes de reasignar entrenadores o cambiar horarios, decidir cómo preservar el dato histórico, pues una inscripción referencia la clase recurrente actual.
