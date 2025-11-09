import pickle


class Libro:

    libros_creados = 0

    def __init__(self, titulo: str, libro_ID: int, autor: str, anio_publicacion: int, biblioteca_origen: 'Biblioteca', 
                 biblioteca_actual: 'Biblioteca', prestado_a: 'Usuario'):
        if not isinstance(titulo, str):
            raise TypeError("El nombre tiene que ser un String")
        self.titulo = titulo

        if not isinstance(libro_ID, int):
            raise TypeError("the libro_ID shall be an integer")
        self.libro_ID = libro_ID
        
        if not isinstance(autor, str):
            raise TypeError("El autor tiene que ser un String")
        self.autor = autor
        
        if not isinstance(anio_publicacion, int):
            raise TypeError("El ano tiene que ser un entero")
        self.anio_publicacion = anio_publicacion
        
        if ( (biblioteca_origen is not None) and (not isinstance(biblioteca_origen, Biblioteca)) ):
            raise TypeError("The parameter biblioteca_origen shall be a Biblioteca object")
        self.biblioteca_origen = biblioteca_origen
        
        if ( (biblioteca_actual is not None) and (not isinstance(biblioteca_actual, Biblioteca)) ):
            raise TypeError("The parameter biblioteca_actual shall be a Biblioteca object")
        self.biblioteca_actual = biblioteca_actual
        
        if ( (prestado_a is not None) and (not isinstance(prestado_a, Usuario)) ):
            raise TypeError("The parameter presatado_a shall be a Usuario object")
        self.prestado_a = prestado_a

        Libro.libros_creados += 1


    def mostrar_info (self):
        str_name_biblio_origen = self.biblioteca_origen.nombre if self.biblioteca_origen else "Libro aun no asignado a ninguna biblioteca"
        str_name_biblio_actual = self.biblioteca_actual.nombre if self.biblioteca_actual else "Prestado. No disponible en biblioteca"
        str_name_prestado_a = self.prestado_a.nombre if self.prestado_a else "Disponible en Biblioteca"
        print("Libro:", self.titulo, "; Autor:", self.autor, "; Ano de publicación:", self.anio_publicacion, "; Biblioteca origen:",
              str_name_biblio_origen, "; Biblioteca actual:", str_name_biblio_actual, "; Prestado a:", str_name_prestado_a)

    # def mostrar_info_as_text (self):
    #         result = f"Libro: {self.titulo},  Autor: {self.autor},  Ano de publicación: {self.anio_publicacion},  Libro Disponible"
    
    def esta_disponible (self) -> bool:
        return (self.biblioteca_actual is not None) and (self.prestado_a is None)
        

    def _prestar_a (self, usuario: 'Usuario') -> bool:
        resultado = False
        if not isinstance(usuario, Usuario):
            raise TypeError("usuario shall be a instance of class Usuario")
        if self.prestado_a is None:
            self.prestado_a = usuario
            self.biblioteca_actual = None
            resultado = True
            print("Libro %s ha sido prestado a: %s" % (self.titulo, usuario.nombre))
        else:
            print("Sorry, este libro ya esta siendo usado por otro usuario")
        return resultado

    def _devolver_a (self, biblioteca: 'Biblioteca') -> bool:
        resultado = False
        if not isinstance(biblioteca, Biblioteca):
            raise TypeError("biblioteca shall be an instance of class Biblioteca")
        if self.prestado_a is not None:
            self.prestado_a = None
            self.biblioteca_actual = biblioteca
            resultado = True
            print("Gracias por devolver el libro, esperemos que te haya gustado")
        else:
            print("Lo siento, pero el libro no estaba en tu poder")
        return resultado


