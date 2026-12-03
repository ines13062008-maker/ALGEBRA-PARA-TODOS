# =====================================================
# ÁLGEBRA PARA TODOS - TEMA 4: MÉTODOS NUMÉRICOS EN MATRICES
# Calculadora de matrices con procedimiento paso a paso:
#   1) Suma y resta        2) Producto        3) Transpuesta
#   4) Matriz inversa (Gauss-Jordan sobre [A | I])
#   5) Método LU (A = L·U) y solución de A·x = b
# Usa fracciones exactas, así que no hay errores de redondeo.
# =====================================================

from fractions import Fraction


def a_texto(v):
    """Muestra un número como entero o fracción (ej. 3, 3/2)."""
    v = Fraction(v)
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def par(v):
    """Pone paréntesis a fracciones y negativos para que no se confundan al dividir."""
    v = Fraction(v)
    return f"({a_texto(v)})" if (v.denominator != 1 or v < 0) else a_texto(v)


def mostrar(M, nombre="", aug=0):
    """Imprime una matriz. Si aug > 0, separa con | las últimas aug columnas."""
    if nombre:
        print(f"{nombre}:")
    ancho = max(len(a_texto(x)) for fila in M for x in fila)
    for fila in M:
        corte = len(fila) - aug
        izq = "  ".join(a_texto(x).rjust(ancho) for x in fila[:corte])
        if aug:
            der = "  ".join(a_texto(x).rjust(ancho) for x in fila[corte:])
            print(f"   [ {izq} | {der} ]")
        else:
            print(f"   [ {izq} ]")


def orden(M):
    return f"{len(M)}x{len(M[0])}"


# ---------------------------------------------------
# OPERACIONES BÁSICAS
# ---------------------------------------------------
def sumar(A, B, signo=1):
    """Suma (signo=1) o resta (signo=-1) entrada por entrada."""
    if orden(A) != orden(B):
        print(f"No se puede: A es {orden(A)} y B es {orden(B)}. Deben tener el mismo orden.")
        return None
    C = [[a + signo * b for a, b in zip(fa, fb)] for fa, fb in zip(A, B)]
    simbolo = "+" if signo == 1 else "-"
    print("Cada entrada: c(i,j) = a(i,j) " + simbolo + " b(i,j)")
    mostrar(C, "Resultado")
    return C


def multiplicar(A, B):
    """Producto A·B: c(i,j) = suma de a(i,k)·b(k,j)."""
    if len(A[0]) != len(B):
        print(f"No se puede: A tiene {len(A[0])} columnas y B tiene {len(B)} filas. Deben ser iguales.")
        return None
    m, n, p = len(A), len(B), len(B[0])
    print(f"A es {orden(A)} y B es {orden(B)}  ->  A·B es {m}x{p}\n")
    C = [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(p)] for i in range(m)]
    if m * p <= 16:
        for i in range(m):
            for j in range(p):
                termino = " + ".join(f"({a_texto(A[i][k])})·({a_texto(B[k][j])})" for k in range(n))
                print(f"   c{i + 1}{j + 1} = {termino} = {a_texto(C[i][j])}")
        print()
    mostrar(C, "Resultado A·B")
    return C


def transpuesta(A):
    """Cambia filas por columnas: (Aᵀ)(i,j) = a(j,i)."""
    T = [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]
    mostrar(T, "Transpuesta")
    return T


# ---------------------------------------------------
# MATRIZ INVERSA (Gauss-Jordan sobre [A | I])
# ---------------------------------------------------
def inversa(A):
    n = len(A)
    if any(len(f) != n for f in A):
        print("Solo las matrices cuadradas tienen inversa.")
        return None

    M = [list(f) + [Fraction(int(i == j)) for j in range(n)] for i, f in enumerate(A)]
    print("Formamos [A | I]:")
    mostrar(M, aug=n)
    paso = 0

    for col in range(n):
        p = next((r for r in range(col, n) if M[r][col] != 0), None)
        if p is None:
            print("\nNo hay pivote en la columna %d: det(A) = 0, la matriz NO tiene inversa." % (col + 1))
            return None
        if p != col:
            M[col], M[p] = M[p], M[col]
            paso += 1
            print(f"\nPaso {paso}: F{col + 1} <-> F{p + 1}")
            mostrar(M, aug=n)
        if M[col][col] != 1:
            d = M[col][col]
            M[col] = [v / d for v in M[col]]
            paso += 1
            print(f"\nPaso {paso}: F{col + 1} <- F{col + 1} / {par(d)}")
            mostrar(M, aug=n)
        for r in range(n):
            if r != col and M[r][col] != 0:
                factor = M[r][col]
                M[r] = [a - factor * b for a, b in zip(M[r], M[col])]
                paso += 1
                print(f"\nPaso {paso}: F{r + 1} <- F{r + 1} - ({a_texto(factor)})·F{col + 1}")
                mostrar(M, aug=n)

    inv = [fila[n:] for fila in M]
    print()
    mostrar(inv, "A^-1 (matriz inversa)")
    print("\nComprobación A·A^-1 (debe dar la identidad):")
    mostrar([[sum(A[i][k] * inv[k][j] for k in range(n)) for j in range(n)] for i in range(n)])
    return inv


