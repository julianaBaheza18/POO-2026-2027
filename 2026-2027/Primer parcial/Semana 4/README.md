# Sistema de Gestión de Restaurante

## 1. Información general

**Nombre del estudiante:** Juliana Cecilia Baheza Cerón

**Asignatura:** Programación Orientada a Objetos

**Actividad:** Taller Práctico - Organización modular de un sistema orientado a objetos en Python.

**Proyecto:** Sistema de Gestión de Restaurante.

## 2. Descripción del proyecto

El presente proyecto consiste en el desarrollo de un sistema básico de gestión de restaurante utilizando el lenguaje de programación Python y los principios de la Programación Orientada a Objetos (POO).

El sistema permite representar algunos elementos fundamentales de un restaurante mediante clases y objetos. Entre sus principales funcionalidades se encuentran el registro de productos, el registro de clientes y la visualización de la información almacenada.

El proyecto está organizado de manera modular, separando las clases que representan las entidades del sistema de los servicios encargados de administrar sus operaciones.

## 3. Objetivo del proyecto

Aplicar los fundamentos de la Programación Orientada a Objetos mediante la creación de un sistema de gestión de restaurante, utilizando clases, objetos, constructores, atributos, métodos e importaciones entre diferentes módulos de Python.

## 4. Estructura del proyecto

El proyecto está organizado de la siguiente manera:

```text
Semana 4/
│
├── modelos/
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   └── restaurante.py
│
├── main.py
│
└── README.md
```

## 5. Descripción de los módulos

### modelos/producto.py

Contiene la clase Producto, encargada de representar los productos disponibles en el restaurante. Sus atributos son el nombre, el precio y la categoría. También utiliza el método especial `__str__()` para mostrar la información de cada producto.

### modelos/cliente.py

Contiene la clase Cliente, que representa a las personas que consumen los servicios del restaurante. Almacena información como el nombre, la identificación y el teléfono del cliente.

### servicios/restaurante.py

Contiene la clase Restaurante, responsable de administrar los productos y clientes registrados. Incluye métodos para agregar productos, agregar clientes y mostrar la información almacenada.

### main.py

Es el archivo principal del proyecto. Se encarga de importar las clases, crear los objetos, registrar los productos y clientes, ejecutar los métodos y presentar los resultados en la consola.

## 6. Conceptos de Programación Orientada a Objetos aplicados

En el desarrollo del proyecto se aplicaron los siguientes conceptos:

- **Clases:** permiten definir la estructura y el comportamiento de los elementos del restaurante.
- **Objetos:** representan instancias de las clases creadas.
- **Constructores (__init__):** permiten inicializar los atributos de cada objeto.
- **Atributos:** almacenan las características de los productos, clientes y restaurante.
- **Métodos:** permiten realizar operaciones dentro de las clases.
- **Método especial (__str__):** facilita la representación de los objetos como texto.
- **Importaciones:** permiten utilizar clases definidas en otros archivos.
- **Organización modular:** permite dividir el programa en diferentes archivos según sus responsabilidades.

## 7. Funcionamiento del sistema

Al ejecutar el archivo `main.py`, el programa crea un restaurante llamado Sabor Casero. Posteriormente, registra tres productos: una hamburguesa, una pizza y un jugo natural.

También crea dos clientes con sus respectivos datos personales. Finalmente, utiliza los métodos de la clase Restaurante para mostrar los productos y clientes registrados en la consola.

## 8. Reflexión final

La organización modular del software es importante porque permite desarrollar programas de una manera más ordenada y comprensible. Al separar las responsabilidades en diferentes archivos, cada clase cumple una función específica dentro del sistema.

Además, facilita la identificación de errores, el mantenimiento y la incorporación de nuevas funcionalidades sin modificar innecesariamente todo el programa.

Mediante esta actividad pude comprender cómo se relacionan las clases y los objetos entre diferentes módulos de Python y la importancia de utilizar correctamente las importaciones para construir proyectos organizados y funcionales.

## 9. Lenguaje y herramientas utilizadas

- Lenguaje de programación: Python.
- Paradigma: Programación Orientada a Objetos.
- Editor y plataforma de desarrollo: GitHub.
- Control y publicación del proyecto: GitHub.
-
