CREATE SCHEMA gofit;

CREATE TABLE gofit.socios (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre text NOT NULL,
    apellidos text NOT NULL,
    email text NOT NULL UNIQUE,
    telefono text,
    fecha_alta date NOT NULL DEFAULT CURRENT_DATE,
    activo boolean NOT NULL DEFAULT true
);

CREATE TABLE gofit.entrenadores (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre text NOT NULL,
    apellidos text NOT NULL,
    email text NOT NULL UNIQUE,
    especialidad text NOT NULL,
    activo boolean NOT NULL DEFAULT true
);

CREATE TABLE gofit.membresias (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    socio_id integer NOT NULL,
    fecha_inicio date NOT NULL,
    fecha_fin date NOT NULL CHECK (fecha_fin >= fecha_inicio),
    precio numeric(10,2) NOT NULL CHECK (precio >= 0),
    cancelada boolean NOT NULL DEFAULT false,
    fecha_cancelacion date,
    CHECK (cancelada = (fecha_cancelacion IS NOT NULL))
);

CREATE TABLE gofit.clases (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    entrenador_id integer NOT NULL,
    nombre text NOT NULL,
    descripcion text,
    dia_semana smallint NOT NULL CHECK (dia_semana BETWEEN 1 AND 7),
    hora time NOT NULL,
    duracion_minutos integer NOT NULL CHECK (duracion_minutos > 0),
    aforo_maximo integer NOT NULL CHECK (aforo_maximo > 0),
    activa boolean NOT NULL DEFAULT true
);

CREATE TABLE gofit.inscripciones (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    socio_id integer NOT NULL,
    clase_id integer NOT NULL,
    fecha_clase date NOT NULL,
    fecha_inscripcion timestamptz NOT NULL DEFAULT CURRENT_TIMESTAMP,
    cancelada boolean NOT NULL DEFAULT false
);
