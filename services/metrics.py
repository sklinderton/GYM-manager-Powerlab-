from abc import ABC, abstractmethod

class IMetricsCalculator(ABC):
    @abstractmethod
    def calculate_bmi(self, weight, height): ...
    @abstractmethod
    def bmi_category(self, bmi): ...
    @abstractmethod
    def daily_water_glasses(self, weight): ...
    @abstractmethod
    def protein_grams(self, weight, sex, exercise): ...

class BasicMetricsCalculator(IMetricsCalculator):
    def calculate_bmi(self, weight, height):
        return round(weight / (height**2), 2)

    def bmi_category(self, bmi):
        if bmi < 18.5: return "Bajo peso"
        if bmi < 25: return "Normal"
        if bmi < 30: return "Sobrepeso"
        return "Obesidad"

    def daily_water_glasses(self, weight):
        return max(1, int(weight / 7))

    def protein_grams(self, weight, sex, exercise):
        if exercise:
            return weight * (1.7 if sex == "M" else 1.6), "Ejercicio"
        return weight * 0.8, "Sedentario"
