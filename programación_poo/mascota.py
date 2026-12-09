# mascota.py
# Clase Mascota: representa a una mascota con sus datos y comportamientos.

class Mascota:
    def __init__(self, nombre, especie, edad):
        # Atributos del objeto
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de la mascota."""
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} años")
        print("=====================================")

    def hacer_sonido(self):
        """Abstracción: el usuario solo llama al método, sin saber cómo se decide el sonido."""
        especie = self.especie.lower()
        if especie == "perro":
            sonido = "Guau guau"
        elif especie == "gato":
            sonido = "Miau"
        else:
            sonido = "..."
        print(f"{self.nombre} dice: {sonido}")