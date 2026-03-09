from modelos.libro import Libro
from modelos.usuario import Usuario
from servicios.biblioteca_servicio import BibliotecaServicio

def menu():
    # Instancio mi servicio para manejar toda la lógica de inventario.
    servicio = BibliotecaServicio()
    
    while True:
        print("\n=== MI GESTIÓN DE BIBLIOTECA DIGITAL ===")
        print("1. Añadir Libro        2. Quitar Libro")
        print("3. Registrar Usuario   4. Dar de Baja Usuario")
        print("5. Prestar Libro       6. Devolver Libro")
        print("7. Buscar Libro        8. Listar Prestados")
        print("9. Mostrar Inventario  10. Salir")
        
        opc = input("Seleccione una opción: ")

        try:
            if opc == "1":
                t = input("Título: "); a = input("Autor: "); c = input("Categoría: "); i = input("ISBN: ")
                if not i: raise ValueError("El ISBN no puede estar vacío.")
                servicio.añadir_libro(Libro(t, a, c, i))
            
            elif opc == "2":
                i = input("ISBN del libro a eliminar: ")
                servicio.quitar_libro(i)

            elif opc == "3":
                n = input("Nombre: "); id_u = input("ID Usuario: ")
                if not id_u: raise ValueError("El ID es obligatorio.")
                servicio.registrar_usuario(Usuario(n, id_u))

            elif opc == "4":
                id_u = input("ID de usuario a eliminar: ")
                servicio.dar_de_baja_usuario(id_u)
                
            elif opc == "5":
                isbn = input("ISBN: "); id_u = input("ID Usuario: ")
                servicio.prestar_libro(isbn, id_u)

            elif opc == "6":
                isbn = input("ISBN: "); id_u = input("ID Usuario: ")
                servicio.devolver_libro(isbn, id_u)
                
            elif opc == "7":
                crit = input("Buscar por (titulo/autor/categoria): ").strip().lower()
                val = input("Texto a buscar: ")
                for b in servicio.buscar_libro(crit, val): print(b)

            elif opc == "8":
                id_u = input("ID Usuario: ")
                libros = servicio.listar_prestados(id_u)
                if libros is not None:
                    if not libros: print("El usuario no tiene libros prestados.")
                    for l in libros: print(l)
                else: print("Usuario no encontrado.")

            elif opc == "9":
                print("\n--- INVENTARIO DE LA BIBLIOTECA ---")
                inventario = servicio.mostrar_inventario()
                if not inventario: print("No hay libros disponibles.")
                for b in inventario: print(b)

            elif opc == "10":
                print("Saliendo del sistema...")
                break
            else:
                print("Opción no válida.")

        except ValueError as e:
            print(f"Error de entrada: {e}")
        except Exception as e:
            print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    menu()
    menu()