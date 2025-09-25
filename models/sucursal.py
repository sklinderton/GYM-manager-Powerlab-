# powerlab/models/sucursal.py
from typing import Dict

class Sucursal:
    def __init__(self, codigo: str, provincia: str, canton: str, correo: str, telefono: str):
        self.__codigo = codigo
        self.__provincia = provincia
        self.__canton = canton
        self.__correo = correo
        self.__telefono = telefono

    @property
    def codigo(self) -> str:
        return self.__codigo

    @property
    def provincia(self) -> str:
        return self.__provincia

    @property
    def canton(self) -> str:
        return self.__canton

    @property
    def correo(self) -> str:
        return self.__correo

    @property
    def telefono(self) -> str:
        return self.__telefono

    def to_db_tuple(self) -> tuple:
        """Orden correspondiente al INSERT de sucursales."""
        return (self.__codigo, self.__provincia, self.__canton, self.__correo, self.__telefono)

    def to_dict(self) -> Dict[str, str]:
        return {
            "codigo": self.__codigo,
            "provincia": self.__provincia,
            "canton": self.__canton,
            "correo": self.__correo,
            "telefono": self.__telefono
        }

    @classmethod
    def from_db_row(cls, row: dict) -> "Sucursal":
        """Crea Sucursal a partir de un dict obtenido de cursor(dictionary=True)."""
        return cls(
            codigo=row.get("codigo"),
            provincia=row.get("provincia"),
            canton=row.get("canton"),
            correo=row.get("correo"),
            telefono=row.get("telefono")
        )
