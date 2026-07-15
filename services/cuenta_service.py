import sqlite3
from config import DATABASE_PATH


class CuentaService:

    def __init__(self):
        self.conn = sqlite3.connect(DATABASE_PATH)
        self.conn.row_factory = sqlite3.Row

    def obtener_cuentas(self):

        cursor = self.conn.cursor()

        cursor.execute("""

            SELECT

                codigo,
                descripcion,
                destino_haber

            FROM cuentas

            ORDER BY codigo

        """)

        return cursor.fetchall()

    def obtener_por_codigo(self, codigo):

        cursor = self.conn.cursor()

        cursor.execute("""

            SELECT *

            FROM cuentas

            WHERE codigo=?

        """,(codigo,))

        return cursor.fetchone()

    def guardar_cuenta(

        self,

        codigo,
        descripcion,
        divisionaria="No",
        cc1="",
        porcentaje1=0,
        cc2="",
        porcentaje2=0,
        cc3="",
        porcentaje3=0,
        destino_haber=""

    ):

        cursor=self.conn.cursor()

        cursor.execute("""

        INSERT INTO cuentas(

            codigo,
            descripcion,
            divisionaria,
            cc1,
            porcentaje1,
            cc2,
            porcentaje2,
            cc3,
            porcentaje3,
            destino_haber

        )

        VALUES(?,?,?,?,?,?,?,?,?,?)

        """,(

            codigo,
            descripcion,
            divisionaria,
            cc1,
            porcentaje1,
            cc2,
            porcentaje2,
            cc3,
            porcentaje3,
            destino_haber

        ))

        self.conn.commit()

    def actualizar_cuenta(

        self,

        codigo_original,
        codigo,
        descripcion,
        divisionaria,
        cc1,
        porcentaje1,
        cc2,
        porcentaje2,
        cc3,
        porcentaje3,
        destino_haber

    ):

        cursor=self.conn.cursor()

        cursor.execute("""

        UPDATE cuentas

        SET

            codigo=?,
            descripcion=?,
            divisionaria=?,
            cc1=?,
            porcentaje1=?,
            cc2=?,
            porcentaje2=?,
            cc3=?,
            porcentaje3=?,
            destino_haber=?

        WHERE codigo=?

        """,(

            codigo,
            descripcion,
            divisionaria,
            cc1,
            porcentaje1,
            cc2,
            porcentaje2,
            cc3,
            porcentaje3,
            destino_haber,
            codigo_original

        ))

        self.conn.commit()

    def eliminar(self,codigo):

        cursor=self.conn.cursor()

        cursor.execute("""

            DELETE FROM cuentas

            WHERE codigo=?

        """,(codigo,))

        self.conn.commit()

    def buscar(self,texto):

        cursor=self.conn.cursor()

        cursor.execute("""

            SELECT

                codigo,
                descripcion,
                destino_haber

            FROM cuentas

            WHERE

                codigo LIKE ?

                OR descripcion LIKE ?

            ORDER BY codigo

        """,(

            f"%{texto}%",
            f"%{texto}%"

        ))

        return cursor.fetchall()

    def obtener_subcuentas(self,codigo_padre):

        cursor=self.conn.cursor()

        cursor.execute("""

            SELECT codigo

            FROM cuentas

            WHERE codigo LIKE ?

            ORDER BY codigo

        """,(f"{codigo_padre}%",))

        return cursor.fetchall()