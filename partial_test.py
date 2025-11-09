from library_lib.models import Libro, Usuario, Biblioteca, SistemaBibliotecas


# Biblioteques
Triadu = Biblioteca("Triadu", "Vic - 08500", [])
StuttgiBiblio = Biblioteca("Biblioteca de Stuttgi", "Stuttgart - 70184", [])
BilboAlondiga = Biblioteca("Alondiga Bilbao", "Bilbao - 48011", [])

# Llibres
Sapiens = Libro("Sapiens", 1000, "Harari", 2003, None, None, None)
Sapiens.mostrar_info()
HarryPotter = Libro("Harry Potter", 1001, "J.K. Rowling", 2001, None, None, None)
HarryPotter.mostrar_info()
LODR = Libro("LOFR", 1002, "Tolkien", 1968, None, None, None)
LODR.mostrar_info()
Hobbit = Libro("El Hobbit", 1003, "Tolkien", 1957, None, None, None)
Hobbit.mostrar_info()
CursoIngles = Libro("Curso C2 Ingles", 1004, "Klett", 2021, None, None, None)
CursoIngles.mostrar_info()
Libro_1984 = Libro("1984", 1005, "Orwell", 1984, Triadu, Triadu, None)

# Usuaris
Edu = Usuario("Eduard", 6, [])
Cari = Usuario("Carlota", 1, [])
Marco = Usuario("Marco A", 9, [])
Olsi = Usuario("Olsi T", 7, [])


# Crear un Sistea de Biblios
dic_biblios = {
    "Triadu": Triadu,
    "StuttgiBiblio": StuttgiBiblio,
    "BilboAlondiga": BilboAlondiga
}
OwerSistem = SistemaBibliotecas(dic_biblios, [])

# Registrar una Biblioteca nueva
OwerSistem.registrar_biblioteca("LeoBiblio", "")
OwerSistem.mostrar_estado()

# Registart un Usuario nuevo
OwerSistem.registrar_usuario("Pol")





# Triadu = Biblioteca("Triadu", [])
# Edu = Usuario("Eduard", 1, [])

Libro_1984._prestar_a(Edu)
Edu._agregar_libro_prestado(Libro_1984)


