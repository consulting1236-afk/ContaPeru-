from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QListWidget,
    QLabel,
    QStackedWidget,
    QStatusBar,
)

from PyQt6.QtCore import Qt

from gui.catalogo import CatalogoWidget

from gui.empresas import EmpresasWidget

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("ContaPerú ERP v0.1")
        self.resize(1400, 800)

        self.crear_interfaz()

    def crear_interfaz(self):

        # Widget principal
        contenedor = QWidget()
        self.setCentralWidget(contenedor)

        layout_principal = QHBoxLayout(contenedor)

        # ==========================
        # MENÚ LATERAL
        # ==========================

        self.menu = QListWidget()
        self.menu.setFixedWidth(220)

        self.menu.addItems([
            "Dashboard",
            "Empresas",
            "Plan de Cuentas",
            "Libro Diario",
            "Compras",
            "Ventas",
            "Reportes",
            "Configuración"
        ])

        layout_principal.addWidget(self.menu)

        # ==========================
        # ÁREA CENTRAL
        # ==========================

        self.paginas = QStackedWidget()

        # Dashboard
        dashboard = QWidget()

        layout_dashboard = QVBoxLayout()

        titulo = QLabel("Bienvenido a ContaPerú ERP")
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        titulo.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        layout_dashboard.addStretch()
        layout_dashboard.addWidget(titulo)
        layout_dashboard.addStretch()

        dashboard.setLayout(layout_dashboard)

        # Crear páginas
        self.empresas = EmpresasWidget()
        self.catalogo = CatalogoWidget()

        # Agregar páginas al QStackedWidget
        self.paginas.addWidget(dashboard)       # Índice 0
        self.paginas.addWidget(self.empresas)   # Índice 1
        self.paginas.addWidget(self.catalogo)   # Índice 2

        layout_principal.addWidget(self.paginas)

        # ==========================
        # EVENTOS
        # ==========================

        self.menu.currentRowChanged.connect(self.cambiar_pagina)

        # ==========================
        # BARRA DE ESTADO
        # ==========================

        barra = QStatusBar()
        barra.showMessage("Base de datos conectada correctamente")
        self.setStatusBar(barra)

    def cambiar_pagina(self, indice):

        self.paginas.setCurrentIndex(indice)