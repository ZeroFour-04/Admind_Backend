import uuid

class Conjunto:
    def __init__(self, id_conjunto, nombre, direccion, ciudad, departamento, tipo):
        self.id_conjunto = id_conjunto
        self.nombre = nombre
        self.direccion = direccion
        self.ciudad = ciudad
        self.departamento = departamento
        self.tipo = tipo


class Persona:
    
    def __init__(self, tipo_documento, numero_documento, nombre, correo, asignaciones=None):
        self.tipo_documento = tipo_documento
        self.numero_documento = numero_documento.strip().replace(".", "").lstrip("0")
        self.nombre = nombre
        self.correo = correo
        self.asignaciones = asignaciones if asignaciones is not None else []

        self.id_persona = uuid.uuid4()

class Asignacion:
    roles_permitidos = ["residente", "administrador", "vigilancia"]
    def __init__(self,persona,conjunto,rol):
        if rol not in self.roles_permitidos:
            raise ValueError
        self.persona = persona
        self.conjunto = conjunto
        self.rol = rol

        self.persona.asignaciones.append(self)
      