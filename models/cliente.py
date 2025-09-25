# powerlab/models/cliente.py
from datetime import date
from typing import List, Optional, Dict, Union
from .instructor import Instructor

class Cliente:
    MAX_MEDICIONES = 10
    MAX_CLASES = 3

    def __init__(self, cedula: str, nombre: str, telefono: str, correo: str,
                 fecha_nacimiento: date, sexo: str, fecha_inscripcion: date,
                 instructor_asignado: Union[str, Instructor], codigo_sucursal: str):
        self.__cedula = cedula
        self.__nombre = nombre
        self.__telefono = telefono
        self.__correo = correo
        self.__fecha_nacimiento = fecha_nacimiento
        self.__sexo = sexo
        self.__fecha_inscripcion = fecha_inscripcion
        # instructor_asignado puede ser objeto Instructor o la cédula (str)
        self.__instructor_asignado = instructor_asignado.cedula if isinstance(instructor_asignado, Instructor) else instructor_asignado
        self.__codigo_sucursal = codigo_sucursal

        self.__historial_mediciones: List[dict] = []  # puede almacenar dicts o instancias Medicion
        self.__clases_matriculadas: List[str] = []  # lista de códigos de clases
        self.__rutina_actual = None

    @property
    def cedula(self) -> str:
        return self.__cedula

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def sexo(self) -> str:
        return self.__sexo

    @property
    def instructor_asignado(self) -> str:
        return self.__instructor_asignado

    @property
    def codigo_sucursal(self) -> str:
        return self.__codigo_sucursal

    def asignar_rutina(self, rutina) -> None:
        self.__rutina_actual = rutina

    def registrar_medicion(self, medicion: dict) -> bool:
        """medicion: dict o Medicion.to_dict(); limita a MAX_MEDICIONES."""
        if len(self.__historial_mediciones) >= Cliente.MAX_MEDICIONES:
            return False
        self.__historial_mediciones.append(medicion)
        return True

    def historial_mediciones(self) -> List[dict]:
        return list(self.__historial_mediciones)

    def matricular_clase(self, codigo_clase: str) -> bool:
        if len(self.__clases_matriculadas) >= Cliente.MAX_CLASES:
            return False
        if codigo_clase in self.__clases_matriculadas:
            return False
        self.__clases_matriculadas.append(codigo_clase)
        return True

    def clases_matriculadas(self) -> List[str]:
        return list(self.__clases_matriculadas)

    def to_db_tuple(self) -> tuple:
        """Orden: cedula, nombre, telefono, correo, fecha_nacimiento, sexo, fecha_inscripcion, cedula_instructor, codigo_sucursal"""
        return (self.__cedula, self.__nombre, self.__telefono, self.__correo,
                self.__fecha_nacimiento, self.__sexo, self.__fecha_inscripcion,
                self.__instructor_asignado, self.__codigo_sucursal)

    def to_dict(self) -> Dict:
        return {
            "cedula": self.__cedula,
            "nombre": self.__nombre,
            "telefono": self.__telefono,
            "correo": self.__correo,
            "fecha_nacimiento": self.__fecha_nacimiento.isoformat() if hasattr(self.__fecha_nacimiento, "isoformat") else self.__fecha_nacimiento,
            "sexo": self.__sexo,
            "fecha_inscripcion": self.__fecha_inscripcion.isoformat() if hasattr(self.__fecha_inscripcion, "isoformat") else self.__fecha_inscripcion,
            "cedula_instructor": self.__instructor_asignado,
            "codigo_sucursal": self.__codigo_sucursal
        }

    @classmethod
    def from_db_row(cls, row: dict) -> "Cliente":
        return cls(
            cedula=row.get("cedula"),
            nombre=row.get("nombre"),
            telefono=row.get("telefono"),
            correo=row.get("correo"),
            fecha_nacimiento=row.get("fecha_nacimiento"),
            sexo=row.get("sexo"),
            fecha_inscripcion=row.get("fecha_inscripcion"),
            instructor_asignado=row.get("cedula_instructor"),
            codigo_sucursal=row.get("codigo_sucursal")
        )
