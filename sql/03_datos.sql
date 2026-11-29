INSERT INTO gofit.socios (nombre, apellidos, email, activo) VALUES
    ('Ana', 'Ejemplo', 'ana@example.com', true),
    ('Leo', 'Prueba', 'leo@example.com', false);

INSERT INTO gofit.entrenadores (nombre, apellidos, email, especialidad)
VALUES ('Sol', 'Demo', 'sol@example.com', 'Movilidad');

INSERT INTO gofit.membresias (socio_id, fecha_inicio, fecha_fin, precio)
SELECT id, CURRENT_DATE - 2, CURRENT_DATE + 30, 25 FROM gofit.socios WHERE email = 'ana@example.com'
UNION ALL
SELECT id, CURRENT_DATE - 40, CURRENT_DATE - 10, 25 FROM gofit.socios WHERE email = 'leo@example.com';

INSERT INTO gofit.clases (entrenador_id, nombre, dia_semana, hora, duracion_minutos, aforo_maximo)
SELECT id, 'Movilidad', 1, TIME '10:00', 45, 8 FROM gofit.entrenadores WHERE email = 'sol@example.com'
UNION ALL
SELECT id, 'Estiramientos', 2, TIME '11:00', 30, 4 FROM gofit.entrenadores WHERE email = 'sol@example.com';

-- El lunes y martes de la semana siguiente coinciden con el horario semanal.
INSERT INTO gofit.inscripciones (socio_id, clase_id, fecha_clase, cancelada)
SELECT s.id, c.id, date_trunc('week', CURRENT_DATE)::date + 6 + c.dia_semana,
       c.nombre = 'Estiramientos'
FROM gofit.socios s CROSS JOIN gofit.clases c
WHERE s.email = 'ana@example.com' AND c.nombre IN ('Movilidad', 'Estiramientos');
