from fractions import Fraction


def leer_numero(mensaje):
    """Pide un número y repite la pregunta hasta que sea válido.
    Acepta decimales (3.14 o 3,14) y fracciones (22/7)."""
    while True:
        texto = input(mensaje).strip().replace(",", ".")
        try:
            return float(Fraction(texto))
        except (ValueError, ZeroDivisionError):
            print("   Valor no válido. Ejemplos: 50, 3.14, 22/7")


def calcular_errores(valor_real, valor_aprox):
    """Devuelve (error absoluto, error relativo, error porcentual).
    Si el valor real es 0, el error relativo no existe (None)."""
    ea = abs(valor_real - valor_aprox)       # Error absoluto
    if valor_real == 0:
        return ea, None, None                # No se puede dividir entre 0
    er = ea / abs(valor_real)                # Error relativo
    erp = er * 100                           # Error porcentual
    return ea, er, erp


def fmt(numero):
    """Da formato a un número (hasta 6 cifras significativas)."""
    return f"{numero:.6g}"


def mostrar_resultados(vr, va):
    """Muestra el procedimiento paso a paso y los resultados."""
    ea, er, erp = calcular_errores(vr, va)

    print("\n" + "=" * 45)
    print("PASO 1 - Error absoluto")
    print(f"   Ea = |Vreal - Vaprox| = |{fmt(vr)} - {fmt(va)}| = {fmt(ea)}")

    if er is None:
        print("\nEl valor real es 0: el error relativo no se puede")
        print("calcular porque no se puede dividir entre cero.")
    else:
        print("\nPASO 2 - Error relativo")
        print(f"   Er = Ea / |Vreal| = {fmt(ea)} / {fmt(abs(vr))} = {fmt(er)}")
        print("\nPASO 3 - Error relativo porcentual")
        print(f"   Er% = Er x 100 = {fmt(er)} x 100 = {fmt(erp)} %")

    print("\n" + "-" * 45)
    print("RESUMEN")
    print(f"   Error absoluto            : {fmt(ea)}")
    if er is not None:
        print(f"   Error relativo            : {fmt(er)}")
        print(f"   Error relativo porcentual : {fmt(erp)} %")
        print(f"\nEl valor aproximado se aleja un {fmt(erp)} % del valor real.")
    print("=" * 45)


def main():
    print("CALCULADORA DE ERRORES - ÁLGEBRA PARA TODOS")
    print("Escribe los valores (puedes usar decimales o fracciones).\n")

    while True:
        valor_real = leer_numero("Valor real: ")
        valor_aprox = leer_numero("Valor aproximado: ")
        mostrar_resultados(valor_real, valor_aprox)

        otra = input("\n¿Calcular otro? (s/n): ").strip().lower()
        if otra != "s":
            print("¡Hasta pronto!")
            break
        print()


if __name__ == "__main__":
    main()
