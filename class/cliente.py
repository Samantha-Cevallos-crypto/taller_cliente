class Cliente:
    def __init__(self, nombre: str, apellido: str, email: str, vip: bool,
                 direccion: str, telefono: str, celular: str, edad: int, cedula: str):
        self._nombre    = nombre
        self._apellido  = apellido
        self._email     = email
        self._vip       = vip
        self._direccion = direccion
        self._telefono  = telefono
        self._celular   = celular
        self.edad       = edad    # usa el setter para validar
        self.cedula     = cedula  # usa el setter para validar

    # ── nombre ─────────────────────────────────────────────────
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str):
        self._nombre = valor

    # ── apellido ───────────────────────────────────────────────
    @property
    def apellido(self):
        return self._apellido

    @apellido.setter
    def apellido(self, valor: str):
        self._apellido = valor

    # ── email ──────────────────────────────────────────────────
    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor: str):
        self._email = valor

    # ── vip ────────────────────────────────────────────────────
    @property
    def vip(self):
        return self._vip

    @vip.setter
    def vip(self, valor: bool):
        self._vip = valor

    # ── direccion ──────────────────────────────────────────────
    @property
    def direccion(self):
        return self._direccion

    @direccion.setter
    def direccion(self, valor: str):
        self._direccion = valor

    # ── telefono ───────────────────────────────────────────────
    @property
    def telefono(self):
        return self._telefono

    @telefono.setter
    def telefono(self, valor: str):
        self._telefono = valor

    # ── celular ────────────────────────────────────────────────
    @property
    def celular(self):
        return self._celular

    @celular.setter
    def celular(self, valor: str):
        self._celular = valor

    # ── edad (validación: mayor de 18 años) ────────────────────
    @property
    def edad(self):
        return self._edad

    @edad.setter
    def edad(self, valor: int):
        if valor < 18:
            raise ValueError(f"❌ Edad inválida ({valor}): el cliente debe ser mayor de 18 años.")
        self._edad = valor

    # ── cedula (validación: exactamente 10 dígitos) ────────────
    @property
    def cedula(self):
        return self._cedula

    @cedula.setter
    def cedula(self, valor: str):
        if not valor.isdigit() or len(valor) != 10:
            raise ValueError(f"❌ Cédula inválida ('{valor}'): debe contener exactamente 10 dígitos.")
        self._cedula = valor

    # ── Representación ─────────────────────────────────────────
    def __str__(self):
        return str(self.__dict__)

    def __repr__(self):
        return (f"Cliente(nombre='{self._nombre}', apellido='{self._apellido}', "
                f"email='{self._email}', vip={self._vip}, direccion='{self._direccion}', "
                f"telefono='{self._telefono}', celular='{self._celular}', "
                f"edad={self._edad}, cedula='{self._cedula}')")


# ── Ejemplo de uso ──────────────────────────────────────────────
if __name__ == "__main__":

    # ✅ Cliente válido
    cliente = Cliente(
        nombre    = "Juan",
        apellido  = "Pérez",
        email     = "juan.perez@email.com",
        vip       = True,
        direccion = "Av. Siempre Viva 123",
        telefono  = "042-123456",
        celular   = "0991234567",
        edad      = 25,
        cedula    = "0912345678"
    )
    print(cliente)

    # Modificación con setters
    cliente.vip   = False
    cliente.email = "nuevo@email.com"
    print(cliente.email)   # nuevo@email.com
    print(cliente.vip)     # False

    # ❌ Edad inválida
    try:
        cliente.edad = 15
    except ValueError as e:
        print(e)

    # ❌ Cédula inválida
    try:
        cliente.cedula = "12345"
    except ValueError as e:
        print(e)

    # ❌ Cédula con letras
    try:
        cliente.cedula = "12345ABC90"
    except ValueError as e:
        print(e)

