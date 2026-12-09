# Programación Tradicional: registro de una mascota
# Se usan únicamente variables y funciones (sin clases ni objetos).

def registrar_mascota():
    """Solicita por teclado los datos de la mascota y los devuelve."""
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota (años): "))
    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra la información registrada de forma organizada."""
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} años")
    print("=====================================")


# Programa principal
print("--- Registro de mascota (Programación Tradicional) ---")
nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
mostrar_mascota(nombre_mascota, especie_mascota, edad_mascota)