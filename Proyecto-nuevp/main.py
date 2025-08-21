from Clases.Animal import Animal

def main():
    # Instancia de la clase Animal
    mascota = Animal(
        nombre="Camila",
        peso=7.8,
        propietario="Mauricio",
        fecha_cumpleanios="2021-03-12",
        fecha_ultima_vacuna="2024-06-20"
    )

    # Lectura con getters
    print("Nombre:", mascota.get_nombre())
    print("Peso:", mascota.get_peso())
    print("Propietario:", mascota.get_propietario())
    print("Cumpleaños:", mascota.get_fecha_cumpleanios())
    print("Última vacuna:", mascota.get_fecha_ultima_vacuna())

    # Actualización con setters
    mascota.set_nombre("Camila Bella")
    mascota.set_peso(8.1)

    print("\n--- Después de actualizar ---")
    print("Nombre:", mascota.get_nombre())
    print("Peso:", mascota.get_peso())

if __name__ == "__main__":
    main()
