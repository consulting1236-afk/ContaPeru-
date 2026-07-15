from repositories.empresa_repository import EmpresaRepository


class EmpresaService:

    def __init__(self):
        self.repo = EmpresaRepository()

    def listar(self):
        return self.repo.listar()

    def guardar(
        self,
        ruc,
        razon_social,
        nombre_comercial,
        direccion,
        distrito,
        provincia,
        departamento,
        telefono,
        correo,
        moneda,
        regimen
    ):

        if not ruc:
            raise Exception("Ingrese el RUC")

        if len(ruc) != 11:
            raise Exception("El RUC debe tener 11 dígitos")

        if not razon_social:
            raise Exception("Ingrese la Razón Social")

        self.repo.guardar(
            ruc,
            razon_social,
            nombre_comercial,
            direccion,
            distrito,
            provincia,
            departamento,
            telefono,
            correo,
            moneda,
            regimen
        )