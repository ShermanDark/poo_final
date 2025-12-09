# main.py
"""
Cargar la interfaz .ui y levantar la aplicación.
"""

import sys
from PyQt5 import QtWidgets, uic
from gestor_datos import GestorDatos


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        # Cargar interfaz creada en QtDesigner
        uic.loadUi("ui/mainwindow.ui", self)

        # Crear el gestor de datos
        self.gestor = GestorDatos()

        # TODO: aquí conectaremos botones, tablas y lógica


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
