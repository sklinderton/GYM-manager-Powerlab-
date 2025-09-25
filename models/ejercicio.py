# powerlab/models/ejercicio.py
from typing import Dict

class Ejercicio:
    def __init__(self, codigo: str, nombre: str, area: str, descripcion: str = ""):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__area = area
        self.__descripcion = descripcion

    @property
    def codigo(self) -> str:
        return self.__codigo

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def area(self) -> str:
        return self.__area

    @property
    def descripcion(self) -> str:
        return self.__descripcion

    def to_dict(self) -> Dict:
        return {
            "codigo": self.__codigo,
            "nombre": self.__nombre,
            "area": self.__area,
            "descripcion": self.__descripcion
        }
