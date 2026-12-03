import math

print("==========================================")
print("           METODO DE BISECCION")
print("==========================================")

funcion = input("Ingrese la funcion f(x): ")
xi = float(input("Ingrese el limite inferior xi: "))
xs = float(input("Ingrese el limite superior xs: "))
tolerancia = float(input("Ingrese la tolerancia (%): "))
max_iter = int(input("Ingrese el maximo de iteraciones: "))


def f(x):
    return eval(funcion, {"__builtins__": {}}, {"x": x, "math": math})


if f(xi) * f(xs) > 0:
    print("\nNo existe cambio de signo en el intervalo.")
    print("El metodo de biseccion no puede aplicarse.")

else:
    print("\nTABLA DE ITERACIONES")
    print("====================================================================")
    print("Iteracion      xi          xs          xr        f(xr)      Error (%)")
    print("====================================================================")

    error = 100
    xr_anterior = None

    for i in range(1, max_iter + 1):

        xr = (xi + xs) / 2
        fxr = f(xr)

        if xr_anterior is not None:
            error = abs((xr - xr_anterior) / xr) * 100

        print(f"{i:^9} {xi:^11.6f} {xs:^11.6f} {xr:^11.6f} {fxr:^11.6f} {error:^11.6f}")

        if fxr == 0:
            error = 0
            print("====================================================================")
            print("\nRESULTADO")
            print("==========================================")
            print("Raiz aproximada:", round(xr, 8))
            print("Error:", round(error, 8), "%")
            print("Iteraciones:", i)
            break

        if error < tolerancia:
            print("====================================================================")
            print("\nRESULTADO")
            print("==========================================")
            print("Raiz aproximada:", round(xr, 8))
            print("Error:", round(error, 8), "%")
            print("Iteraciones:", i)
            break

        if f(xi) * fxr < 0:
            xs = xr
        else:
            xi = xr

        xr_anterior = xr

    else:
        print("====================================================================")
        print("\nRESULTADO")
        print("==========================================")
        print("Se alcanzo el maximo de iteraciones.")
        print("Raiz aproximada:", round(xr, 8))
        print("Error:", round(error, 8), "%")

