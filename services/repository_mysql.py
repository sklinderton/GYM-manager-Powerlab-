import mysql.connector
from mysql.connector import Error
from datetime import date

class RepositorioMySQL:
    def __init__(self, host="localhost", user="root", password="jason0808", database="powerlab"):
        try:
            self.conn = mysql.connector.connect(
                host=host,
                user=user,
                password=password,
                database=database
            )
            self.cursor = self.conn.cursor(dictionary=True)
        except Error as e:
            print("Error al conectar a MySQL:", e)
            raise

    def crear_sucursal(self, codigo, provincia, canton, correo, telefono):
        sql = "INSERT INTO sucursales VALUES (%s,%s,%s,%s,%s)"
        self.cursor.execute(sql, (codigo, provincia, canton, correo, telefono))
        self.conn.commit()

    def listar_sucursales(self):
        self.cursor.execute("SELECT * FROM sucursales")
        return self.cursor.fetchall()

    def crear_instructor(self, cedula, nombre, telefono, correo, fecha_nacimiento, especialidades):
        sql = "INSERT INTO instructores VALUES (%s,%s,%s,%s,%s)"
        self.cursor.execute(sql, (cedula, nombre, telefono, correo, fecha_nacimiento))
        for esp in especialidades:
            self.cursor.execute("INSERT INTO especialidades (cedula_instructor, especialidad) VALUES (%s,%s)", (cedula, esp))
        self.conn.commit()

    def crear_cliente(self, cedula, nombre, telefono, correo, fecha_nacimiento, sexo, fecha_inscripcion, cedula_instructor, codigo_sucursal):
        sql = """INSERT INTO clientes 
                 (cedula, nombre, telefono, correo, fecha_nacimiento, sexo, fecha_inscripcion, cedula_instructor, codigo_sucursal)
                 VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
        self.cursor.execute(sql, (cedula, nombre, telefono, correo, fecha_nacimiento, sexo, fecha_inscripcion, cedula_instructor, codigo_sucursal))
        self.conn.commit()

    def registrar_medicion(self, cedula_cliente, peso, estatura, grasa, musculo, imc, categoria, agua, proteinas_g, proteinas_label):
        sql = """INSERT INTO mediciones 
                 (cedula_cliente, fecha, peso, estatura, porcentaje_grasa, porcentaje_musculo, imc, categoria_imc, vasos_agua, proteinas_g, proteinas_label)
                 VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
        self.cursor.execute(sql, (cedula_cliente, date.today(), peso, estatura, grasa, musculo, imc, categoria, agua, proteinas_g, proteinas_label))
        self.conn.commit()
