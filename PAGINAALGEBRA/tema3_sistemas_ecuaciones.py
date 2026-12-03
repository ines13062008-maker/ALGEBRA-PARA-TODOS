from fractions import Fraction


def a_texto(v):
    """Muestra un número como entero o fracción (ej. 3, 1/3)."""
    v = Fraction(v)
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def par(v):
    """Pone paréntesis a fracciones y negativos para que no se confundan al dividir."""
    v = Fraction(v)
    return f"({a_texto(v)})" if (v.denominator != 1 or v < 0) else a_texto(v)


def mostrar(M, n):
    """Imprime la matriz aumentada [A | b]."""
    ancho = max(len(a_texto(x)) for fila in M for x in fila)
    for fila in M:
        izq = "  ".join(a_texto(x).rjust(ancho) for x in fila[:n])
        print(f"   [ {izq} | {a_texto(fila[n]).rjust(ancho)} ]")


def ecuacion_texto(fila, n):
    """Escribe una fila como ecuación, por ejemplo: 2x1 + 3x2 = 13."""
    partes = []
    for j in range(n):
        c = fila[j]
        if c == 0:
            continue
        signo = "-" if c < 0 else "+"
        valor = abs(c)
        coef = "" if valor == 1 else a_texto(valor)
        termino = f"{coef}x{j + 1}"
        partes.append(f"{signo} {termino}" if partes else (f"-{termino}" if c < 0 else termino))
    return (" ".join(partes) if partes else "0") + f" = {a_texto(fila[n])}"


def resolver(M, metodo="gauss"):
    """Resuelve el sistema con la matriz aumentada M (n filas, n+1 columnas).
    metodo: 'gauss' o 'jordan'. Devuelve la lista de soluciones o None."""
    n = len(M)
    original = [list(map(Fraction, fila)) for fila in M]
    M = [fila[:] for fila in original]
    jordan = (metodo == "jordan")
    paso = 0

    print("Matriz aumentada inicial:")
    mostrar(M, n)

    fila, pivotes = 0, []
    for col in range(n):
        # 1) Buscar un pivote distinto de cero en esta columna
        p = next((r for r in range(fila, n) if M[r][col] != 0), None)
        if p is None:
            continue

        # 2) Intercambiar filas si hace falta
        if p != fila:
            M[fila], M[p] = M[p], M[fila]
            paso += 1
            print(f"\nPaso {paso}: F{fila + 1} <-> F{p + 1}   (el pivote no puede ser 0)")
            mostrar(M, n)

        # 3) Gauss-Jordan: convertir el pivote en 1
        if jordan and M[fila][col] != 1:
            d = M[fila][col]
            M[fila] = [v / d for v in M[fila]]
            paso += 1
            print(f"\nPaso {paso}: F{fila + 1} <- F{fila + 1} / {par(d)}   (pivote = 1)")
            mostrar(M, n)

        # 4) Hacer ceros en la columna del pivote
        objetivo = range(n) if jordan else range(fila + 1, n)
        for r in objetivo:
            if r != fila and M[r][col] != 0:
                factor = M[r][col] / M[fila][col]
                M[r] = [a - factor * b for a, b in zip(M[r], M[fila])]
                paso += 1
                print(f"\nPaso {paso}: F{r + 1} <- F{r + 1} - ({a_texto(factor)})·F{fila + 1}")
                mostrar(M, n)

        pivotes.append(col)
        fila += 1

    # ¿Qué tipo de sistema es?
    for f in M:
        if all(c == 0 for c in f[:n]) and f[n] != 0:
            print("\nAparece una fila 0 0 ... 0 | c con c distinto de 0.")
            print("RESULTADO: el sistema NO tiene solución (incompatible).")
            return None
    if len(pivotes) < n:
        print("\nHay menos pivotes que incógnitas.")
        print("RESULTADO: el sistema tiene INFINITAS soluciones (compatible indeterminado).")
        return None

    # Solución única
    x = [Fraction(0)] * n
    if jordan:
        x = [M[i][n] / M[i][i] for i in range(n)]
    else:
        print("\nSustitución hacia atrás:")
        for i in range(n - 1, -1, -1):
            suma = sum(M[i][j] * x[j] for j in range(i + 1, n))
            x[i] = (M[i][n] - suma) / M[i][i]
            print(f"   x{i + 1} = ({a_texto(M[i][n])} - {a_texto(suma)}) / {par(M[i][i])} = {a_texto(x[i])}")

    print("\n" + "=" * 45)
    print("RESULTADO (solución única)")
    for i, v in enumerate(x):
        print(f"   x{i + 1} = {a_texto(v)}" + (f"   ({float(v):.6g})" if v.denominator != 1 else ""))

    print("\nComprobación en las ecuaciones originales:")
    for fila_o in original:
        izq = sum(fila_o[j] * x[j] for j in range(n))
        ok = "✓" if izq == fila_o[n] else "✗"
        print(f"   {ecuacion_texto(fila_o, n)}  ->  {a_texto(izq)} = {a_texto(fila_o[n])} {ok}")
    print("=" * 45)
    return x


# ---------------------------------------------------
# ENTRADA DE DATOS
# ---------------------------------------------------
def leer_sistema():
    """Pide el tamaño y los coeficientes. Acepta decimales y fracciones (1/3)."""
    while True:
        try:
            n = int(input("Número de ecuaciones (= número de incógnitas, 2 a 6): "))
            if 2 <= n <= 6:
                break
        except ValueError:
            pass
        print("   Escribe un entero entre 2 y 6.")

    print(f"Escribe cada ecuación con {n + 1} números separados por espacios:")
    print("coeficientes de x1 ... x%d y al final el término independiente." % n)
    print("Ejemplo: 2x + 3y = 13  se escribe  ->  2 3 13\n")

    M = []
    for i in range(n):
        while True:
            texto = input(f"Ecuación {i + 1}: ").replace(",", ".").split()
            try:
                fila = [Fraction(t) for t in texto]
                if len(fila) == n + 1:
                    M.append(fila)
                    break
            except (ValueError, ZeroDivisionError):
                pass
            print(f"   Escribe exactamente {n + 1} números válidos.")
    return M


def main():
    print("RESOLVEDOR DE SISTEMAS DE ECUACIONES - ÁLGEBRA PARA TODOS\n")
    while True:
        M = leer_sistema()
        n = len(M)
        print("\nSistema ingresado:")
        for fila in M:
            print("   " + ecuacion_texto(fila, n))

        print("\n1) Gauss    2) Gauss-Jordan")
        metodo = "jordan" if input("Elige un método: ").strip() == "2" else "gauss"
        print()
        resolver(M, metodo)

        if input("\n¿Resolver otro sistema? (s/n): ").strip().lower() != "s":
            print("¡Hasta pronto!")
            break
        print()


if __name__ == "__main__":
    main()
