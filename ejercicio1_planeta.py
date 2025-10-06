# ejercicio1_planeta.py
# Modela la clase Planeta y TipoPlaneta según el enunciado.
from dataclasses import dataclass

# Constante: distancia de 1 UA en kilómetros
UA_KM = 149_597_870

@dataclass
class TipoPlaneta:
    idPlaneta: int
    tipoPlaneta: str  # GASEOSO, TERRESTRE, ENANO

class Planeta:
    """
    Clase que representa un planeta del sistema solar.
    Atributos:
        nombre (str)
        cantidad_satelites (int)
        masa_kg (float)
        volumen_km3 (float)
        diametro_km (int)
        distancia_media_millones_km (int)  # en millones de km
        tipo (TipoPlaneta)
    """
    def __init__(self, nombre: str = None, cantidad_satelites: int = 0,
                 masa_kg: float = 0.0, volumen_km3: float = 0.0,
                 diametro_km: int = 0, distancia_media_millones_km: int = 0,
                 tipo: TipoPlaneta = None):
        self.nombre = nombre
        self.cantidad_satelites = cantidad_satelites
        self.masa_kg = float(masa_kg)
        self.volumen_km3 = float(volumen_km3)
        self.diametro_km = int(diametro_km)
        self.distancia_media_millones_km = int(distancia_media_millones_km)
        self.tipo = tipo if tipo is not None else TipoPlaneta(0, "DESCONOCIDO")

    def imprimir(self):
        """Imprime los atributos del planeta en pantalla (formato legible)."""
        print(f"Nombre: {self.nombre}")
        print(f"Cantidad de satélites: {self.cantidad_satelites}")
        print(f"Masa (kg): {self.masa_kg}")
        print(f"Volumen (km^3): {self.volumen_km3}")
        print(f"Diámetro (km): {self.diametro_km}")
        print(f"Distancia media al Sol (millones km): {self.distancia_media_millones_km}")
        print(f"Tipo de planeta: {self.tipo.tipoPlaneta} (id={self.tipo.idPlaneta})")

    def densidad(self):
        """Calcula la densidad como masa / volumen. Maneja volumen cero."""
        if self.volumen_km3 == 0:
            print("Volumen es cero; densidad indefinida (se retorna None).")
            return None
        return self.masa_kg / self.volumen_km3

    def es_exterior(self):
        """
        Determina si un planeta es exterior al cinturón de asteroides.
        El cinturón está entre 2.1 y 3.4 UA. Si la distancia media (en AU)
        es mayor que 3.4 UA se considera exterior.
        """
        # Convertir distancia (millones de km) a km
        distancia_km = self.distancia_media_millones_km * 1_000_000
        distancia_au = distancia_km / UA_KM
        return distancia_au > 3.4

def ejecutar_ejercicio1():
    """Función para ejecutar el flujo interactivo del Ejercicio 1 por consola."""
    print("=== Ejercicio 1: Clase Planeta ===")
    try:
        nombre = input("Ingrese el nombre del planeta: ").strip()
        cantidad_sat = int(input("Cantidad de satélites: "))
        masa = float(input("Masa en kilogramos (ej: 5.97e24): "))
        volumen = float(input("Volumen en kilómetros cúbicos (ej: 1.08e12): "))
        diametro = int(input("Diámetro en kilómetros: "))
        distancia = int(input("Distancia media al Sol (en MILLONES de km): "))
        print("Tipo de planeta (escoja número):\n1: GASEOSO\n2: TERRESTRE\n3: ENANO")
        tipo_option = int(input("Opción (1-3): "))
        tipo_map = {1: ("GASEOSO",1), 2: ("TERRESTRE",2), 3: ("ENANO",3)}
        tipo_str, tipo_id = tipo_map.get(tipo_option, ("DESCONOCIDO",0))
        tipo = TipoPlaneta(tipo_id, tipo_str)

        planeta = Planeta(nombre, cantidad_sat, masa, volumen, diametro, distancia, tipo)
        print("\n--- Datos del planeta ingresado ---")
        planeta.imprimir()

        dens = planeta.densidad()
        if dens is None:
            print("Densidad: indefinida")
        else:
            print(f"Densidad (kg / km^3): {dens:.6e}")

        if planeta.es_exterior():
            print("El planeta se considera UN PLANETA EXTERIOR al sistema solar (más allá del cinturón de asteroides).")
        else:
            print("El planeta NO es exterior al sistema solar (se encuentra dentro o antes del cinturón de asteroides).")
    except Exception as e:
        print(f"Error en la entrada: {e}")
