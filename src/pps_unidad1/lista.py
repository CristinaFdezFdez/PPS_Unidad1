def estaEnRango(valor, minimo, maximo):
    if valor >= minimo and valor <= maximo:
        return True
    else:
        return False


def estaEnLista(valor, lista):
    if valor in lista:
        return True
    else:
        return False


if __name__ == "__main__":
    numeros = [6, 14, 11, 3, 2, 1, 15, 19]

    numero = int(input("Introduce un número del 1 al 20: "))

    if estaEnRango(numero, 1, 20):
        if estaEnLista(numero, numeros):
            print("El número está dentro de la lista.")
        else:
            print("El número no está dentro de la lista.")
    else:
        print("El número está fuera del rango permitido.")