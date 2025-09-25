# powerlab/models/__init__.py
from .sucursal import Sucursal
from .instructor import Instructor
from .cliente import Cliente
from .medicion import Medicion
from .clase_grupal import ClaseGrupal
from .rutina import Rutina
from .ejercicio import Ejercicio

__all__ = [
    "Sucursal", "Instructor", "Cliente", "Medicion",
    "ClaseGrupal", "Rutina", "Ejercicio"
]
