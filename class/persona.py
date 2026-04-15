
class Persona:
    def __init__(self, nombre, genero, ocupacion):
        self._nombre = nombre
        self._genero = genero
        self._ocupacion = ocupacion

    def __str__(self):
        return (f'Persona [nombre: {self._nombre}, genero: {self._genero}'
                f', ocupacion: {self._ocupacion}]')


if __name__ == '__main__':
    persona1 = Persona("luis","Masculino", "estudiante")
    print(persona1._nombre)
    print(persona1._genero)
    print(persona1._ocupacion)
    persona1._nombre = "juan"
    print(persona1._nombre)
    print(persona1.__str__())

    p2 = Persona("maria","femenino", "doctora")
    print(p2._nombre)


