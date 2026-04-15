class Estudiante:
    '''
    clase que permite crear un objeto tipo estudiante
    '''
    def __init__(self, nombre:str , apellido:str , cedula:str, email:str=None, semestre:str=None, materias:tuple=None):
        self._nombre = nombre
        self._apellido = apellido
        self._cedula = cedula
        self._email = email
        self._semestre = semestre
        self._materias = materias

    #metodo para modificar el valor del atributo nombre
    def setnombre(self,nuevo_nombre):
        self._nombre = nuevo_nombre

    #Metodo papara obtener valor del atributo apellido
    def setapellido(self,nuevo_apellido):
        self._apellido = nuevo_apellido

    #metodo para atributo cedula
    @property
    def cedula(self,nuevo_cedula):
        self._cedula = nuevo_cedula

    #metodo atributo email
    def setemail(self,nuevo_semestre):
        self._email = nuevo_email

    #metodo atributo semestre
    @semestre.setter
    def semestre(self,nuevo_semestre):
        self._semestre = nuevo_semestre
    #metodo atributo  materias
    @materias.setter
    def materias(self,nuevas_materias):
        self._materias = nuevas_materias


    def __str__(self):
        return (f'Estudiante [{self.__dict__.__str__()}]')

if __name__ == '__main__':
    e1= Estudiante ('Carlos','Paz','0123456789','carlos@gmail','primero','matematicas')
    print(e1._nombre)
    print(e1)
    print('uso de metodos de encapsulamiento')
    print(e1._nombre)
    e1._nombre='juan'
    print(e1._nombre)
    print(e1._apellido)
    e1._apellido='argandoña'
    print(e1._apellido)
    print(e1._cedula)
    e1._cedula='0957967581'
    print(e1._cedula)
    print(e1._semestre)
    e1._semestre='tercero'
    print(e1._semestre)
    print(e1._materias)
    e1._materias='contabilidad'
    print(e1._materias)



    e2= Estudiante(nombre='Maria',apellido='Perez',cedula='0123456789',email='maria@gmail')
    print('uso de metodos de encapsulamiento')
    print(e1._nombre)
    e1._nombre = 'sara'
    print(e1._nombre)
    print(e1._apellido)
    e1._apellido = 'saguay'
    print(e1._apellido)
    print(e1._cedula)
    e1._cedula = '093547289'
    print(e1._cedula)
    print(e1._semestre)
    e1._semestre = 'noveno'
    print(e1._semestre)
    print(e1._materias)
    e1._materias ='fisica'
    print(e1._materias)
