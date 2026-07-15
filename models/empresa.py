from dataclasses import dataclass


@dataclass
class Empresa:

    id: int | None = None

    ruc: str = ""

    razon_social: str = ""

    nombre_comercial: str = ""

    direccion: str = ""

    distrito: str = ""

    provincia: str = ""

    departamento: str = ""

    telefono: str = ""

    correo: str = ""

    moneda: str = "PEN"

    regimen: str = ""

    estado: int = 1