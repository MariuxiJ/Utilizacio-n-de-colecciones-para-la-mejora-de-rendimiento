class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        # Decidí usar una tupla para título y autor porque son datos que no
        # deben cambiar; así garantizo la inmutabilidad de la obra original.
        self.info = (titulo, autor)
        self.categoria = categoria
        # Aplico encapsulamiento con doble guion bajo para proteger el ISBN.
        # Es el identificador único y no quiero que se modifique por error.
        self.__isbn = isbn 

    @property
    def isbn(self):
        # Uso este decorador para poder leer el ISBN de forma segura desde fuera.
        return self.__isbn

    def __str__(self):
        return f"[ISBN: {self.isbn}] {self.info[0]} - {self.info[1]} ({self.categoria})"