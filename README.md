# Sistema de Gestión de Biblioteca Digital

## Descripción
Este proyecto implementa un sistema de gestión de biblioteca digital usando Python y Programación Orientada a Objetos.

El sistema permite:
- Añadir y quitar libros
- Registrar y eliminar usuarios
- Prestar y devolver libros
- Buscar libros por título, autor o categoría
- Listar libros prestados a un usuario

## Clases del sistema

### Libro
Representa un libro con:
- título
- autor
- categoría
- ISBN

Título y autor se almacenan en una **tupla**.

### Usuario
Representa un usuario de la biblioteca.
Cada usuario tiene una **lista de libros prestados**.

### Biblioteca
Gestiona:
- libros
- usuarios
- préstamos

Utiliza:
- **diccionarios** para almacenar libros y usuarios
- **conjuntos** para asegurar IDs únicos.

## Tecnologías utilizadas

- Python
- Programación Orientada a Objetos
- Listas
- Tuplas
- Diccionarios
- Conjuntos

## Autor

Proyecto académico de sistema de biblioteca digital.