class Usuario:

    def __init__(self, nombre: str, id_usuario: int, libros_prestados: list[Libro]):
        if not isinstance(nombre, str):
            raise TypeError("El nombre tiene que ser un String")
        self.nombre = nombre

        if not isinstance(id_usuario, int):
            raise TypeError("El id_usuario tiene que ser un entero")
        self.id_usuario = id_usuario

        for libro in libros_prestados:
            if not isinstance(libro, Libro):
                raise TypeError("Libros_prestados tiene que ser una lista de objetos Libro")
        self.libros_prestados = libros_prestados


    def _pedir_prestamo(self, libro: Libro) -> bool:
        resultado = False
        if not isinstance(libro, Libro):
            raise TypeError("libro shall be an instance of class Libro")
        if libro._prestar_a(self):
            self._agregar_libro_prestado(libro)
            resultado = True
            print("El libro %s ha sido prestado al Usuario %s" % (libro.titulo, self.nombre))
        return resultado

    def _devolver_libro(self, libro: Libro, biblioteca: 'Biblioteca') -> bool:
        resultado = False
        if not isinstance(libro, Libro):
            raise TypeError("libro shall be an instance of class Libro")
        if libro._devolver_a(biblioteca):
            self._eliminar_libro_prestado(libro)
            resultado = True
            print("El libro %s ha sido devuelto a la Biblioteca %s" % (libro.titulo, biblioteca.nombre))
        return resultado

    def mostrar_libros_prestados(self):
        print("Los siguientes libros han sido prestados a %s: " % self.nombre)
        for libro in self.libros_prestados:
            libro.mostrar_info()

    def _agregar_libro_prestado(self, libro: Libro):
        if not isinstance(libro, Libro):
            raise TypeError("libro shall be an instance of class Libro")
        if libro not in self.libros_prestados:
            self.libros_prestados.append(libro)
        else:
            print("Error: The book was already borrowed by the user")

    def _eliminar_libro_prestado(self, libro: Libro):
        if not isinstance(libro, Libro):
            raise TypeError("libro shall be an instance of class Libro")
        if libro in self.libros_prestados:
            self.libros_prestados.remove(libro)
        else:
            print("Error: The book was Not borrowed by the user")

    


