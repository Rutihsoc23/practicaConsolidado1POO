# ejercicio2_automovil.py
# Modela la clase Automovil, Combustible, TipoAutomovil y funcionalidad solicitada.
from dataclasses import dataclass

@dataclass
class Combustible:
    idTipoCombustible: int
    tipoCombustible: str  # gasolina, bioetanol, diésel, biodiésel, gas natural

@dataclass
class TipoAutomovil:
    idTipoAutomovil: int
    tipoAutomovil: str  # carro de ciudad, subcompacto, compacto, familiar, ejecutivo, SUV

class Color:
    OPCIONES = ["blanco","negro","rojo","naranja","amarillo","verde","azul","violeta"]

class Automovil:
    """
    Clase Automóvil con atributos y métodos según el enunciado.
    """
    def __init__(self, marca: str, modelo: str, motor_litros: float,
                 combustible: Combustible, tipo_auto: TipoAutomovil,
                 num_puertas: int, num_asientos: int, velocidad_max_kmh: float,
                 color: str, velocidad_actual_kmh: float = 0.0):
        self.marca = marca
        self.modelo = modelo
        self.motor_litros = float(motor_litros)
        self.combustible = combustible
        self.tipo_auto = tipo_auto
        self.num_puertas = int(num_puertas)
        self.num_asientos = int(num_asientos)
        self.velocidad_max_kmh = float(velocidad_max_kmh)
        self.color = color if color in Color.OPCIONES else "desconocido"
        self.velocidad_actual_kmh = float(velocidad_actual_kmh)

    # Getters y setters (sencillos)
    def get_velocidad_actual(self):
        return self.velocidad_actual_kmh

    def set_velocidad_actual(self, nueva_velocidad):
        self.velocidad_actual_kmh = float(nueva_velocidad)

    def tiempo_estimado_llegada(self, distancia_km: float):
        """
        Calcula el tiempo estimado (horas) como distancia / velocidad_actual.
        Si la velocidad actual es cero retorna None.
        """
        if self.velocidad_actual_kmh <= 0:
            print("La velocidad actual debe ser mayor a 0 para calcular tiempo estimado.")
            return None
        return distancia_km / self.velocidad_actual_kmh

    def imprimir(self):
        """Imprime los atributos del automóvil de forma legible."""
        print(f"Marca: {self.marca}")
        print(f"Modelo (año): {self.modelo}")
        print(f"Motor (L): {self.motor_litros}")
        print(f"Tipo de combustible: {self.combustible.tipoCombustible} (id={self.combustible.idTipoCombustible})")
        print(f"Tipo de automóvil: {self.tipo_auto.tipoAutomovil} (id={self.tipo_auto.idTipoAutomovil})")
        print(f"Número de puertas: {self.num_puertas}")
        print(f"Cantidad de asientos: {self.num_asientos}")
        print(f"Velocidad máxima (km/h): {self.velocidad_max_kmh}")
        print(f"Color: {self.color}")
        print(f"Velocidad actual (km/h): {self.velocidad_actual_kmh}")

def ejecutar_ejercicio2():
    """Flujo interactivo para ejecutar el Ejercicio 2 por consola."""
    print("=== Ejercicio 2: Clase Automóvil ===")
    try:
        marca = input("Marca (fabricante): ").strip()
        modelo = input("Modelo (año): ").strip()
        motor = float(input("Motor (volumen en litros, ej: 1.6): "))
        print("Tipo de combustible - elija número:")
        combustibles = ["gasolina","bioetanol","diésel","biodiésel","gas natural"]
        for i, c in enumerate(combustibles, start=1):
            print(f"{i}: {c}")
        c_opt = int(input("Opción combustible (1-5): "))
        c_opt = max(1, min(5, c_opt))
        combustible = Combustible(c_opt, combustibles[c_opt-1])

        print("Tipo de automóvil - elija número:")
        tipos = ["carro de ciudad","subcompacto","compacto","familiar","ejecutivo","SUV"]
        for i, t in enumerate(tipos, start=1):
            print(f"{i}: {t}")
        t_opt = int(input("Opción tipo automóvil (1-6): "))
        t_opt = max(1, min(6, t_opt))
        tipo_auto = TipoAutomovil(t_opt, tipos[t_opt-1])

        num_puertas = int(input("Número de puertas: "))
        num_asientos = int(input("Cantidad de asientos: "))
        vel_max = float(input("Velocidad máxima (km/h): "))
        print("Colores disponibles: " + ", ".join(Color.OPCIONES))
        color = input("Color: ").strip().lower()
        velocidad_actual = float(input("Velocidad actual (km/h): "))

        auto = Automovil(marca, modelo, motor, combustible, tipo_auto, num_puertas,
                         num_asientos, vel_max, color, velocidad_actual)
        print("\n--- Datos del automóvil ---")
        auto.imprimir()

        # Pedir distancia para calcular tiempo estimado
        distancia = float(input("\nIngrese distancia a recorrer en kilómetros para calcular tiempo estimado: "))
        tiempo = auto.tiempo_estimado_llegada(distancia)
        if tiempo is None:
            print("No se pudo calcular el tiempo estimado (velocidad actual inválida).")
        else:
            horas = int(tiempo)
            minutos = int((tiempo - horas) * 60)
            print(f"Tiempo estimado de llegada: {horas} horas y {minutos} minutos ({tiempo:.2f} horas).")
    except Exception as e:
        print(f"Error en la entrada: {e}")
