def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "No se puede dividir entre cero"
    return a / b

def potenciar(a, b):
    return a ** b

def raiz_cuadrada(a):
    if a < 0:
        return "No se puede calcular la raíz cuadrada de un número negativo"
    return a ** 0.5

def es_par(num):
    return num % 2 == 0