class Biblioteca:

    bibliotecas_creadas = 0

    def __init__(self, nombre: str, direccion: str, libros: list[Libro]):

        Biblioteca.bibliotecas_creadas += 1

        if not isinstance(nombre, str):
            raise TypeError("El nombre de la biblioteca tiene que ser un String")
        self.nombre = nombre

        if not isinstance(direccion, str):
            raise TypeError("La direccion de la biblioteca tiene que ser un String")
        self.direccion = direccion

        for libro in libros:
            if not isinstance(libro, Libro):
                raise TypeError("libros tiene que ser una lista de objetos Libro")
        self.libros_biblio = libros
        
    # def __getstate__(self):
    #     status = self.__dict__.copy()
    #     status['usuarios_guardados'] = Biblioteca.usuarios
    #     status['libros_sistema'] = Biblioteca.libros_sistema
    #     status['bibliotecas_creadas'] = Biblioteca.bibliotecas_creadas
    #     return status
    
    # def __setstate__(self, status):
    #     self.__dict__.update(status)
    #     if not Biblioteca.usuarios:
    #         Biblioteca.usuarios += status['usuarios_guardados']
    #     if not Biblioteca.libros_sistema:
    #         Biblioteca.libros_sistema += status['libros_sistema']
    #     if Biblioteca.bibliotecas_creadas == 0:
    #         Biblioteca.bibliotecas_creadas = status['bibliotecas_creadas']

    def mostrar_info_biblio(self):
        print(f"Library name: {self.nombre} -- Address: {self.direccion}")

    def mostrar_info_biblio_as_text(self) -> str:
        return f"Library name: {self.nombre} -- Address: {self.direccion} \n"

    def mostrar_libros(self):
        print("TODO")

    def buscar_libro(self, titulo: str):
        print("TODO")


    def _agregar_libro(self, libro):
        self.libros_biblio.append(libro)
        print("El libro: %s ha sido agregado a la biblioteca: %s" % (libro.titulo, self.nombre))

    def _eliminar_libro(self, libro):
        self.libros_biblio.remove(libro)
        print("El libro: %s ha sido extraido de la biblioteca: %s" % (libro.titulo, self.nombre))

    def _mover_libro_a(self, otra_biblioteca: 'Biblioteca', libro: Libro):
        print("TODO")

    # def prestar_libro_a_usuario(self, titulo_libro:str , usuario: Usuario):
    #     # TODO: Buscar el llibre en totes les biblioteques i imprimir un missatge de que el llibre esta disponible
    #     #       en una altre biblioteca in case.
    #     libro_buscado = next( (libro for libro in Biblioteca.libros_sistema if libro.titulo == titulo_libro), None) 
    #     if libro_buscado != None:
    #         if libro_buscado.disponible:
    #             usuario._prestar_libro(libro_buscado)
    #             libro_buscado.prestar()
    #             self.libros_biblio.remove(libro_buscado)
    #         else:
    #             print("El libro %s ya esta siendo usado por otro usuario" % libro_buscado.titulo)
    #     else:
    #         print("Lo sentimos, el libro buscado no esta disponible en esta biblioteca")
        
    # def devolver_libro_de_usuario(self, libro: Libro, usuario: Usuario):
    #     if usuario._devolver_libro(libro):
    #         self.libros_biblio.append(libro)

    # def mostrar_estado_biblio(self):
    #     print(f"Los siguientes libros estan disponibles en la biblioteca: {self.nombre}")
    #     for libro in self.libros_biblio:
    #         libro.mostrar_info()
    #     print("Los siguientes usuarios han sido registrados en el sistema de bibliotecas publicas: ") 
    #     for usuario in Biblioteca.usuarios:
    #         print(usuario.nombre)

    # def mostrar_estado_biblio_as_text(self):
    #     result = f"The following books are available in the library {self.nombre}: \n"
    #     for libro in self.libros_biblio:
    #         result += libro.mostrar_info_as_text() + "\n"
    #     return result




