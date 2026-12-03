import math

print("==========================================")
print("        METODO DE NEWTON-RAPHSON")
print("==========================================")

funcion = input("Ingrese la funcion f(x): ")
derivada = input("Ingrese la derivada f'(x): ")
x = float(input("Ingrese el valor inicial x0: "))
tolerancia = float(input("Ingrese la tolerancia (%): "))
max_iter = int(input("Ingrese el maximo de iteraciones: "))


def f(x):
    return eval(funcion, {"__builtins__": {}}, {"x": x, "math": math})


def df(x):
    return eval(derivada, {"__builtins__": {}}, {"x": x, "math": math})


print("\nTABLA DE ITERACIONES")
print("================================================================")
print("Iteracion        xn          f(xn)        f'(xn)       xn+1       Error (%)")
print("================================================================")


for i in range(1, max_iter + 1):

    fx = f(x)
    dfx = df(x)

    xnuevo = x - (fx / dfx)

    error = abs((xnuevo - x) / xnuevo) * 100

    print(f"{i:^9} {x:^11.6f} {fx:^13.6f} {dfx:^13.6f} {xnuevo:^11.6f} {error:^11.6f}")

    if error < tolerancia:
        print("================================================================")
        print("\nRESULTADO")
        print("==========================================")
        print("Raiz aproximada:", round(xnuevo, 8))
        print("Error:", round(error, 8), "%")
        print("Iteraciones:", i)
        break

    x = xnuevo

else:
    print("================================================================")
    print("\nRESULTADO")
    print("==========================================")
    print("Se alcanzo el maximo de iteraciones.")
    print("Raiz aproximada:", round(xnuevo, 8))
    print("Error:", round(error, 8), "%")