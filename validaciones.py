def validar_texto(valor, campo="Valor"):
    """
    Valida que un texto no esté vacío. Retorna el texto limpio.
    """
    valor = str(valor).strip()
    while valor == "":
        print(f"❌ {campo} no puede estar vacío.")
        valor = input("Reingrese: ").strip()
    return valor

def validar_int(valor, campo="Valor", mínimo=None):
    """
    Valida que el valor ingresado sea un entero.
    """
    valor = str(valor).strip()
    while True:
        try:
            numero = int(valor)
            if mínimo is not None and numero < mínimo:
                print(f"❌ {campo} debe ser >= {mínimo}.")
                valor = input("Reingrese: ").strip()
            else:
                return numero
        except ValueError:
            print("❌ Debe ingresar un número entero válido.")
            valor = input("Reingrese: ").strip()

def validar_float(valor, campo="Valor", mínimo=None):
    """
    Valida que el valor ingresado sea un número decimal.
    """
    valor = str(valor).strip()
    while True:
        try:
            numero = float(valor)
            if mínimo is not None and numero < mínimo:
                print(f"❌ {campo} debe ser >= {mínimo}.")
                valor = input("Reingrese: ").strip()
            else:
                return numero
        except ValueError:
            print("❌ Debe ingresar un número válido.")
            valor = input("Reingrese: ").strip()

def validar_opcional_texto(valor):
    """
    Acepta texto vacío (devuelve None si está vacío).
    """
    valor = str(valor).strip()
    return valor if valor != "" else None
