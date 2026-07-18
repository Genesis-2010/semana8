# restaurante_app

## Nombre del estudiante

Genesis Lineth Velastegui Reina

## Descripción del sistema

restaurante_app es un sistema desarrollado en Python utilizando Programación Orientada a Objetos (POO). Su finalidad es gestionar el registro y consulta de productos, bebidas y clientes de un restaurante mediante un menú interactivo ejecutado desde la consola.

El proyecto está organizado de forma modular separando los modelos, servicios y el archivo principal de ejecución. Esta estructura permite mejorar la organización del código, facilitar su mantenimiento y permitir futuras ampliaciones del sistema.

## Estructura del proyecto


restaurante_app/
│
├── modelos/
│ ├── init.py
│ ├── producto.py
│ ├── bebida.py
│ └── cliente.py
│
├── servicios/
│ ├── init.py
│ └── restaurante.py
│
├── main.py
└── README.md


## Responsabilidad de cada clase

### Producto

La clase `Producto` representa los productos disponibles dentro del restaurante.

Contiene atributos como:

- Código.
- Nombre.
- Categoría.
- Precio.

Además, incluye el método `mostrar_informacion()` para presentar los datos del producto registrado.

### Bebida

La clase `Bebida` hereda de la clase `Producto`, por lo que conserva sus atributos y funcionalidades.

Además incorpora un atributo específico:

- Tamaño.

También sobrescribe el método `mostrar_informacion()` para mostrar información adicional propia de una bebida.

La herencia permite que una bebida pueda ser utilizada como un producto dentro del sistema.

### Cliente

La clase `Cliente` representa la información de los clientes registrados en el restaurante.

Sus atributos principales son:

- Identificación.
- Nombre.
- Correo electrónico.

Permite almacenar y consultar los datos de cada cliente.

### Restaurante

La clase `Restaurante` pertenece a la capa de servicios y se encarga de administrar la información del sistema.

Sus funciones principales son:

- Registrar productos.
- Registrar bebidas.
- Registrar clientes.
- Listar productos.
- Listar clientes.
- Validar que no existan productos o clientes repetidos.

Además, permite registrar una bebida utilizando el mismo método de registro de productos:

```python
restaurante.registrar_producto(bebida)

Esto demuestra el uso de herencia y polimorfismo.

main.py

Es el archivo principal del programa.

Sus responsabilidades son:

Mostrar el menú interactivo.
Solicitar información al usuario.
Crear objetos de las diferentes clases.
Ejecutar las funciones del sistema mediante la clase Restaurante.

El usuario puede interactuar con la aplicación mediante opciones numéricas desde la consola.

Relación entre Producto y Bebida

La clase Bebida hereda de Producto debido a que una bebida representa un tipo específico de producto dentro del restaurante.

Gracias a esta relación:

Una bebida puede almacenarse dentro de la lista general de productos.
Puede utilizar el método mostrar_informacion().
Puede registrarse mediante el método general:
registrar_producto()

Ejemplo:

restaurante.registrar_producto(bebida)

Esto permite aplicar:

Herencia.
Polimorfismo.
Principio de Sustitución de Liskov (LSP).
Principio Abierto/Cerrado (OCP).
Principios SOLID aplicados
SRP (Single Responsibility Principle - Responsabilidad Única)

Cada clase cumple una responsabilidad específica:

Producto: representa la información de los productos.
Bebida: representa un tipo especializado de producto.
Cliente: representa la información de los clientes.
Restaurante: administra los registros y operaciones del sistema.
main.py: controla la interacción con el usuario.

Esto permite mantener un código organizado y fácil de modificar.

OCP (Open/Closed Principle - Abierto/Cerrado)

El sistema permite agregar nuevas clases derivadas de Producto sin modificar la lógica existente.

Por ejemplo, se podrían agregar nuevas clases como:

Platillo.
Postre.

Estas nuevas clases podrían utilizar el mismo método:

registrar_producto()

sin realizar cambios en la clase Restaurante.

LSP (Liskov Substitution Principle - Sustitución de Liskov)

La clase Bebida puede utilizarse como un objeto de tipo Producto sin afectar el funcionamiento del programa.

Ejemplo:

restaurante.registrar_producto(bebida)

Aunque el método recibe un objeto Producto, acepta una instancia de Bebida debido a la relación de herencia.

Esto permite utilizar polimorfismo dentro del sistema.

Polimorfismo

El sistema permite que diferentes tipos de productos utilicen el mismo método:

mostrar_informacion()

Cada clase puede mostrar sus datos de acuerdo con sus propias características.

Instrucciones de ejecución
Abrir el proyecto en Visual Studio Code.
Verificar que la estructura de carpetas sea correcta.
Abrir una terminal en la carpeta del proyecto.
Ejecutar el siguiente comando:
python main.py
Utilizar el menú para:
Registrar productos.
Registrar bebidas.
Registrar clientes.
Listar productos.
Listar clientes.
Reflexión

El desarrollo de este sistema permitió aplicar conceptos importantes de la Programación Orientada a Objetos como clases, objetos, encapsulamiento, herencia y polimorfismo.

La implementación de principios SOLID permitió crear una estructura más organizada, donde cada componente tiene una responsabilidad definida. La separación entre modelos, servicios y el programa principal mejora la legibilidad del código y facilita futuras modificaciones.

La relación entre Producto y Bebida demuestra cómo la herencia permite ampliar un sistema sin modificar su funcionamiento principal, logrando un código más flexible, reutilizable y fácil de mantener.