from datetime import date
from services.metrics import IMetricsCalculator
from services.repository_mysql import RepositorioMySQL

class PowerLabManager:
    def __init__(self, repo: RepositorioMySQL, metrics: IMetricsCalculator):
        self.repo = repo
        self.metrics = metrics

    def crear_sucursal(self, codigo, provincia, canton, correo, telefono):
        self.repo.crear_sucursal(codigo, provincia, canton, correo, telefono)

    def listar_sucursales(self):
        return self.repo.listar_sucursales()

    def crear_instructor(self, cedula, nombre, telefono, correo, fecha_nacimiento, especialidades):
        self.repo.crear_instructor(cedula, nombre, telefono, correo, fecha_nacimiento, especialidades)

    def crear_cliente(self, cedula, nombre, telefono, correo, fecha_nacimiento, sexo, fecha_inscripcion, cedula_instructor, codigo_sucursal):
        self.repo.crear_cliente(cedula, nombre, telefono, correo, fecha_nacimiento, sexo, fecha_inscripcion, cedula_instructor, codigo_sucursal)

    def registrar_medicion(self, cedula_cliente, peso, estatura, grasa, musculo, sexo="M", ejercicio=True):
        imc = self.metrics.calculate_bmi(peso, estatura)
        categoria = self.metrics.bmi_category(imc)
        agua = self.metrics.daily_water_glasses(peso)
        proteinas_g, proteinas_label = self.metrics.protein_grams(peso, sexo, ejercicio)
        self.repo.registrar_medicion(cedula_cliente, peso, estatura, grasa, musculo, imc, categoria, agua, proteinas_g, proteinas_label)
