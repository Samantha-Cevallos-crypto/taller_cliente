class Carro:
    def __init__(self, marca: str, modelo: str, color: str, anio: int, placa: str):
        self._marca = marca
        self._modelo = modelo
        self._color = color
        self._anio = anio
        self._placa = placa

    # ── marca ──────────────────────────────────────────────────
    @property
    def marca(self):
        return self._marca

    @marca.setter
    def marca(self, valor: str):
        self._marca = valor

    # ── modelo ─────────────────────────────────────────────────
    @property
    def modelo(self):
        return self._modelo

    @modelo.setter
    def modelo(self, valor: str):
        self._modelo = valor

    # ── color ──────────────────────────────────────────────────
    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, valor: str):
        self._color = valor

    # ── anio ───────────────────────────────────────────────────
    @property
    def anio(self):
        return self._anio

    @anio.setter
    def anio(self, valor: int):
        self._anio = valor

    # ── placa ──────────────────────────────────────────────────
    @property
    def placa(self):
        return self._placa

    @placa.setter
    def placa(self, valor: str):
        self._placa = valor

    # ── Representación ─────────────────────────────────────────
    def __str__(self):
        return str(self.__dict__)

    def __repr__(self):
        return (f"Carro(marca='{self._marca}', modelo='{self._modelo}', "
                f"color='{self._color}', anio={self._anio}, placa='{self._placa}')")


# ── Ejemplo de uso ──────────────────────────────────────────────
if __name__ == "__main__":
    mi_carro = Carro("Toyota", "Corolla", "Rojo", 2023, "ABC-1234")
    print(mi_carro.marca)
    print(mi_carro.anio)
    print(mi_carro)
    mi_carro.__marca = ("chevrolet")
    print(mi_carro)
    mi_carro._marca = "chevrolet"
    print(mi_carro)