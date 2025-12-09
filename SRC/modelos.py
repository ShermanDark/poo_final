# modelos.py
"""
Clases del sistema académico.
"""

class Estudiante:
    """Representa a un estudiante con su información básica."""

    def __init__(self, codigo, nombres, apellidos):
        self.codigo = codigo
        self.nombres = nombres
        self.apellidos = apellidos

    def to_dict(self):
        """Convierte a diccionario para guardar en archivo."""
        return {
            "codigo": self.codigo,
            "nombres": self.nombres,
            "apellidos": self.apellidos
        }

    @staticmethod
    def from_dict(data):
        """Reconstruye un estudiante desde diccionario."""
        return Estudiante(
            data["codigo"],
            data["nombres"],
            data["apellidos"]
        )


class Curso:
    """Representa un curso académico."""

    def __init__(self, codigo, nombre, ciclo):
        self.codigo = codigo
        self.nombre = nombre
        self.ciclo = ciclo

    def to_dict(self):
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "ciclo": self.ciclo
        }

    @staticmethod
    def from_dict(data):
        return Curso(
            data["codigo"],
            data["nombre"],
            data["ciclo"]
        )


class Calificacion:
    """Representa una calificación (nota) de un estudiante en un curso."""

    def __init__(self, codigo_estudiante, codigo_curso, evaluacion, nota):
        self.codigo_estudiante = codigo_estudiante
        self.codigo_curso = codigo_curso
        self.evaluacion = evaluacion
        self.nota = nota

    def to_dict(self):
        return {
            "codigo_estudiante": self.codigo_estudiante,
            "codigo_curso": self.codigo_curso,
            "evaluacion": self.evaluacion,
            "nota": self.nota
        }

    @staticmethod
    def from_dict(data):
        return Calificacion(
            data["codigo_estudiante"],
            data["codigo_curso"],
            data["evaluacion"],
            float(data["nota"])
        )


class Asistencia:
    """Representa la asistencia de un estudiante en una fecha."""

    def __init__(self, codigo_estudiante, codigo_curso, fecha, estado):
        self.codigo_estudiante = codigo_estudiante
        self.codigo_curso = codigo_curso
        self.fecha = fecha
        self.estado = estado

    def to_dict(self):
        return {
            "codigo_estudiante": self.codigo_estudiante,
            "codigo_curso": self.codigo_curso,
            "fecha": self.fecha,
            "estado": self.estado
        }

    @staticmethod
    def from_dict(data):
        return Asistencia(
            data["codigo_estudiante"],
            data["codigo_curso"],
            data["fecha"],
            data["estado"]
        )
