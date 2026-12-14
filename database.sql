-- Active: 1794416188489@@127.0.0.1@3306@mysql
CREATE DATABASE IF NOT EXISTS viajesaventura;

USE viajesaventura;

/* 
    Creación de la tabla de usuarios
*/

CREATE TABLE IF NOT EXISTS usuarios(

    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    contraseña VARCHAR(255) NOT NULL,
    correo VARCHAR(100) NOT NULL UNIQUE,
    rol ENUM('Administrador', 'Agente') NOT NULL
);

CREATE TABLE IF NOT EXISTS historial_acceso(
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    fecha_acceso DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS destinos(

    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT NOT NULL,
    precio DECIMAL(10, 2) NOT NULL
);

CREATE TABLE IF NOT EXISTS paquetes(

    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT NOT NULL,
    precio DOUBLE NOT NULL
);

CREATE TABLE IF NOT EXISTS paquetes_destinos(
    paquete_id INT NOT NULL,
    destino_id INT NOT NULL,
    PRIMARY KEY (paquete_id, destino_id),
    FOREIGN KEY (paquete_id) REFERENCES paquetes(id),
    FOREIGN KEY (destino_id) REFERENCES destinos(id)
);

CREATE TABLE IF NOT EXISTS clientes(

    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(100) NOT NULL UNIQUE,
    telefono VARCHAR(20) NOT NULL
);

CREATE TABLE IF NOT EXISTS reservas(

    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT NOT NULL,
    paquete_id INT NOT NULL,
    fecha_reserva DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id),
    FOREIGN KEY (paquete_id) REFERENCES paquetes(id)
);

-- Usuarios de Prueba

INSERT IGNORE INTO usuarios (nombre, contraseña, correo, rol)
VALUES (
    'Admin',
    '$2a$12$rTNHQYiHEDmQk4KEyvh60O.rqDvTuUxmc6pUPc1GYdh9Hi/T89SJC', -- Contraseña: admin123
    'admin@viajesaventura.cl',
    'Administrador'
);

-- Destinos de ejemplo
INSERT INTO destinos (nombre, descripcion, precio)
SELECT 'San Pedro de Atacama', 'Desierto, salares y observacion de estrellas', 180000
FROM DUAL
WHERE NOT EXISTS (
    SELECT 1 FROM destinos WHERE nombre = 'San Pedro de Atacama'
);

INSERT INTO destinos (nombre, descripcion, precio)
SELECT 'Valle de la Luna', 'Paisajes deserticos y formaciones rocosas', 95000
FROM DUAL
WHERE NOT EXISTS (
    SELECT 1 FROM destinos WHERE nombre = 'Valle de la Luna'
);

INSERT INTO destinos (nombre, descripcion, precio)
SELECT 'Torres del Paine', 'Parque nacional y rutas de trekking', 240000
FROM DUAL
WHERE NOT EXISTS (
    SELECT 1 FROM destinos WHERE nombre = 'Torres del Paine'
);

INSERT INTO destinos (nombre, descripcion, precio)
SELECT 'Valparaiso', 'Puerto, cerros y recorridos culturales', 80000
FROM DUAL
WHERE NOT EXISTS (
    SELECT 1 FROM destinos WHERE nombre = 'Valparaiso'
);

SET @destino_atacama = (
    SELECT id FROM destinos WHERE nombre = 'San Pedro de Atacama' ORDER BY id LIMIT 1
);
SET @destino_luna = (
    SELECT id FROM destinos WHERE nombre = 'Valle de la Luna' ORDER BY id LIMIT 1
);
SET @destino_paine = (
    SELECT id FROM destinos WHERE nombre = 'Torres del Paine' ORDER BY id LIMIT 1
);
SET @destino_valparaiso = (
    SELECT id FROM destinos WHERE nombre = 'Valparaiso' ORDER BY id LIMIT 1
);

-- Paquetes de ejemplo
INSERT INTO paquetes (nombre, descripcion, precio)
SELECT 'Desierto Magico', 'Viaje por San Pedro y el Valle de la Luna', 320000
FROM DUAL
WHERE NOT EXISTS (
    SELECT 1 FROM paquetes WHERE nombre = 'Desierto Magico'
);

