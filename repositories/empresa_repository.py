import sqlite3
from config import DATABASE_PATH


class EmpresaRepository:

    def conectar(self):
        return sqlite3.connect(DATABASE_PATH)

    def listar(self):

        conexion = self.conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT
                id,
                ruc,
                razon_social,
                moneda,
                estado
            FROM empresas
            ORDER BY razon_social
        """)

        datos = cursor.fetchall()

        conexion.close()

        return datos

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
            regimen):

        conexion = self.conectar()

        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO empresas(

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

            VALUES(?,?,?,?,?,?,?,?,?,?,?)

        """, (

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

        ))

        conexion.commit()

        conexion.close()