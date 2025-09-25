# powerlab/models/instructor.py
from datetime import date
from typing import List, Dict, Optional

class Instructor:
    def __init__(self, cedula: str, nombre: str, telefono: str, correo: str,
                 fecha_nacimiento: date, especialidades: Optional[List[str]] = None):
        self.__cedula = cedula
        self.__nombre = nombre
        self.__telefono = telefono
        self.__correo = correo
        self.__fecha_nacimiento = fecha_nacimiento
        self.__especialidades = list(especialidades) if especialidades else []

    @property
    def cedula(self) -> str:
        return self.__cedula

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def telefono(self) -> str:
        return self.__telefono

    @property
    def correo(self) -> str:
        return self.__correo

    @property
    def fecha_nacimiento(self) -> date:
        return self.__fecha_nacimiento

    @property
    def especialidades(self) -> List[str]:
        return list(self.__especialidades)

    def agregar_especialidad(self, esp: str) -> None:
        if esp and esp not in self.__especialidades:
            self.__especialidades.append(esp)

    def remover_especialidad(self, esp: str) -> None:
        if esp in self.__especialidades:
            self.__especialidades.remove(esp)

    def to_db_tuple(self) -> tuple:
        """Orden: cedula, nombre, telefono, correo, fecha_nacimiento"""
        return (self.__cedula, self.__nombre, self.__telefono, self.__correo, self.__fecha_nacimiento)

    def specialties_tuples(self) -> List[tuple]:
        """Devuelve lista de tuplas para insertar en tabla 'especialidades' (cedula_instructor, especialidad)."""
        return [(self.__cedula, esp) for esp in self.__especialidades]

    def to_dict(self) -> Dict:
        return {
            "cedula": self.__cedula,
            "nombre": self.__nombre,
            "telefono": self.__telefono,
            "correo": self.__correo,
            "fecha_nacimiento": self.__fecha_nacimiento.isoformat() if hasattr(self.__fecha_nacimiento, "isoformat") else self.__fecha_nacimiento,
            "especialidades": list(self.__especialidades)
        }

    @classmethod
    def from_db_row(cls, row: dict, especialidades: Optional[List[str]] = None) -> "Instructor":
        return cls(
            cedula=row.get("cedula"),
            nombre=row.get("nombre"),
            telefono=row.get("telefono"),
            correo=row.get("correo"),
            fecha_nacimiento=row.get("fecha_nacimiento"),
            especialidades=especialidades or []
        )
