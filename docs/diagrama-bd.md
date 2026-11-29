# Modelo relacional y diccionario

Modelo construido y verificado en PostgreSQL 16.2 aislado. El catálogo del proyecto de Supabase queda pendiente de contraste.

```mermaid
erDiagram
socios ||--o{ membresias : tiene
socios ||--o{ inscripciones : reserva
entrenadores ||--o{ clases : imparte
clases ||--o{ inscripciones : recibe
socios {
    integer id PK
    text nombre
    text apellidos
    text email
    text, telefono
    date fecha_alta
    boolean activo
}
entrenadores {
    integer id PK
    text nombre
    text apellidos
    text email
    text especialidad
    boolean activo
}
membresias {
    integer id PK
    integer socio_id FK
    date fecha_inicio
    date fecha_fin
    numeric precio
    boolean cancelada
    date, fecha_cancelacion
}
clases {
    integer id PK
    integer entrenador_id FK
    text nombre
    text, descripcion
    smallint dia_semana
    time hora
    integer duracion_minutos
    integer aforo_maximo
    boolean activa
}
inscripciones {
    integer id PK
    integer socio_id FK
    integer clase_id FK
    date fecha_clase
    timestamptz fecha_inscripcion
    boolean cancelada
}
```

| Tabla | Interpretación |
|---|---|
| socios | Identidad y contacto, fecha de alta y baja lógica mediante activo. Teléfono opcional. Email único. |
| membresias | Periodo inclusivo del socio, importe no negativo con dos decimales, cancelación y fecha asociada. |
| entrenadores | Identidad, email único, especialidad y disponibilidad para asignación. |
| clases | Plantilla semanal. Día ISO de lunes (1) a domingo (7), hora local, minutos de duración y aforo positivos. Descripción opcional. |
| inscripciones | Reserva de un socio en una clase para una fecha concreta. La marca de creación incluye zona horaria. Cancelar conserva la fila. |

Las claves se generan automáticamente. Las cuatro referencias impiden borrar padres con historial. El índice único parcial solo incluye reservas vigentes. Calcula plazas disponibles restando las reservas vigentes al aforo para una fecha. Los tipos exactos, nulabilidad y valores iniciales se pueden consultar en [01_tablas.sql](../sql/01_tablas.sql).
