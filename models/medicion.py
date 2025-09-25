# powerlab/models/medicion.py
from datetime import date
from typing import Optional, Dict
from services.metrics import IMetricsCalculator  # import usado solo en factory
# Nota: si mueves services/ fuera de PYTHONPATH ajusta imports.

class Medicion:
    def __init__(self,
                 cedula_cliente: str,
                 fecha: date,
                 peso_kg: float,
                 estatura_m: float,
                 porcentaje_grasa: float,
                 porcentaje_musculo: float,
                 imc: float,
                 categoria_imc: str,
                 vasos_agua: int,
                 proteinas_g: float,
                 proteinas_label: str,
                 id_: Optional[int] = None):
        self.__id = id_
        self.__cedula_cliente = cedula_cliente
        self.__fecha = fecha
        self.__peso_kg = peso_kg
        self.__estatura_m = estatura_m
        self.__porcentaje_grasa = porcentaje_grasa
        self.__porcentaje_musculo = porcentaje_musculo
        self.__imc = imc
        self.__categoria_imc = categoria_imc
        self.__vasos_agua = vasos_agua
        self.__proteinas_g = proteinas_g
        self.__proteinas_label = proteinas_label

    @property
    def id(self) -> Optional[int]:
        return self.__id

    @property
    def cedula_cliente(self) -> str:
        return self.__cedula_cliente

    @property
    def fecha(self) -> date:
        return self.__fecha

    @property
    def peso_kg(self) -> float:
        return self.__peso_kg

    @property
    def estatura_m(self) -> float:
        return self.__estatura_m

    @property
    def imc(self) -> float:
        return self.__imc

    def to_db_tuple(self) -> tuple:
        """Orden esperado por la tabla mediciones:
           (cedula_cliente, fecha, peso, estatura, porcentaje_grasa, porcentaje_musculo,
            imc, categoria_imc, vasos_agua, proteinas_g, proteinas_label)
        """
        return (
            self.__cedula_cliente,
            self.__fecha,
            self.__peso_kg,
            self.__estatura_m,
            self.__porcentaje_grasa,
            self.__porcentaje_musculo,
            self.__imc,
            self.__categoria_imc,
            self.__vasos_agua,
            self.__proteinas_g,
            self.__proteinas_label
        )

    def to_dict(self) -> Dict:
        return {
            "id": self.__id,
            "cedula_cliente": self.__cedula_cliente,
            "fecha": self.__fecha.isoformat() if hasattr(self.__fecha, "isoformat") else self.__fecha,
            "peso_kg": self.__peso_kg,
            "estatura_m": self.__estatura_m,
            "porcentaje_grasa": self.__porcentaje_grasa,
            "porcentaje_musculo": self.__porcentaje_musculo,
            "imc": self.__imc,
            "categoria_imc": self.__categoria_imc,
            "vasos_agua": self.__vasos_agua,
            "proteinas_g": self.__proteinas_g,
            "proteinas_label": self.__proteinas_label
        }

    @classmethod
    def from_db_row(cls, row: dict) -> "Medicion":
        return cls(
            cedula_cliente=row.get("cedula_cliente"),
            fecha=row.get("fecha"),
            peso_kg=row.get("peso"),
            estatura_m=row.get("estatura"),
            porcentaje_grasa=row.get("porcentaje_grasa"),
            porcentaje_musculo=row.get("porcentaje_musculo"),
            imc=row.get("imc"),
            categoria_imc=row.get("categoria_imc"),
            vasos_agua=row.get("vasos_agua"),
            proteinas_g=row.get("proteinas_g"),
            proteinas_label=row.get("proteinas_label"),
            id_=row.get("id")
        )

    @classmethod
    def create_from_measurements(cls,
                                 cedula_cliente: str,
                                 peso_kg: float,
                                 estatura_m: float,
                                 porcentaje_grasa: float,
                                 porcentaje_musculo: float,
                                 metrics: IMetricsCalculator,
                                 fecha: Optional[date] = None) -> "Medicion":
        """Fábrica que usa IMetricsCalculator para completar imc/categoría/agua/proteínas."""
        f = fecha or date.today()
        imc = metrics.calculate_bmi(peso_kg, estatura_m)
        categoria = metrics.bmi_category(imc)
        vasos = metrics.daily_water_glasses(peso_kg)
        proteinas_g, proteinas_label = metrics.protein_grams(peso_kg, "M", True)  # ajustar sexo/actividad si quieres
        return cls(
            cedula_cliente=cedula_cliente,
            fecha=f,
            peso_kg=peso_kg,
            estatura_m=estatura_m,
            porcentaje_grasa=porcentaje_grasa,
            porcentaje_musculo=porcentaje_musculo,
            imc=imc,
            categoria_imc=categoria,
            vasos_agua=vasos,
            proteinas_g=proteinas_g,
            proteinas_label=proteinas_label
        )
