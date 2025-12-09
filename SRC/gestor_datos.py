# gestor_datos.py
"""
Módulo para gestionar los datos del sistema:
- Lectura y escritura de archivos
- Manejo de excepciones
- Búsqueda y reemplazo en archivos
"""

import os
import csv
import re
from modelos import Estudiante, Curso, Calificacion, Asistencia


class GestorDatos:
    """Gestiona estudiantes, cursos, calificaciones y asistencias."""

    def __init__(self):
        self.data_path = "data/"
        self.estudiantes = []
        self.cursos = []
        self.calificaciones = []
        self.asistencias = []

        self._asegurar_archivos()
        self.cargar_datos()

    # ---------------------------------------------------------
    # Asegurar que los archivos existen
    # ---------------------------------------------------------
    def _asegurar_archivos(self):
        archivos = [
            "estudiantes.txt",
            "cursos.txt",
            "calificaciones.txt",
            "asistencias.txt"
        ]

        for archivo in archivos:
            ruta = os.path.join(self.data_path, archivo)
            if not os.path.exists(ruta):
                with open(ruta, "w") as f:
                    pass  # Crear archivo vacío

    # ---------------------------------------------------------
    # Cargar todos los datos
    # ---------------------------------------------------------
    def cargar_datos(self):
        self.estudiantes = self._cargar_estudiantes()
        self.cursos = self._cargar_cursos()
        self.calificaciones = self._cargar_calificaciones()
        self.asistencias = self._cargar_asistencias()

    # ---------------------------------------------------------
    # Estudiantes
    # ---------------------------------------------------------
    def _cargar_estudiantes(self):
        lista = []
        ruta = self.data_path + "estudiantes.txt"

        try:
            with open(ruta, "r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f, delimiter=";")
                for fila in reader:
                    if len(fila) == 3:
                        lista.append(Estudiante(fila[0], fila[1], fila[2]))
        except FileNotFoundError:
            pass

        return lista

    def guardar_estudiantes(self):
        ruta = self.data_path + "estudiantes.txt"
        with open(ruta, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=";")
            for est in self.estudiantes:
                writer.writerow([est.codigo, est.nombres, est.apellidos])

    # ---------------------------------------------------------
    # Cursos
    # ---------------------------------------------------------
    def _cargar_cursos(self):
        lista = []
        ruta = self.data_path + "cursos.txt"

        try:
            with open(ruta, "r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f, delimiter=";")
                for fila in reader:
                    if len(fila) == 3:
                        lista.append(Curso(fila[0], fila[1], fila[2]))
        except FileNotFoundError:
            pass

        return lista

    def guardar_cursos(self):
        ruta = self.data_path + "cursos.txt"
        with open(ruta, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=";")
            for curso in self.cursos:
                writer.writerow([curso.codigo, curso.nombre, curso.ciclo])

    # ---------------------------------------------------------
    # Calificaciones
    # ---------------------------------------------------------
    def _cargar_calificaciones(self):
        lista = []
        ruta = self.data_path + "calificaciones.txt"

        try:
            with open(ruta, "r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f, delimiter=";")
                for fila in reader:
                    if len(fila) == 4:
                        lista.append(
                            Calificacion(fila[0], fila[1], fila[2], float(fila[3]))
                        )
        except FileNotFoundError:
            pass

        return lista

    def guardar_calificaciones(self):
        ruta = self.data_path + "calificaciones.txt"
        with open(ruta, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=";")
            for cal in self.calificaciones:
                writer.writerow([
                    cal.codigo_estudiante,
                    cal.codigo_curso,
                    cal.evaluacion,
                    cal.nota
                ])

    # ---------------------------------------------------------
    # Asistencias
    # ---------------------------------------------------------
    def _cargar_asistencias(self):
        lista = []
        ruta = self.data_path + "asistencias.txt"

        try:
            with open(ruta, "r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f, delimiter=";")
                for fila in reader:
                    if len(fila) == 4:
                        lista.append(
                            Asistencia(fila[0], fila[1], fila[2], fila[3])
                        )
        except FileNotFoundError:
            pass

        return lista

    def guardar_asistencias(self):
        ruta = self.data_path + "asistencias.txt"
        with open(ruta, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=";")
            for asis in self.asistencias:
                writer.writerow([
                    asis.codigo_estudiante,
                    asis.codigo_curso,
                    asis.fecha,
                    asis.estado
                ])

    # ---------------------------------------------------------
    # Buscar y reemplazar texto en archivos
    # ---------------------------------------------------------
    def buscar_y_reemplazar(self, archivo, texto_buscar, texto_nuevo):
        """Reemplaza texto usando expresiones regulares."""
        ruta = self.data_path + archivo

        try:
            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()

            nuevo_contenido = re.sub(texto_buscar, texto_nuevo, contenido)

            with open(ruta, "w", encoding="utf-8") as f:
                f.write(nuevo_contenido)

        except FileNotFoundError:
            print("El archivo no existe.")
        except Exception as e:
            print("Error inesperado:", e)