class SistemaBibliotecas:

    def __init__(self, sistema: dict, usuarios: list[Usuario]):
        if not isinstance(sistema, dict):
            raise TypeError("sistema tiene que ser un diccionario de objetos tipo Libreria")
        self.sistema = sistema

        for user in usuarios:
            if not isinstance(user, Usuario):
                raise TypeError("usuarios shall be a list of Usuario objects.")
        self.usuarios = usuarios


    def guardar_sistema(self, nombre_archivo: str):
        with open(nombre_archivo, "wb") as f:
            pickle.dump(self, f)
            print(f"El Sistema de Bibliotecas ha sido guardado en {nombre_archivo}")
            return f"El Sistema de Bibliotecas ha sido guardado en {nombre_archivo} \n"


    @staticmethod
    def cargar_biblioteca(nombre_archivo: str) -> "SistemaBibliotecas":
        try:
            with open(nombre_archivo, "rb") as f:
                sistema = pickle.load(f)
        except:
            OwerSistem = SistemaBibliotecas({}, [])
            print("No existe un sistema guardado en {}. Procedemos a crearlo")
            with open(nombre_archivo, "wb") as f:
                pickle.dump(OwerSistem, f)
                print(f"El Sistema de Bibliotecas ha sido guardado en {nombre_archivo}")
                return OwerSistem

                if isinstance(sistema, SistemaBibliotecas):
                    print(f"El Sistema de Bibliotecas ha sido cargado desde {nombre_archivo}")
                else:
                    raise TypeError("The loaded file is not a SystemaBibliotecas valid object.")
        return sistema
        
    def registrar_biblioteca(self, nombre_biblioteca: str, direccion_biblioteca: str):
        if not isinstance(nombre_biblioteca, str):
            raise TypeError("nombre_biblioteca shall be an string")
        if not isinstance(direccion_biblioteca, str):
            raise TypeError("direccion_biblioteca shall be an string")
        if nombre_biblioteca not in self.sistema:
            NewBiblio = Biblioteca(nombre_biblioteca, "", [])
            self.sistema[nombre_biblioteca] = NewBiblio

    def registrar_usuario(self, nombre_usuario: str):
        if not isinstance(nombre_usuario, str):
            raise TypeError("nombre_usuario shall be an string")
        if nombre_usuario not in [usuario.nombre for usuario in self.usuarios]:
            NewUser = Usuario(nombre_usuario, 25, [])
            self.usuarios.append(NewUser)
            print("El usuario %s ha sido registrado en el sistema de bibliotecas" % NewUser.nombre)
        else:
            print("El usuario %s ya estaba en el registro." % nombre_usuario)


    def buscar_libro_sistema(self, titulo_libro: str):
        for biblioteca in self.sistema.values():
            libro_buscado = next( (libro for libro in biblioteca.libros if libro.titulo == titulo_libro), None)
            if libro_buscado:
                break
        return libro_buscado


    def prestar_libro(self, titulo: str, libro_ID: int, nombre_usuario: str) -> bool:
        if not isinstance(titulo, str):
            raise TypeError("Error")
        if not isinstance(libro_ID, int):
            raise TypeError("Error")
        if not isinstance(nombre_usuario, str):
            raise("Error")
        
        resultado = False
        libro_buscado = self.buscar_libro_sistema(titulo)
        usuario_buscado = next( (usuario for usuario in self.usuarios if usuario.nombre == nombre_usuario), None )
        
        # Check that user is register and the book is existing in the system
        if (usuario_buscado and libro_buscado and libro_buscado.ID == libro_buscado):
            # Check that the book is available
            if libro_buscado.biblioteca_actual is not None:
                libro_buscado.prestar_a(usuario_buscado)
                libro_buscado.biblioteca_actual.eliminar_libro(libro_buscado)
                resultado = True
            else:
                print("The book is not available")
        else:
            print("The user is Not registered or the book is Not existing in the system")
        
        return resultado


    def devolver_libro(self, titulo: str, libro_ID: int, nombre_usuario: str, biblioteca_destino: Biblioteca) -> bool:
        if not isinstance(titulo, str):
            raise TypeError("Error")
        if not isinstance(libro_ID, int):
            raise TypeError("Error")
        if not isinstance(nombre_usuario, str):
            raise("Error")
        
        resultado = False
        libro_buscado = self.buscar_libro_sistema(titulo)
        usuario_buscado = next( (usuario for usuario in self.usuarios if usuario.nombre == nombre_usuario), None )
        
        # Check that user is register and the book is existing in the system
        if ( (usuario_buscado is not None) and (libro_buscado is not None) and (libro_buscado.ID == libro_buscado) ):
            usuario_buscado._devolver_libro


    def mostrar_estado(self):
        print("The sistem contains the following Libraries:")
        for library in self.sistema.values():
            library.mostrar_info_biblio()

        # print("El Sistema de Bibliotecas contiene los siguientes títulos")
        # for libro in Biblioteca.libros_sistema:
        #     libro.mostrar_info()
        # print("Los siguientes usuarios han sido registrados en el sistema de bibliotecas publicas: ") 
        # for usuario in Biblioteca.usuarios:
        #     print(usuario.nombre)
        
    def mostrar_estado_systema_as_text(self):
        result = "The sistem contains the following Libraries: \n"
        for library in self.sistema.values():
            result += library.mostrar_info_biblio_as_text()
        result += "Los siguientes usuarios han sido registrados en el sistema de bibliotecas publicas: \n"
        for usuario in self.usuarios:
            result += usuario.nombre + "\n"
        # result += f"The library system contains the following books: \n"
        # for libro in Biblioteca.libros_sistema:
        #     print(libro)
        #     result += libro.mostrar_info_as_text() + "\n"
        return result
    



    



        



