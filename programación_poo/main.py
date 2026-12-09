# main.py
# Programa principal: crea objetos de la clase Mascota y usa sus métodos.

from mascota import Mascota

# Creación de objetos (instancias de la clase Mascota)
mascota1 = Mascota("Copo", "Perro", 4)
mascota2 = Mascota("Pelusa", "Gata", 8)

# Ejecución de los métodos de cada objeto
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()