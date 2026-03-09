# Sistema de Gestión de Biblioteca Digital

class Libro:

    def __init__(self, titulo, autor, categoria, isbn):
        # usamos una tupla para guardar titulo y autor
        self.datos = (titulo, autor)

        self.categoria = categoria
        self.isbn = isbn
        self.prestado = False

    def obtener_titulo(self):
        return self.datos[0]

    def obtener_autor(self):
        return self.datos[1]

    def __str__(self):
        estado = "Prestado" if self.prestado else "Disponible"
        return f"{self.obtener_titulo()} - {self.obtener_autor()} ({estado})"
    # prueba del libro

libro1 = Libro("Don Quijote", "Miguel de Cervantes", "Novela", "12345")
print(libro1)

class Usuario:

    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario

        # lista para guardar libros prestados
        self.libros_prestados = []

    def prestar_libro(self, libro):
        self.libros_prestados.append(libro)

    def devolver_libro(self, libro):
        if libro in self.libros_prestados:
            self.libros_prestados.remove(libro)

    def listar_libros(self):

        if len(self.libros_prestados) == 0:
            print("No tiene libros prestados")

        else:
            for libro in self.libros_prestados:
                print(libro)
    # prueba de usuario

usuario1 = Usuario("Carlos", "U001")

usuario1.prestar_libro(libro1)

usuario1.listar_libros()
libro1 = Libro("Don Quijote", "Miguel de Cervantes", "Novela", "12345")

print(libro1)

usuario1 = Usuario("Carlos", "U001")

usuario1.prestar_libro(libro1)

usuario1.listar_libros()

class Biblioteca:

    def __init__(self):
        # diccionario: ISBN -> objeto Libro
        self.libros = {}

        # diccionario: ID usuario -> objeto Usuario
        self.usuarios = {}

        # conjunto para IDs únicos
        self.ids_usuarios = set()

    def anadir_libro(self, libro):
        if libro.isbn in self.libros:
            print("Ese libro ya existe")
        else:
            self.libros[libro.isbn] = libro
            print("Libro añadido correctamente")

    def quitar_libro(self, isbn):
        if isbn in self.libros:
            del self.libros[isbn]
            print("Libro eliminado correctamente")
        else:
            print("No existe un libro con ese ISBN")

    def registrar_usuario(self, usuario):
        if usuario.id_usuario in self.ids_usuarios:
            print("Ese ID ya está registrado")
        else:
            self.usuarios[usuario.id_usuario] = usuario
            self.ids_usuarios.add(usuario.id_usuario)
            print("Usuario registrado correctamente")

    def dar_baja_usuario(self, id_usuario):
        if id_usuario in self.usuarios:
            del self.usuarios[id_usuario]
            self.ids_usuarios.remove(id_usuario)
            print("Usuario dado de baja correctamente")
        else:
            print("No existe ese usuario")

    def prestar_libro(self, id_usuario, isbn):
        if id_usuario not in self.usuarios:
            print("Usuario no encontrado")
            return

        if isbn not in self.libros:
            print("Libro no encontrado")
            return

        usuario = self.usuarios[id_usuario]
        libro = self.libros[isbn]

        if libro.prestado:
            print("El libro ya está prestado")
        else:
            libro.prestado = True
            usuario.prestar_libro(libro)
            print("Libro prestado correctamente")

    def devolver_libro(self, id_usuario, isbn):
        if id_usuario not in self.usuarios:
            print("Usuario no encontrado")
            return

        if isbn not in self.libros:
            print("Libro no encontrado")
            return

        usuario = self.usuarios[id_usuario]
        libro = self.libros[isbn]

        if libro in usuario.libros_prestados:
            libro.prestado = False
            usuario.devolver_libro(libro)
            print("Libro devuelto correctamente")
        else:
            print("Ese usuario no tiene este libro")

    def buscar_por_titulo(self, titulo):
        encontrados = []

        for libro in self.libros.values():
            if titulo.lower() in libro.obtener_titulo().lower():
                encontrados.append(libro)

        return encontrados

    def buscar_por_autor(self, autor):
        encontrados = []

        for libro in self.libros.values():
            if autor.lower() in libro.obtener_autor().lower():
                encontrados.append(libro)

        return encontrados

    def buscar_por_categoria(self, categoria):
        encontrados = []

        for libro in self.libros.values():
            if categoria.lower() in libro.categoria.lower():
                encontrados.append(libro)

        return encontrados

    def listar_libros_prestados_usuario(self, id_usuario):
        if id_usuario in self.usuarios:
            self.usuarios[id_usuario].listar_libros()
        else:
            print("Usuario no encontrado")
# =========================
# PRUEBAS DEL SISTEMA
# =========================

biblioteca = Biblioteca()

# crear libros
libro1 = Libro("Don Quijote", "Miguel de Cervantes", "Novela", "12345")
libro2 = Libro("Cien años de soledad", "Gabriel Garcia Marquez", "Realismo magico", "67890")
libro3 = Libro("Python basico", "Juan Perez", "Programacion", "11111")

# añadir libros
biblioteca.anadir_libro(libro1)
biblioteca.anadir_libro(libro2)
biblioteca.anadir_libro(libro3)

print()

# crear usuarios
usuario1 = Usuario("Carlos", "U001")
usuario2 = Usuario("Ana", "U002")

# registrar usuarios
biblioteca.registrar_usuario(usuario1)
biblioteca.registrar_usuario(usuario2)

print()

# prestar libros
biblioteca.prestar_libro("U001", "12345")
biblioteca.prestar_libro("U001", "11111")

print()

# listar libros prestados al usuario
biblioteca.listar_libros_prestados_usuario("U001")

print()

# devolver libro
biblioteca.devolver_libro("U001", "12345")

print()

# buscar por titulo
resultado = biblioteca.buscar_por_titulo("Python")
print("Busqueda por titulo:")
for libro in resultado:
    print(libro)

print()

# buscar por autor
resultado = biblioteca.buscar_por_autor("Cervantes")
print("Busqueda por autor:")
for libro in resultado:
    print(libro)

print()

# buscar por categoria
resultado = biblioteca.buscar_por_categoria("Novela")
print("Busqueda por categoria:")
for libro in resultado:
    print(libro)
    