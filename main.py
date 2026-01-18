# Archivo principal del programa
# Crea instancias y ejecuta el programa

from modelos.persona import Persona
from modelos.estudiante import Estudiante
from servicios.gestion_personas import mostrar_presentaciones

def main():
    persona1 = Persona("Mario", 30)
    estudiante1 = Estudiante("Sofia", 20, "Ingeniería en Tecnologías de la información")

    lista = [persona1, estudiante1]

    mostrar_presentaciones(lista)

if __name__ == "__main__":
    main()


