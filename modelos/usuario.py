class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        # Encapsulo el ID del usuario para mantener la integridad del registro.
        self.__id_usuario = id_usuario 
        # Utilizo una lista para los libros prestados porque me permite
        # gestionar una secuencia dinámica de elementos que el usuario recibe.
        self.libros_prestados = []

    @property
    def id_usuario(self):
        return self.__id_usuario

    def __str__(self):
        return f"Usuario: {self.nombre} (ID: {self.id_usuario})"