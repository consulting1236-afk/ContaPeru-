import sqlite3
from config import DATABASE_PATH


class DestinoRepository:

    def __init__(self):
        self.conn = sqlite3.connect(DATABASE_PATH)

    def listar(self, cuenta):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT
                id,
                cuenta_destino,
                centro_costo,
                porcentaje
            FROM destinos
            WHERE cuenta_codigo=?
            ORDER BY orden
        """, (cuenta,))

        return cursor.fetchall()

    def guardar(
        self,
        cuenta,
        destino,
        centro,
        porcentaje
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            INSERT INTO destinos(

                cuenta_codigo,
                cuenta_destino,
                centro_costo,
                porcentaje

            )

            VALUES(?,?,?,?)

        """,(

            cuenta,
            destino,
            centro,
            porcentaje

        ))

        self.conn.commit()

    def eliminar(self,id):

        cursor=self.conn.cursor()

        cursor.execute("""
            DELETE
            FROM destinos
            WHERE id=?
        """,(id,))

        self.conn.commit()