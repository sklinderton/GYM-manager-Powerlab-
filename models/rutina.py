# powerlab/models/rutina.py
from typing import List
from .ejercicio import Ejercicio

class Rutina:
    def __init__(self, cliente_id: str, ejercicios: List[Ejercicio], observaciones: str = ""):
        self.__cliente_id = cliente_id
        self.__ejercicios = list(ejercicios)
        self.__observaciones = observaciones

    @property
    def cliente_id(self) -> str:
        return self.__cliente_id

    @property
    def ejercicios(self) -> List[Ejercicio]:
        return list(self.__ejercicios)

    @property
    def observaciones(self) -> str:
        return self.__observaciones

    def agregar_ejercicio(self, ejercicio: Ejercicio) -> None:
        self.__ejercicios.append(ejercicio)

    def to_dict(self) -> dict:
        return {
            "cliente_id": self.__cliente_id,
            "ejercicios": [e.to_dict() for e in self.__ejercicios],
            "observaciones": self.__observaciones
        }