# ---------------------------------------------------
# MÉTODO LU (Doolittle: L con unos en la diagonal)
# ---------------------------------------------------
def lu(A):
    """Factoriza A = L·U. Devuelve (L, U) o None si necesita intercambio de filas."""
    n = len(A)
    if any(len(f) != n for f in A):
        print("La factorización LU se hace con matrices cuadradas.")
        return None

    U = [fila[:] for fila in A]
    L = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    print("Hacemos ceros debajo de la diagonal; cada multiplicador se guarda en L.\n")

    for k in range(n):
        if U[k][k] == 0:
            print(f"El pivote u{k + 1}{k + 1} es 0: hay que intercambiar filas (PA = LU).")
            print("Reordena las ecuaciones y vuelve a intentarlo.")
            return None
        for i in range(k + 1, n):
            m = U[i][k] / U[k][k]
            L[i][k] = m
            U[i] = [a - m * b for a, b in zip(U[i], U[k])]
            print(f"   m{i + 1}{k + 1} = {a_texto(U[i][k] + m * U[k][k])} / {par(U[k][k])} = {a_texto(m)}"
                  f"   ->   F{i + 1} <- F{i + 1} - ({a_texto(m)})·F{k + 1}")

    print()
    mostrar(L, "L (triangular inferior)")
    mostrar(U, "U (triangular superior)")
    producto = [[sum(L[i][k] * U[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    print("\nComprobación L·U = A:", "✓" if producto == A else "✗")
    return L, U


def resolver_lu(L, U, b):
    """Resuelve L·y = b (hacia adelante) y luego U·x = y (hacia atrás)."""
    n = len(L)
    y = [Fraction(0)] * n
    print("\nPaso 1: resolver L·y = b (hacia adelante)")
    for i in range(n):
        suma = sum(L[i][j] * y[j] for j in range(i))
        y[i] = b[i] - suma
        print(f"   y{i + 1} = {a_texto(b[i])} - {a_texto(suma)} = {a_texto(y[i])}")

    x = [Fraction(0)] * n
    print("\nPaso 2: resolver U·x = y (hacia atrás)")
    for i in range(n - 1, -1, -1):
        suma = sum(U[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (y[i] - suma) / U[i][i]
        print(f"   x{i + 1} = ({a_texto(y[i])} - {a_texto(suma)}) / {par(U[i][i])} = {a_texto(x[i])}")

    print("\n" + "=" * 45)
    print("SOLUCIÓN")
    for i, v in enumerate(x):
        print(f"   x{i + 1} = {a_texto(v)}")
    print("=" * 45)
    return x


# ---------------------------------------------------
# ENTRADA DE DATOS
# ---------------------------------------------------
def leer_entero(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if 1 <= valor <= 8:
                return valor
        except ValueError:
            pass
        print("   Escribe un entero entre 1 y 8.")


def leer_fila(mensaje, cantidad):
    """Lee 'cantidad' números separados por espacios (decimales o fracciones)."""
    while True:
        try:
            fila = [Fraction(t) for t in input(mensaje).replace(",", ".").split()]
            if len(fila) == cantidad:
                return fila
        except (ValueError, ZeroDivisionError):
            pass
        print(f"   Escribe exactamente {cantidad} números válidos separados por espacios.")


def leer_matriz(nombre, cuadrada=False):
    filas = leer_entero(f"Filas de {nombre}: ")
    columnas = filas if cuadrada else leer_entero(f"Columnas de {nombre}: ")
    print(f"Escribe cada fila de {nombre} con {columnas} números separados por espacios.")
    M = [leer_fila(f"  Fila {i + 1}: ", columnas) for i in range(filas)]
    print()
    return M


def main():
    print("CALCULADORA DE MATRICES - ÁLGEBRA PARA TODOS")
    print("Puedes usar decimales (0.5) o fracciones (1/2).\n")
    while True:
        print("1) Suma  2) Resta  3) Producto  4) Transpuesta  5) Inversa  6) Método LU  0) Salir")
        op = input("Elige una opción: ").strip()
        print()
        if op == "0":
            print("¡Hasta pronto!")
            break
        elif op in ("1", "2", "3"):
            A = leer_matriz("A")
            B = leer_matriz("B")
            print()
            if op == "3":
                multiplicar(A, B)
            else:
                sumar(A, B, 1 if op == "1" else -1)
        elif op == "4":
            transpuesta(leer_matriz("A"))
        elif op == "5":
            A = leer_matriz("A", cuadrada=True)
            inversa(A)
        elif op == "6":
            A = leer_matriz("A", cuadrada=True)
            resultado = lu(A)
            if resultado and input("\n¿Resolver A·x = b con esta factorización? (s/n): ").strip().lower() == "s":
                b = leer_fila("Escribe el vector b: ", len(A))
                resolver_lu(resultado[0], resultado[1], b)
        else:
            print("Opción no válida.")
        print()


if __name__ == "__main__":
    main()
