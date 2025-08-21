class Animal:
    def __init__(self, nombre, peso, propietario, fecha_cumpleanios, fecha_ultima_vacuna):
        self.__nombre = nombre
        self.__peso = peso
        self.__propietario = propietario
        self.__fecha_cumpleanios = fecha_cumpleanios
        self.__fecha_ultima_vacuna = fecha_ultima_vacuna

    # Getters
    def get_nombre(self):
        return self.__nombre

    def get_peso(self):
        return self.__peso

    def get_propietario(self):
        return self.__propietario

    def get_fecha_cumpleanios(self):
        return self.__fecha_cumpleanios

    def get_fecha_ultima_vacuna(self):
        return self.__fecha_ultima_vacuna

    # Setters
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_peso(self, peso):
        self.__peso = peso

    def set_propietario(self, propietario):
        self.__propietario = propietario

    def set_fecha_cumpleanios(self, fecha):
        self.__fecha_cumpleanios = fecha

    def set_fecha_ultima_vacuna(self, fecha):
        self.__fecha_ultima_vacuna = fecha
