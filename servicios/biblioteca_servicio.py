class BibliotecaServicio:
    def __init__(self):
        # Opté por un diccionario para los libros porque el ISBN es una clave
        # única perfecta para obtener datos rápidamente sin recorrer toda la lista.
        self.libros_disponibles = {}
        # Para los IDs de usuario uso un conjunto (set) porque Python se encarga
        # automáticamente de que no existan duplicados, mejorando el rendimiento.
        self.usuarios_ids = set()
        # Este diccionario vincula el ID (clave) con el objeto Usuario (valor).
        self.usuarios_registrados = {}

    def añadir_libro(self, libro):
        if libro.isbn not in self.libros_disponibles:
            self.libros_disponibles[libro.isbn] = libro
            print(f"Éxito: Libro '{libro.info[0]}' registrado.")
        else:
            print("Aviso: El libro ya se encuentra en el sistema.")

    def quitar_libro(self, isbn):
        # Implementé esta función para eliminar libros del inventario disponible.
        if isbn in self.libros_disponibles:
            eliminado = self.libros_disponibles.pop(isbn)
            print(f"Éxito: Libro '{eliminado.info[0]}' eliminado del sistema.")
        else:
            print("Error: No se encontró el libro o está actualmente prestado.")

    def registrar_usuario(self, usuario):
        if usuario.id_usuario not in self.usuarios_ids:
            self.usuarios_ids.add(usuario.id_usuario)
            self.usuarios_registrados[usuario.id_usuario] = usuario
            print(f"Éxito: Usuario '{usuario.nombre}' registrado.")
        else:
            print("Error: El ID de usuario ya está registrado.")

    def dar_de_baja_usuario(self, id_usuario):
        # Antes de borrar, verifico que el usuario exista y no deba libros.
        if id_usuario in self.usuarios_ids:
            usuario = self.usuarios_registrados[id_usuario]
            if not usuario.libros_prestados:
                self.usuarios_ids.remove(id_usuario)
                del self.usuarios_registrados[id_usuario]
                print(f"Éxito: Usuario {id_usuario} dado de baja.")
            else:
                print("Error: El usuario tiene libros pendientes de devolución.")
        else:
            print("Error: Usuario no encontrado.")

    def prestar_libro(self, isbn, id_usuario):
        if isbn in self.libros_disponibles and id_usuario in self.usuarios_ids:
            libro = self.libros_disponibles.pop(isbn)
            self.usuarios_registrados[id_usuario].libros_prestados.append(libro)
            print(f"Éxito: Libro prestado a {self.usuarios_registrados[id_usuario].nombre}.")
        else:
            print("Error: No disponible para préstamo (verifique ISBN o Usuario).")

    def devolver_libro(self, isbn, id_usuario):
        # Busco el libro en la lista del usuario para devolverlo al inventario general.
        if id_usuario in self.usuarios_ids:
            usuario = self.usuarios_registrados[id_usuario]
            for libro in usuario.libros_prestados:
                if libro.isbn == isbn:
                    usuario.libros_prestados.remove(libro)
                    self.libros_disponibles[isbn] = libro
                    print(f"Éxito: '{libro.info[0]}' devuelto a la biblioteca.")
                    return
            print("Error: El usuario no posee este libro.")
        else:
            print("Error: Usuario no registrado.")

    def buscar_libro(self, criterio, valor):
        v = valor.lower()
        res = []
        for l in self.libros_disponibles.values():
            if (criterio == "titulo" and v in l.info[0].lower()) or \
               (criterio == "autor" and v in l.info[1].lower()) or \
               (criterio == "categoria" and v in l.categoria.lower()):
                res.append(l)
        return res

    def listar_prestados(self, id_usuario):
        # Muestro la lista de libros que tiene un usuario específico.
        if id_usuario in self.usuarios_registrados:
            return self.usuarios_registrados[id_usuario].libros_prestados
        return None

    def mostrar_inventario(self):
        # Muestro todos los productos (libros) que están en el diccionario de disponibles.
        return list(self.libros_disponibles.values())