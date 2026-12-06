# Tarea Semana 2 - Programación Orientada a Objetos
# Ejemplo: una mascota

class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    def alimentar(self):
        print(f"{self.nombre} ha recibido su alimento.")


# Creación de dos objetos diferentes de la clase Mascota.
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Luna", "Gato", 2)

# Uso de los métodos de cada objeto.
print("=== MASCOTA 1 ===")
mascota1.mostrar_informacion()
mascota1.alimentar()

print("\n=== MASCOTA 2 ===")
mascota2.mostrar_informacion()
mascota2.alimentar()