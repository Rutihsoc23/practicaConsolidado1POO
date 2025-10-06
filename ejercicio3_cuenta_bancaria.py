# ejercicio3_cuenta_bancaria.py
# Implementación de Cuenta, CuentaAhorros y CuentaCorriente con herencia según el enunciado.
class Cuenta:
    """
    Clase base Cuenta bancaria.
    Atributos:
        saldo (float)
        num_depositos (int)
        num_retiros (int)
        tasa_anual (float)  # en porcentaje (ej: 5.0 para 5% anual)
        comision_mensual (float)
    """
    def __init__(self, saldo_inicial: float, tasa_anual: float):
        self.saldo = float(saldo_inicial)
        self.num_depositos = 0
        self.num_retiros = 0
        self.tasa_anual = float(tasa_anual)
        self.comision_mensual = 0.0

    def depositar(self, monto: float):
        if monto <= 0:
            print("El monto a depositar debe ser mayor a cero.")
            return False
        self.saldo += monto
        self.num_depositos += 1
        return True

    def retirar(self, monto: float):
        if monto <= 0:
            print("El monto a retirar debe ser mayor a cero.")
            return False
        if monto > self.saldo:
            print("No se puede retirar más que el saldo disponible.")
            return False
        self.saldo -= monto
        self.num_retiros += 1
        return True

    def calcular_interes_mensual(self):
        """
        Calcula el interés mensual basado en la tasa anual
        e incrementa el saldo en consecuencia.
        """
        interes_mensual = (self.tasa_anual / 100.0) / 12.0
        monto_interes = self.saldo * interes_mensual
        self.saldo += monto_interes
        return monto_interes

    def imprimir(self):
        print(f"Saldo: {self.saldo:.2f}")
        print(f"Número de depósitos: {self.num_depositos}")
        print(f"Número de retiros: {self.num_retiros}")
        print(f"Tasa anual (%): {self.tasa_anual}")
        print(f"Comisión mensual: {self.comision_mensual:.2f}")

class CuentaAhorros(Cuenta):
    """
    Cuenta de ahorros: tiene un atributo activo (boolean).
    Si el saldo < 10,000 la cuenta está inactiva.
    Además, se redefine el método imprimir para mostrar saldo, comisión y transacciones.
    """
    def __init__(self, saldo_inicial: float, tasa_anual: float):
        super().__init__(saldo_inicial, tasa_anual)
        self.activa = self.saldo >= 10000.0

    def imprimir(self):
        total_transacciones = self.num_depositos + self.num_retiros
        print("=== Cuenta de Ahorros ===")
        print(f"Saldo: {self.saldo:.2f}")
        print(f"Comisión mensual: {self.comision_mensual:.2f}")
        print(f"Número de transacciones (depósitos + retiros): {total_transacciones}")
        print(f"Activa: {'Sí' if self.activa else 'No'}")

class CuentaCorriente(Cuenta):
    """
    Cuenta corriente: posee atributo sobregiro (float), inicializado en cero.
    Redefine imprimir para incluir sobregiro.
    """
    def __init__(self, saldo_inicial: float, tasa_anual: float):
        super().__init__(saldo_inicial, tasa_anual)
        self.sobregiro = 0.0

    def retirar(self, monto: float):
        if monto <= 0:
            print("El monto a retirar debe ser mayor a cero.")
            return False

        if monto <= self.saldo:
            # Retiro normal
            self.saldo -= monto
        else:
            # Retiro mayor al saldo: se usa sobregiro
            exceso = monto - self.saldo
            self.sobregiro += exceso
            self.saldo = 0.0
            print(f"Se ha usado sobregiro por un monto de {exceso:.2f}")

        self.num_retiros += 1
        return True

    def imprimir(self):
        total_transacciones = self.num_depositos + self.num_retiros
        print("=== Cuenta Corriente ===")
        print(f"Saldo: {self.saldo:.2f}")
        print(f"Comisión mensual: {self.comision_mensual:.2f}")
        print(f"Número de transacciones (depósitos + retiros): {total_transacciones}")
        print(f"Sobregiro: {self.sobregiro:.2f}")

def ejecutar_ejercicio3():
    """Flujo interactivo que controla la creación y operaciones de cuentas por consola."""
    try:
        print("=== Ejercicio 3: Cuentas Bancarias (Herencia) ===")
        # Cuenta de Ahorros
        print("\n-- Creación de Cuenta de Ahorros --")
        saldo_ah = float(input("Saldo inicial (Cuenta Ahorros): "))
        tasa_ah = float(input("Tasa anual (%) para Cuenta Ahorros: "))
        ca = CuentaAhorros(saldo_ah, tasa_ah)
        print("Realice un depósito en la cuenta de ahorros:")
        monto_dep = float(input("Monto a depositar: "))
        ca.depositar(monto_dep)
        print("Realice un retiro en la cuenta de ahorros:")
        monto_ret = float(input("Monto a retirar: "))
        ca.retirar(monto_ret)
        # Calcular interés mensual y mostrar
        monto_interes = ca.calcular_interes_mensual()
        print(f"Interés mensual aplicado a la cuenta de ahorros: {monto_interes:.2f}")
        ca.imprimir()

        # Cuenta Corriente
        print("\n-- Creación de Cuenta Corriente --")
        saldo_cc = float(input("Saldo inicial (Cuenta Corriente): "))
        tasa_cc = float(input("Tasa anual (%) para Cuenta Corriente: "))
        cc = CuentaCorriente(saldo_cc, tasa_cc)
        print("Realice un depósito en la cuenta corriente:")
        monto_dep2 = float(input("Monto a depositar: "))
        cc.depositar(monto_dep2)
        print("Realice un retiro en la cuenta corriente:")
        monto_ret2 = float(input("Monto a retirar: "))
        cc.retirar(monto_ret2)
        monto_interes2 = cc.calcular_interes_mensual()
        print(f"Interés mensual aplicado a la cuenta corriente: {monto_interes2:.2f}")
        cc.imprimir()
    except Exception as e:
        print(f"Error en la entrada: {e}")
