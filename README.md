# tarea_semana3_poo
# Comparación entre Programación Tradicional y Programación Orientada a Objetos

**Estudiante:** Fernanda Noemi Tipán Cantuña
**Asignatura:** Programación Orientada a Objetos
**Nivel:** Segundo semestre
**Actividad:** Semana 3

## Descripción de los programas

### programacion_tradicional/tradicional.py
Programa que registra y muestra el nombre, la especie y la edad de una
mascota. Se desarrolló usando únicamente variables y funciones
(`registrar_mascota()` y `mostrar_mascota()`), con los datos ingresados por
teclado. No utiliza clases ni objetos.

### programacion_poo/
Programa que resuelve el mismo problema con Programación Orientada a Objetos.
- **mascota.py:** contiene la clase `Mascota`, con los atributos `nombre`,
  `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`.
- **main.py:** crea dos objetos de la clase `Mascota` y ejecuta sus métodos
  para mostrar la información de cada uno.

## Reflexión sobre las diferencias

En la programación tradicional, los datos y las funciones están separados: la
información se guarda en variables sueltas y se pasa de una función a otra.
Funciona bien para programas pequeños, pero si se quisieran manejar varias
mascotas el código se volvería repetitivo y más difícil de organizar.

En la Programación Orientada a Objetos, los datos (atributos) y el
comportamiento (métodos) se agrupan dentro de una clase, y cada mascota es un
objeto independiente creado a partir de ella. Esto hace que el código sea más
ordenado, reutilizable y fácil de ampliar. Además, la abstracción permite usar
métodos como `hacer_sonido()` sin necesidad de conocer cómo funcionan por
dentro.

En conclusión, para una tarea tan simple ambos enfoques funcionan, pero la POO
resulta más escalable y organizada cuando el sistema crece.
