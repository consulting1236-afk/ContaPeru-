import sys

from PyQt6.QtWidgets import QApplication

from database import DatabaseManager
from gui.main_window import MainWindow


def main():

    db = DatabaseManager()

    db.create_tables()

    app = QApplication(sys.argv)

    ventana = MainWindow()

    ventana.show()

    resultado = app.exec()

    db.close()

    sys.exit(resultado)


if __name__ == "__main__":
    main()