from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QFormLayout,
    QLineEdit,
    QComboBox,
    QMessageBox
)

from services.empresa_service import EmpresaService


class EmpresasWidget(QWidget):

    def __init__(self):
        super().__init__()

        self.service = EmpresaService()

        self.inicializar_ui()

        self.cargar_empresas()

    def inicializar_ui(self):

        layout = QVBoxLayout(self)

        titulo = QLabel("EMPRESAS")
        titulo.setStyleSheet("""
            font-size:22px;
            font-weight:bold;
        """)

        layout.addWidget(titulo)

        formulario = QFormLayout()

        self.txt_ruc = QLineEdit()
        self.txt_razon = QLineEdit()
        self.txt_comercial = QLineEdit()
        self.txt_direccion = QLineEdit()
        self.txt_distrito = QLineEdit()
        self.txt_provincia = QLineEdit()
        self.txt_departamento = QLineEdit()
        self.txt_telefono = QLineEdit()
        self.txt_correo = QLineEdit()

        self.cbo_moneda = QComboBox()
        self.cbo_moneda.addItems(["PEN", "USD"])

        self.cbo_regimen = QComboBox()
        self.cbo_regimen.addItems([
            "GENERAL",
            "MYPE",
            "RER",
            "RUS"
        ])

        formulario.addRow("RUC", self.txt_ruc)
        formulario.addRow("Razón Social", self.txt_razon)
        formulario.addRow("Nombre Comercial", self.txt_comercial)
        formulario.addRow("Dirección", self.txt_direccion)
        formulario.addRow("Distrito", self.txt_distrito)
        formulario.addRow("Provincia", self.txt_provincia)
        formulario.addRow("Departamento", self.txt_departamento)
        formulario.addRow("Teléfono", self.txt_telefono)
        formulario.addRow("Correo", self.txt_correo)
        formulario.addRow("Moneda", self.cbo_moneda)
        formulario.addRow("Régimen", self.cbo_regimen)

        layout.addLayout(formulario)

        botones = QHBoxLayout()

        self.btn_guardar = QPushButton("Guardar")
        self.btn_nuevo = QPushButton("Nuevo")

        botones.addWidget(self.btn_guardar)
        botones.addWidget(self.btn_nuevo)
        botones.addStretch()

        layout.addLayout(botones)

        self.tabla = QTableWidget()

        self.tabla.setColumnCount(4)

        self.tabla.setHorizontalHeaderLabels([
            "RUC",
            "Razón Social",
            "Moneda",
            "Estado"
        ])

        self.tabla.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        layout.addWidget(self.tabla)

        self.btn_guardar.clicked.connect(self.guardar_empresa)
        self.btn_nuevo.clicked.connect(self.limpiar)

    def limpiar(self):

        self.txt_ruc.clear()
        self.txt_razon.clear()
        self.txt_comercial.clear()
        self.txt_direccion.clear()
        self.txt_distrito.clear()
        self.txt_provincia.clear()
        self.txt_departamento.clear()
        self.txt_telefono.clear()
        self.txt_correo.clear()

        self.cbo_moneda.setCurrentIndex(0)
        self.cbo_regimen.setCurrentIndex(0)

        self.txt_ruc.setFocus()

    def cargar_empresas(self):

        datos = self.service.listar()

        self.tabla.setRowCount(len(datos))

        for fila, empresa in enumerate(datos):

            estado = "ACTIVA"

            if empresa[4] == 0:
                estado = "INACTIVA"

            self.tabla.setItem(fila, 0, QTableWidgetItem(empresa[1]))
            self.tabla.setItem(fila, 1, QTableWidgetItem(empresa[2]))
            self.tabla.setItem(fila, 2, QTableWidgetItem(empresa[3]))
            self.tabla.setItem(fila, 3, QTableWidgetItem(estado))

    def guardar_empresa(self):

        try:

            self.service.guardar(

                self.txt_ruc.text(),

                self.txt_razon.text(),

                self.txt_comercial.text(),

                self.txt_direccion.text(),

                self.txt_distrito.text(),

                self.txt_provincia.text(),

                self.txt_departamento.text(),

                self.txt_telefono.text(),

                self.txt_correo.text(),

                self.cbo_moneda.currentText(),

                self.cbo_regimen.currentText()

            )

            QMessageBox.information(
                self,
                "ContaPerú ERP",
                "Empresa registrada correctamente."
            )

            self.cargar_empresas()

            self.limpiar()

        except Exception as e:

            QMessageBox.warning(
                self,
                "Error",
                str(e)
            )