INSERT INTO paquetes (nombre, descripcion, precio)
SELECT 'Aventura Patagonica', 'Trekking y naturaleza en Torres del Paine', 540000
FROM DUAL
WHERE NOT EXISTS (
    SELECT 1 FROM paquetes WHERE nombre = 'Aventura Patagonica'
);

INSERT INTO paquetes (nombre, descripcion, precio)
SELECT 'Chile Aventura', 'Recorrido por el desierto, la Patagonia y Valparaiso', 890000
FROM DUAL
WHERE NOT EXISTS (
    SELECT 1 FROM paquetes WHERE nombre = 'Chile Aventura'
);

SET @paquete_desierto = (
    SELECT id FROM paquetes WHERE nombre = 'Desierto Magico' ORDER BY id LIMIT 1
);
SET @paquete_paine = (
    SELECT id FROM paquetes WHERE nombre = 'Aventura Patagonica' ORDER BY id LIMIT 1
);
SET @paquete_chile = (
    SELECT id FROM paquetes WHERE nombre = 'Chile Aventura' ORDER BY id LIMIT 1
);

-- Relacion de paquetes con uno o varios destinos
INSERT IGNORE INTO paquetes_destinos (paquete_id, destino_id)
VALUES
    (@paquete_desierto, @destino_atacama),
    (@paquete_desierto, @destino_luna),
    (@paquete_paine, @destino_paine),
    (@paquete_chile, @destino_atacama),
    (@paquete_chile, @destino_paine),
    (@paquete_chile, @destino_valparaiso);

-- Clientes de ejemplo
INSERT INTO clientes (nombre, correo, telefono)
SELECT 'Camila Soto', 'camila.soto@example.com', '+56911111111'
FROM DUAL
WHERE NOT EXISTS (
    SELECT 1 FROM clientes WHERE correo = 'camila.soto@example.com'
);

INSERT INTO clientes (nombre, correo, telefono)
SELECT 'Diego Rojas', 'diego.rojas@example.com', '+56922222222'
FROM DUAL
WHERE NOT EXISTS (
    SELECT 1 FROM clientes WHERE correo = 'diego.rojas@example.com'
);

INSERT INTO clientes (nombre, correo, telefono)
SELECT 'Elena Fuentes', 'elena.fuentes@example.com', '+56933333333'
FROM DUAL
WHERE NOT EXISTS (
    SELECT 1 FROM clientes WHERE correo = 'elena.fuentes@example.com'
);

SET @cliente_camila = (
    SELECT id FROM clientes WHERE correo = 'camila.soto@example.com'
);
SET @cliente_diego = (
    SELECT id FROM clientes WHERE correo = 'diego.rojas@example.com'
);
SET @cliente_elena = (
    SELECT id FROM clientes WHERE correo = 'elena.fuentes@example.com'
);

-- Reservas de ejemplo
INSERT INTO reservas (cliente_id, paquete_id)
SELECT @cliente_camila, @paquete_desierto
FROM DUAL
WHERE NOT EXISTS (
    SELECT 1 FROM reservas
    WHERE cliente_id = @cliente_camila AND paquete_id = @paquete_desierto
);

INSERT INTO reservas (cliente_id, paquete_id)
SELECT @cliente_diego, @paquete_paine
FROM DUAL
WHERE NOT EXISTS (
    SELECT 1 FROM reservas
    WHERE cliente_id = @cliente_diego AND paquete_id = @paquete_paine
);

INSERT INTO reservas (cliente_id, paquete_id)
SELECT @cliente_elena, @paquete_chile
FROM DUAL
WHERE NOT EXISTS (
    SELECT 1 FROM reservas
    WHERE cliente_id = @cliente_elena AND paquete_id = @paquete_chile
);

-- Accesos de ejemplo para que el menu de historial tenga registros
SET @usuario_admin = (
    SELECT id FROM usuarios WHERE correo = 'admin@viajesaventura.cl'
);

INSERT INTO historial_acceso (usuario_id, fecha_acceso)
SELECT @usuario_admin, '2026-12-12 09:00:00'
FROM DUAL
WHERE @usuario_admin IS NOT NULL
  AND NOT EXISTS (
      SELECT 1 FROM historial_acceso
      WHERE usuario_id = @usuario_admin
        AND fecha_acceso = '2026-12-12 09:00:00'
  );
