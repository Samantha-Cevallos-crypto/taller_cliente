class FiguraGeometrica:
    def __init__(self, ancho: float, alto: float):
        self._ancho = ancho
        self._alto = alto

    # ── ancho ──────────────────────────────────────────────────
    @property
    def ancho(self):
        return self._ancho

    @ancho.setter
    def ancho(self, valor: float):
        self._ancho = valor

    # ── alto ───────────────────────────────────────────────────
    @property
    def alto(self):
        return self._alto

    @alto.setter
    def alto(self, valor: float):
        self._alto = valor

    # ── Representación ─────────────────────────────────────────
    def __str__(self):
        return str(self.__dict__)

    def __repr__(self):
        return f"FiguraGeometrica(ancho={self._ancho}, alto={self._alto})"


# ── Ejemplo de uso ──────────────────────────────────────────────
if __name__ == "__main__":
    figura = FiguraGeometrica(10.0, 5.0)

    # Lectura con @property
    print(figura.ancho)   # 10.0
    print(figura.alto)    # 5.0

    # Escritura con @setter
    figura.ancho = 20.0
    figura.alto  = 8.0
    print(figura)
    figura.ancho = 10.05
    figura.alto = 15.05
    print(figura)