from abc import ABC, abstractmethod

# Interfaz para operaciones
class Operacion(ABC):
    @abstractmethod
    def calcular(self, a, b):
        pass

# Operaciones básicas
class Suma(Operacion):
    def calcular(self, a, b):
        return a + b

class Resta(Operacion):
    def calcular(self, a, b):
        return a - b

class Multiplicacion(Operacion):
    def calcular(self, a, b):
        return a * b

class Division(Operacion):
    def calcular(self, a, b):
        if b == 0:
            raise ValueError("No se puede dividir por cero")
        return a / b

# Nueva operación: Potencia
class Potencia(Operacion):
    def calcular(self, a, b):
        return a ** b

# Calculadora que cumple con OCP
class Calculadora:
    def __init__(self):
        self.operaciones = {}

    def registrar_operacion(self, nombre, operacion: Operacion):
        self.operaciones[nombre] = operacion

    def calcular(self, nombre, a, b):
        if nombre not in self.operaciones:
            raise ValueError(f"Operación '{nombre}' no soportada.")
        operacion = self.operaciones[nombre]
        return operacion.calcular(a, b)

# Pruebas
if __name__ == "__main__":
    calc = Calculadora()

    # Registrar operaciones
    calc.registrar_operacion("suma", Suma())
    calc.registrar_operacion("resta", Resta())
    calc.registrar_operacion("multiplicacion", Multiplicacion())
    calc.registrar_operacion("division", Division())

    # Comprobación de funcionamiento
    print("Suma:", calc.calcular("suma", 4, 2))                # 6
    print("Resta:", calc.calcular("resta", 4, 2))              # 2
    print("Multiplicación:", calc.calcular("multiplicacion", 4, 2))  # 8
    print("División:", calc.calcular("division", 4, 2))        # 2.0

    # Agregamos operación sin modificar el código existente
    calc.registrar_operacion("potencia", Potencia())
    print("Potencia:", calc.calcular("potencia", 4, 2))        # 16

# Nota personal para estudio:
# Este código cumple con el Principio de Abierto/Cerrado (OCP) porque:
# 1. La clase Calculadora está cerrada a modificaciones: su código no necesita cambiar para agregar nuevas operaciones.
# 2. Está abierta a extensión: se pueden agregar nuevas operaciones (como Potencia) creando nuevas clases que implementen la interfaz Operacion.
# 3. Esto permite que el sistema sea flexible, mantenible y escalable sin tocar el núcleo de la lógica existente.