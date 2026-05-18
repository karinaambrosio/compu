-- Tabla de estudiantes
CREATE TABLE estudiantes (
id INT,
nombre VARCHAR,
nota INT,
edad INT
);

INSERT INTO estudiantes VALUES (1, 'Karina', 85, 20);
INSERT INTO estudiantes VALUES (2, 'María', 90, 30);

-- Tabla de maestros
CREATE TABLE maestros (
id INT,
nombre VARCHAR,
especialidad VARCHAR,
experiencia INT
);

INSERT INTO mestro VALUES (1, 'Carlos López', 'Programación', 10);
INSERT INTO maestros VALUES (2, 'Ana Pérez', 'Redes', 8);

-- Tabla de materiales
CREATE TABLE materiales (
id INT,
nombre VARCHAR,
tipo VARCHAR,
cantidad INT
);

INSERT INTO materiales VALUES (1, 'Computadora', 'Hardware', 25);
INSERT INTO materiales VALUES (2, 'Manual de SQL', 'Libro', 40);

-- Tabla de cursos
CREATE TABLE cursos (
id INT,
nombre VARCHAR,
creditos INT
);

INSERT INTO cursos VALUES (101, 'Compiladores', 5);
INSERT INTO cursos VALUES (102, 'Redes', 4);
INSERT INTO cursos VALUES (103, 'Bases de Datos', 6);

SELECT * FROM estudiantes;
SELECT * FROM maestros;
SELECT * FROM materiales;
SELECT * FROM cursos;
