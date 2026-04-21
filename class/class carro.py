class Carro:
    def __init__(self, marca: str, modelo: str, color: str, anio: int, placa: str):
        self.__marca = marca
        self.__modelo = modelo
        self.__color = color
        self.__anio = anio
        self.__placa = placa

    # ── Getters ────────────────────────────────────────────────
    @property
    def marca(self):
        return self.__marca

    @property
    def modelo(self):
        return self.__modelo

    @property
    def color(self):
        return self.__color

    @property
    def anio(self):
        return self.__anio

    @property
    def placa(self):
        return self.__placa

    # ── Setters ────────────────────────────────────────────────
    @marca.setter
    def marca(self, valor: str):
        self.__marca = valor

    @modelo.setter
    def modelo(self, valor: str):
        self.__modelo = valor

    @color.setter
    def color(self, valor: str):
        self.__color = valor

    @anio.setter
    def anio(self, valor: int):
        self.__anio = valor

    @placa.setter
    def placa(self, valor: str):
        self.__placa = valor

    def __str__(self):
        return str(self.__dict__)
    def __repr__(self):
        return (f"Carro(marca='{self.marca}', modelo='{self.modelo}', "
                f"color='{self.color}', anio={self.anio}, placa='{self.placa}')")



if __name__ == "__main__":
    mi_carro = Carro("Toyota", "Corolla", "Rojo", 2023, "ABC-1234")
    print(mi_carro)
