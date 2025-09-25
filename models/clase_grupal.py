# powerlab/models/clase_grupal.py
from typing import List, Dict, Optional
from .instructor import Instructor

class ClaseGrupal:
    def __init__(self, codigo: str, nombre: str, capacidad: int, salon: str,
                 instructor: str, horario: str, codigo_sucursal: Optional[str] = None):
        """
        instructor: puede ser cedula (str) o Instructor.
        """
        self.__codigo = codigo
        self.__nombre = nombre
        self.__capacidad = int(capacidad)
        self.__salon = salon
        self.__instructor = instructor.cedula if isinstance(instructor, Instructor) else instructor
        self.__horario = horario
        self.__codigo_sucursal = codigo_sucursal
        self.__inscritos: List[str] = []

    @property
    def codigo(self) -> str:
        return self.__codigo

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def capacidad(self) -> int:
        return self.__capacidad

    @property
    def salon(self) -> str:
        return self.__salon

    @property
    def instructor(self) -> str:
        return self.__instructor

    @property
    def horario(self) -> str:
        return self.__horario

    @property
    def codigo_sucursal(self) -> Optional[str]:
        return self.__codigo_sucursal

    def cupo_disponible(self) -> int:
        return self.__capacidad - len(self.__inscritos)

    def inscribir_cliente(self, cedula_cliente: str) -> bool:
        if len(self.__inscritos) >= self.__capacidad:
            return False
        if cedula_cliente in self.__inscritos:
            return False
        self.__inscritos.append(cedula_cliente)
        return True

    def inscritos(self) -> List[str]:
        return list(self.__inscritos)

    def to_db_tuple(self) -> tuple:
        """Orden: codigo, nombre, capacidad, salon, horario, cedula_instructor, codigo_sucursal"""
        return (self.__codigo, self.__nombre, self.__capacidad, self.__salon, self.__horario, self.__instructor, self.__codigo_sucursal)

    def to_dict(self) -> Dict:
        return {
            "codigo": self.__codigo,
            "nombre": self.__nombre,
            "capacidad": self.__capacidad,
            "salon": self.__salon,
            "horario": self.__horario,
            "cedula_instructor": self.__instructor,
            "codigo_sucursal": self.__codigo_sucursal,
            "inscritos": list(self.__inscritos)
        }

    @classmethod
    def from_db_row(cls, row: dict) -> "ClaseGrupal":
        return cls(
            codigo=row.get("codigo"),
            nombre=row.get("nombre"),
            capacidad=row.get("capacidad"),
            salon=row.get("salon"),
            instructor=row.get("cedula_instructor"),
            horario=row.get("horario"),
            codigo_sucursal=row.get("codigo_sucursal")
        )
