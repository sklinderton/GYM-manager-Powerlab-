CREATE DATABASE IF NOT EXISTS powerlab;
USE powerlab;

CREATE TABLE sucursales (
    codigo VARCHAR(10) PRIMARY KEY,
    provincia VARCHAR(50),
    canton VARCHAR(50),
    correo VARCHAR(100),
    telefono VARCHAR(20)
);

CREATE TABLE instructores (
    cedula VARCHAR(20) PRIMARY KEY,
    nombre VARCHAR(100),
    telefono VARCHAR(20),
    correo VARCHAR(100),
    fecha_nacimiento DATE
);

CREATE TABLE especialidades (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cedula_instructor VARCHAR(20),
    especialidad VARCHAR(50),
    FOREIGN KEY (cedula_instructor) REFERENCES instructores(cedula)
);

CREATE TABLE clientes (
    cedula VARCHAR(20) PRIMARY KEY,
    nombre VARCHAR(100),
    telefono VARCHAR(20),
    correo VARCHAR(100),
    fecha_nacimiento DATE,
    sexo VARCHAR(10),
    fecha_inscripcion DATE,
    cedula_instructor VARCHAR(20),
    codigo_sucursal VARCHAR(10),
    FOREIGN KEY (cedula_instructor) REFERENCES instructores(cedula),
    FOREIGN KEY (codigo_sucursal) REFERENCES sucursales(codigo)
);

CREATE TABLE mediciones (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cedula_cliente VARCHAR(20),
    fecha DATE,
    peso DECIMAL(5,2),
    estatura DECIMAL(4,2),
    porcentaje_grasa DECIMAL(5,2),
    porcentaje_musculo DECIMAL(5,2),
    imc DECIMAL(5,2),
    categoria_imc VARCHAR(50),
    vasos_agua INT,
    proteinas_g DECIMAL(6,2),
    proteinas_label VARCHAR(100),
    FOREIGN KEY (cedula_cliente) REFERENCES clientes(cedula)
);

CREATE TABLE clases (
    codigo VARCHAR(10) PRIMARY KEY,
    nombre VARCHAR(50),
    capacidad INT,
    salon VARCHAR(50),
    horario VARCHAR(50),
    cedula_instructor VARCHAR(20),
    codigo_sucursal VARCHAR(10),
    FOREIGN KEY (cedula_instructor) REFERENCES instructores(cedula),
    FOREIGN KEY (codigo_sucursal) REFERENCES sucursales(codigo)
);

CREATE TABLE clases_clientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    codigo_clase VARCHAR(10),
    cedula_cliente VARCHAR(20),
    FOREIGN KEY (codigo_clase) REFERENCES clases(codigo),
    FOREIGN KEY (cedula_cliente) REFERENCES clientes(cedula)
);
