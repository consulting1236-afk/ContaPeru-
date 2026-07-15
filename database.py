import sqlite3
from config import DATABASE_PATH


class DatabaseManager:

    def __init__(self):
        self.connection = sqlite3.connect(DATABASE_PATH)
        self.connection.execute("PRAGMA foreign_keys = ON")

    def create_tables(self):

        cursor = self.connection.cursor()

        # ==========================
        # EMPRESAS
        # ==========================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS empresas(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            ruc TEXT UNIQUE,
            razon_social TEXT,
            nombre_comercial TEXT,
            direccion TEXT,
            distrito TEXT,
            provincia TEXT,
            departamento TEXT,
            telefono TEXT,
            correo TEXT,
            moneda TEXT,
            regimen TEXT,
            estado INTEGER DEFAULT 1

        )
        """)

        # ==========================
        # EJERCICIOS
        # ==========================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS ejercicios(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            empresa_id INTEGER,
            anio INTEGER,
            estado INTEGER DEFAULT 1,

            FOREIGN KEY(empresa_id)
            REFERENCES empresas(id)

        )
        """)

        # ==========================
        # PLAN CONTABLE
        # ==========================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS cuentas(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            codigo TEXT UNIQUE NOT NULL,

            descripcion TEXT NOT NULL,

            divisionaria TEXT,

            cc1 TEXT,
            porcentaje1 REAL,

            cc2 TEXT,
            porcentaje2 REAL,

            cc3 TEXT,
            porcentaje3 REAL,

            destino_haber TEXT,

            estado INTEGER DEFAULT 1

        )
        """)

        self.connection.commit()

    def close(self):
        self.connection.close()