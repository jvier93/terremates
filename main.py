
from Terremates.operaciones import *
from utils import solicitar_numero

def menu():
    while True:
     print("Seleccione una operación:")
     print("1. Sumar")
     print("2. Restar")
     print("3. Multiplicar")
     print("4. Dividir")
     print("5. Potenciar")
     print("6. Raíz Cuadrada")
     print("7. Verificar si es Par")
     print("0. Salir")
     opcion = input("Ingrese el número de la operación que desea realizar: ")
     
     if opcion == "0":
        break
     else:
        ejecutar_operacion(opcion)



def ejecutar_operacion(tipo_operacion):
   
        a = solicitar_numero("a")
        b=None
        if tipo_operacion != "6" and tipo_operacion != "7":
         b = solicitar_numero("b")
        if tipo_operacion == "1":
            print(f"{a}+{b}={sumar(a, b)}" )
        elif tipo_operacion == "2":
            print(f"{a}-{b}={restar(a, b)}" )
        elif tipo_operacion == "3":
            print(f"{a}*{b}={multiplicar(a, b)}" )
        elif tipo_operacion == "4":
            print(f"{a}/{b}={dividir(a, b)}" )
        elif tipo_operacion == "5":
            print(f"{a}**{b}={potenciar(a, b)}" )
        elif tipo_operacion == "6":
            print(f"√{a}={raiz_cuadrada(a)}" )
        elif tipo_operacion == "7":
            if es_par(a):
                print(f"{a} es un numero par.")
            else:
                print(f"{a} es un número impar.")
  
menu()