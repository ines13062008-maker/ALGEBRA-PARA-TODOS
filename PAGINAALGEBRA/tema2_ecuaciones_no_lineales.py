import math

# Nombres que se pueden usar al escribir f(x)
PERMITIDOS = {
    "sin": math.sin, "cos": math.cos, "tan": math.tan,
    "exp": math.exp, "sqrt": math.sqrt,
    "ln": math.log, "log": math.log, "log10": math.log10,
    "abs": abs, "pi": math.pi, "e": math.e,
}


def crear_funcion(texto):
    """Convierte un texto como 'x**3 - x - 2' en una función f(x).
    Solo permite la variable x y las funciones de PERMITIDOS."""
    expresion = texto.strip().replace("^", "**")
    codigo = compile(expresion, "<funcion>", "eval")   # SyntaxError si está mal escrita
    for nombre in codigo.co_names:
        if nombre != "x" and nombre not in PERMITIDOS:
            raise NameError(f"'{nombre}' no está permitido")

    def f(x):
        return eval(codigo, {"__builtins__": {}}, {**PERMITIDOS, "x": x})
    return f


def derivada_numerica(f, h=1e-6):
    """Aproxima f'(x) con la diferencia central (f(x+h) - f(x-h)) / 2h."""
    return lambda x: (f(x + h) - f(x - h)) / (2 * h)


# MÉTODO DE BISECCIÓN
def biseccion(f, a, b, tol=1e-4, max_iter=60):
    """Busca una raíz de f en [a, b]. Necesita f(a) y f(b) con signos opuestos."""
    fa, fb = f(a), f(b)
    print(f"f({a:g}) = {fa:.6f}     f({b:g}) = {fb:.6f}")

    if a >= b:
        print("El extremo a debe ser menor que b.")
        return None
    if fa * fb > 0:
        print("f(a) y f(b) tienen el mismo signo: no se puede asegurar una raíz en [a, b].")
        print("Prueba con otro intervalo.")
        return None

    minimas = math.ceil(math.log2((b - a) / tol))
    print(f"Con tolerancia {tol:g} se necesitan al menos {minimas} iteraciones.\n")
    print(f"{'n':>3} {'a':>11} {'b':>11} {'c':>11} {'f(c)':>12} {'error':>10}")

    c, fc, error, n = a, fa, b - a, 0
    for n in range(1, max_iter + 1):
        c = (a + b) / 2                    # punto medio
        fc = f(c)
        error = (b - a) / 2                # cota del error
        print(f"{n:>3} {a:>11.6f} {b:>11.6f} {c:>11.6f} {fc:>12.6f} {error:>10.6f}")
        if fc == 0 or error < tol:
            break
        if f(a) * fc < 0:                  # la raíz está en [a, c]
            b = c
        else:                              # la raíz está en [c, b]
            a = c

    print("\n" + "=" * 45)
    print("RESULTADO")
    print(f"   Raíz aproximada : {c:.6f}")
    print(f"   f(raíz)         : {fc:.6f}")
    print(f"   Error máximo    : {error:.6f}")
    print(f"   Iteraciones     : {n}")
    print("=" * 45)
    return c



# MÉTODO DE NEWTON-RAPHSON
def newton(f, df, x0, tol=1e-6, max_iter=50):
    """Busca una raíz de f partiendo de x0, usando la derivada df."""
    print(f"{'n':>3} {'x(n)':>12} {'f(x(n))':>13} {'f´(x(n))':>13} {'x(n+1)':>12} {'error':>11}")

    x, error, n = x0, None, 0
    for n in range(1, max_iter + 1):
        fx, dfx = f(x), df(x)
        if abs(dfx) < 1e-12:
            print("\nLa derivada es casi 0: la tangente no corta el eje x.")
            print("Prueba con otro valor inicial x0.")
            return None
        x_nuevo = x - fx / dfx             # fórmula de Newton-Raphson
        error = abs(x_nuevo - x)
        print(f"{n:>3} {x:>12.6f} {fx:>13.6f} {dfx:>13.6f} {x_nuevo:>12.6f} {error:>11.6f}")
        x = x_nuevo
        if error < tol:
            break
    else:
        print("\nNo se alcanzó la tolerancia en el máximo de iteraciones.")
        return None

    print("\n" + "=" * 45)
    print("RESULTADO")
    print(f"   Raíz aproximada : {x:.6f}")
    print(f"   f(raíz)         : {f(x):.2e}")
    print(f"   Último error    : {error:.2e}")
    print(f"   Iteraciones     : {n}")
    print("=" * 45)
    return x


# ENTRADA DE DATOS
def leer_numero(mensaje, positivo=False):
    """Pide un número (acepta coma decimal) y repite hasta que sea válido."""
    while True:
        try:
            valor = float(input(mensaje).strip().replace(",", "."))
            if positivo and valor <= 0:
                print("   Debe ser mayor que 0.")
                continue
            return valor
        except ValueError:
            print("   Valor no válido. Ejemplo: 1.5")


def leer_funcion(mensaje):
    """Pide una función en x y repite hasta que esté bien escrita."""
    while True:
        try:
            return crear_funcion(input(mensaje))
        except (SyntaxError, NameError) as error:
            print(f"   No se entiende la función ({error}). Ejemplo: x**3 - x - 2")


def main():
    print("SOLUCIONADOR DE ECUACIONES NO LINEALES - ÁLGEBRA PARA TODOS")
    print("Escribe f(x) usando * para multiplicar y ** (o ^) para potencias.")
    print("Ejemplos: x**3 - x - 2  |  cos(x) - x  |  exp(x) - 3*x\n")

    while True:
        print("1) Bisección    2) Newton-Raphson    0) Salir")
        opcion = input("Elige un método: ").strip()
        if opcion == "0":
            print("¡Hasta pronto!")
            break
        if opcion not in ("1", "2"):
            print("   Opción no válida.\n")
            continue

        f = leer_funcion("f(x) = ")
        try:
            if opcion == "1":
                a = leer_numero("Extremo a: ")
                b = leer_numero("Extremo b: ")
                tol = leer_numero("Tolerancia (ej. 0.001): ", positivo=True)
                print()
                biseccion(f, a, b, tol)
            else:
                texto = input("f'(x) (Enter = calcularla automáticamente): ").strip()
                df = crear_funcion(texto) if texto else derivada_numerica(f)
                x0 = leer_numero("Valor inicial x0: ")
                tol = leer_numero("Tolerancia (ej. 0.000001): ", positivo=True)
                print()
                newton(f, df, x0, tol)
        except (ValueError, ZeroDivisionError, OverflowError, SyntaxError, NameError) as error:
            print(f"\nNo se pudo evaluar la función: {error}")
        print()


if __name__ == "__main__":
    main()
