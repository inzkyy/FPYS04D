def resta(a,b):
    resta=a-b
    print(f"La resta es {resta}")
def sumar(a,b):
    suma=a+b
    print(f"La suma es {suma}")
def opcion():
    opcion(int(input("ingresa una opcion: ")))
    return opcion
def menu():
    print("1 Hola\n2 Adios\3 Suma\n4 Resta")

def main():
    try:
        match opcion():
            case 1:
                print("Hola")
            case 2:
                print("Adios")
            case 3:
                1=int(input("Ingresa el primer numero:"))
                2=int(input("Ingresa el segundo numero:"))
                sumar(1,2)
            case 4:
                1=int(input("Ingresa el primer numero:"))
                2=int(input("Ingresa el segundo numero:"))
                resta(1,2)
    except ValueError:
        print("Tipo de dato no valido")
main()