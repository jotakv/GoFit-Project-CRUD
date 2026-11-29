ALTER TABLE gofit.membresias ADD FOREIGN KEY (socio_id) REFERENCES gofit.socios;
ALTER TABLE gofit.clases ADD FOREIGN KEY (entrenador_id) REFERENCES gofit.entrenadores;
ALTER TABLE gofit.inscripciones ADD FOREIGN KEY (socio_id) REFERENCES gofit.socios;
ALTER TABLE gofit.inscripciones ADD FOREIGN KEY (clase_id) REFERENCES gofit.clases;

CREATE INDEX membresias_socio ON gofit.membresias (socio_id);
CREATE INDEX clases_entrenador ON gofit.clases (entrenador_id);
CREATE INDEX inscripciones_socio ON gofit.inscripciones (socio_id);
CREATE INDEX inscripciones_sesion ON gofit.inscripciones (clase_id, fecha_clase);
CREATE UNIQUE INDEX reserva_vigente ON gofit.inscripciones (socio_id, clase_id, fecha_clase)
    WHERE NOT cancelada;
