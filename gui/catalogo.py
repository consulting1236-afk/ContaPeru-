from openpyxl import load_workbook

from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLineEdit,
    QLabel,
    QTreeWidget,
    QTreeWidgetItem,
    QMessageBox,
    QFileDialog
)

from services.cuenta_service import CuentaService


class CatalogoWidget(QWidget):

    def __init__(self):

        super().__init__()

        self.service = CuentaService()
        self.codigo_original = None

        self.crear_interfaz()

        self.cargar()

    def crear_interfaz(self):

        layout = QVBoxLayout(self)

        titulo = QLabel("PLAN CONTABLE")
        titulo.setStyleSheet("""
            font-size:22px;
            font-weight:bold;
        """)

        layout.addWidget(titulo)

        barra = QHBoxLayout()

        self.txt_codigo = QLineEdit()
        self.txt_codigo.setPlaceholderText("Código")

        self.txt_descripcion = QLineEdit()
        self.txt_buscar = QLineEdit()
        self.txt_buscar.setPlaceholderText("Buscar por código o descripción...")
        from PyQt6.QtWidgets import QGridLayout, QCheckBox

        self.btn_guardar = QPushButton("Guardar")
        self.btn_importar = QPushButton("Importar Excel")

        barra.addWidget(self.txt_codigo)
        barra.addWidget(self.txt_descripcion)
        barra.addWidget(self.btn_guardar)
        barra.addWidget(self.btn_importar)

        layout.addLayout(barra)

        layout.addWidget(self.txt_buscar)

        self.tree = QTreeWidget()
        self.tree.itemDoubleClicked.connect(self.editar)
        self.tree.setColumnCount(2)
        self.tree.setHeaderLabels([
            "Código",
            "Descripción"
        ])

        layout.addWidget(self.tree)

        self.btn_guardar.clicked.connect(self.guardar)
        self.btn_importar.clicked.connect(self.importar_excel)
        self.txt_buscar.textChanged.connect(self.buscar)

    def cargar(self):

        self.tree.clear()

        cuentas = self.service.obtener_cuentas()

        for codigo, descripcion in cuentas:

            item = QTreeWidgetItem()

            item.setText(0, str(codigo))
            item.setText(1, str(descripcion))

            self.tree.addTopLevelItem(item)

    def guardar(self):

        codigo = self.txt_codigo.text().strip()
        descripcion = self.txt_descripcion.text().strip()

        if codigo == "":
            QMessageBox.warning(
                self,
                "Error",
                "Ingrese el código."
            )
            return

        if descripcion == "":
            QMessageBox.warning(
                self,
                "Error",
                "Ingrese la descripción."
            )
            return

        try:

            if self.codigo_original is None:

                self.service.guardar_cuenta(
                    codigo,
                    descripcion
               )

            else:

                self.service.actualizar_cuenta(
                    self.codigo_original,
                    codigo,
                    descripcion
                )

                self.codigo_original = None

            self.txt_codigo.clear()
            self.txt_descripcion.clear()

            self.cargar()

            QMessageBox.information(
                self,
                "ContaPerú ERP",
                "Cuenta registrada correctamente."
            )

        except Exception as e:

            QMessageBox.warning(
                self,
                "Error",
                str(e)
            )

    def importar_excel(self):

        archivo, _ = QFileDialog.getOpenFileName(
            self,
            "Seleccionar Excel",
            "",
            "Excel (*.xlsx)"
        )

        if not archivo:
            return

        libro = load_workbook(archivo)

        hoja = libro.active

        contador = 0

        for fila in hoja.iter_rows(min_row=2, values_only=True):

            self.service.guardar_cuenta(

                codigo=str(fila[0]),

                descripcion=str(fila[1]),

                divisionaria=str(fila[2]),

                cc1=fila[3],
                porcentaje1=fila[4],

                cc2=fila[5],
                porcentaje2=fila[6],

                cc3=fila[7],
                porcentaje3=fila[8],

                destino_haber=fila[9]

            )

            contador += 1

        self.cargar()

        QMessageBox.information(
            self,
            "ContaPerú ERP",
            f"Se importaron {contador} cuentas."
        )

    def buscar(self):

        texto = self.txt_buscar.text().strip().lower()

        self.tree.clear()

        cuentas = self.service.obtener_cuentas()

        for codigo, descripcion in cuentas:

            codigo = str(codigo)
            descripcion = str(descripcion)

            if texto in codigo.lower() or texto in descripcion.lower():

                item = QTreeWidgetItem()

                item.setText(0, codigo)
                item.setText(1, descripcion)

                self.tree.addTopLevelItem(item)  

    def editar(self, item):

        codigo = item.text(0)

        datos = self.service.obtener_por_codigo(codigo)

        if not datos:
            return

        self.codigo_original = datos["codigo"]

        self.txt_codigo.setText(datos["codigo"])
        self.txt_descripcion.setText(datos["descripcion"])

        # Estos campos los utilizaremos en la siguiente versión
        # cuando agreguemos el panel profesional.

        self.destino_haber = datos["destino_haber"]
        self.divisionaria = datos["divisionaria"]

        self.cc1 = datos["cc1"]
        self.porcentaje1 = datos["porcentaje1"]

        self.cc2 = datos["cc2"]
        self.porcentaje2 = datos["porcentaje2"]

        self.cc3 = datos["cc3"]
        self.porcentaje3 = datos["porcentaje3"]             