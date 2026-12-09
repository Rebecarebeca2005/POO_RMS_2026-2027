# Sistema de gestión de una biblioteca universitaria

Práctica integradora del **RA2** (criterios a–d) del módulo *Python – Programación orientada a objetos* (IES Venancio Blanco).

El programa modela los fondos de una biblioteca (libros, revistas y libros digitales), sus usuarios y los préstamos, aplicando **herencia con `super()`**, **agregación** entre objetos y un uso correcto de **`self`**.

## Contenido

| Archivo | Descripción |
|---|---|
| `biblioteca_universitaria.py` | Clases (`Material`, `Libro`, `Revista`, `LibroDigital`, `Usuario`, `Biblioteca`) y programa principal `main()` |
| `test_biblioteca_universitaria.py` | Pruebas básicas con `assert` |
| `README.md` | Este documento |

## Cómo ejecutarlo

```bash
python biblioteca_universitaria.py          # demostración
python test_biblioteca_universitaria.py     # pruebas (imprime "Todas las pruebas pasan")
```

- Probado con Python 3.12.
- [No verificado] El código usa anotaciones como `Material | None`, que requieren Python 3.10 o superior; no lo he probado en otras versiones.
- No necesita librerías externas.

## Diseño

### Jerarquía de clases (herencia)

```text
Material
├── Libro
│   └── LibroDigital
└── Revista

Usuario        (no hereda: tiene una lista de Material)
Biblioteca     (no hereda: tiene una lista de Material)
```

| Clase | Hereda de | Atributos propios | Aporta |
|---|---|---|---|
| `Material` | `object` | `codigo`, `titulo`, `anio`, `disponible` | `descripcion()`, `marcar_prestado()`, `marcar_disponible()`, `esta_disponible()`, `__str__` |
| `Libro` | `Material` | `autor`, `isbn` | amplía `descripcion()` |
| `Revista` | `Material` | `numero`, `periodicidad` | amplía `descripcion()` |
| `LibroDigital` | `Libro` | `formato`, `tamano_mb` | amplía `descripcion()` |
| `Usuario` | `object` | `nombre`, `materiales_prestados` | `recibir_material()`, `devolver_material()`, `mostrar_prestamos()` |
| `Biblioteca` | `object` | `nombre`, `materiales` | `agregar_material()`, `buscar_material()`, `buscar_por_titulo()`, `listar_materiales()`, `prestar()`, `devolver()` |

## Criterio a) Herencia y `super()`

- Los datos comunes (código, título, año, disponibilidad) viven una sola vez en `Material`. Las subclases los reutilizan en lugar de duplicarlos.
- Cada constructor llama a `super().__init__(...)` para no perder la inicialización de la clase base.
- `descripcion()` se sobrescribe de forma **parcial**: cada subclase llama a `super().descripcion()` y añade sus datos. Con `LibroDigital` la cadena es `LibroDigital → Libro → Material`.
- El **MRO** de `LibroDigital` es `LibroDigital → Libro → Material → object`, y se muestra en el programa principal con `LibroDigital.__mro__`.
- Se usa **herencia simple**. No hace falta herencia múltiple para este dominio.
- Extensibilidad (abierto/cerrado): para añadir, por ejemplo, un `Dvd`, basta con crear otra subclase de `Material`; `Biblioteca` no hay que modificarla, porque trabaja con `Material`.

## Criterio b) Subclases y especialización

- **Especialización (relación "es-un"):** un `Libro` *es un* `Material`; un `LibroDigital` *es un* `Libro`; una `Revista` *es un* `Material`.
- **Composición/agregación (relación "tiene-un"):** una `Biblioteca` *tiene* materiales y un `Usuario` *tiene* materiales prestados. Por eso **no** heredan de `Material`: heredar de él sería una relación "es-un" incorrecta.
- Cada subclase añade atributos propios y extiende un método de la base, no solo lo copia.
- Una `Revista` no hereda de `Libro`: no tiene autor ni ISBN, así que su relación directa es con `Material`.

## Criterio c) Objetos, atributos y relaciones

- **Agregación:** los materiales se crean **fuera** de la biblioteca y se le pasan con `agregar_material()`. Si la biblioteca desaparece, los materiales podrían seguir existiendo. Lo mismo pasa con los materiales prestados a un `Usuario`.
- **Colecciones de objetos:** `Biblioteca.materiales` y `Usuario.materiales_prestados` son listas. Cada instancia crea la suya en `__init__`, así que no se comparten entre objetos (se comprueba en las pruebas).
- **Alta cohesión y bajo acoplamiento:** `Biblioteca` no modifica atributos internos de `Material` ni de `Usuario`; les envía mensajes: `material.marcar_prestado()`, `usuario.recibir_material(...)`. Cada clase gestiona su propio estado.
- **Validación en los constructores:** textos no vacíos, año y número enteros positivos, tamaño positivo.

## Criterio d) Uso de `self`

- Todos los métodos de instancia reciben `self` y acceden a los datos con `self.atributo`.
- Los métodos colaboran mediante `self.metodo()`. En concreto, `prestar()` y `devolver()` de `Biblioteca` localizan el material con `self.buscar_material(codigo)`.
- En las subclases, `self` sigue siendo la instancia concreta (por ejemplo, un `LibroDigital`) aunque el método esté definido en la clase base, y `super()` delega en el padre sin perder esa referencia.
- Errores típicos que se han evitado: olvidar `self` en la definición, escribir `atributo` en vez de `self.atributo`, llamar a un método sin `self.`, y poner listas como atributos de clase compartidos.

## Flujo de préstamo y devolución

**`prestar(usuario, codigo)`**

1. `self.buscar_material(codigo)`: si no existe, `ValueError`.
2. `material.marcar_prestado()`: si ya estaba prestado, `ValueError` y no se toca al usuario.
3. `usuario.recibir_material(material)`.

**`devolver(usuario, codigo)`**

1. `self.buscar_material(codigo)`: si no existe, `ValueError`.
2. `usuario.devolver_material(material)`: si el usuario no lo tiene, `ValueError` y el material sigue prestado a quien lo tenga.
3. `material.marcar_disponible()`.

El orden de los pasos hace que, si algo falla, el estado de los objetos no quede a medias (las pruebas lo comprueban).

## Ejemplo de ejecución

```text
--- Jerarquía y MRO ---
MRO de LibroDigital: ['LibroDigital', 'Libro', 'Material', 'object']
¿LibroDigital es un Libro? True
¿LibroDigital es un Material? True
[D001] Fluent Python (2022) | Libro de Luciano Ramalho | ISBN 978-1492056355 | Digital: PDF, 12.5 MB

--- Estado inicial ---
Fondos de Biblioteca del Centro de FP:
  [L001] Cien años de soledad (1967) | Libro de Gabriel García Márquez | ISBN 978-0307474728 - disponible
  [R001] Nature (2024) | Revista nº 7 (mensual) - disponible
  [D001] Fluent Python (2022) | Libro de Luciano Ramalho | ISBN 978-1492056355 | Digital: PDF, 12.5 MB - disponible

--- Búsqueda por título ('python') ---
  [D001] Fluent Python (2022) | Libro de Luciano Ramalho | ISBN 978-1492056355 | Digital: PDF, 12.5 MB

--- Préstamos ---
Préstamos de Ana:
  - [L001] Cien años de soledad (1967) | Libro de Gabriel García Márquez | ISBN 978-0307474728
  - [D001] Fluent Python (2022) | Libro de Luciano Ramalho | ISBN 978-1492056355 | Digital: PDF, 12.5 MB
Préstamos de Luis:
  - [R001] Nature (2024) | Revista nº 7 (mensual)

--- Errores controlados ---
Error: 'Cien años de soledad' ya está prestado
Error: No existe el material X999
Error: Luis no tiene prestado 'Cien años de soledad'

--- Devoluciones ---

--- Estado final ---
Fondos de Biblioteca del Centro de FP:
  [L001] Cien años de soledad (1967) | Libro de Gabriel García Márquez | ISBN 978-0307474728 - disponible
  [R001] Nature (2024) | Revista nº 7 (mensual) - disponible
  [D001] Fluent Python (2022) | Libro de Luciano Ramalho | ISBN 978-1492056355 | Digital: PDF, 12.5 MB - prestado
Préstamos de Ana:
  - [D001] Fluent Python (2022) | Libro de Luciano Ramalho | ISBN 978-1492056355 | Digital: PDF, 12.5 MB
Préstamos de Luis:
  (ninguno)
```

## Pruebas

`test_biblioteca_universitaria.py` contiene cuatro pruebas con `assert`:

| Prueba | Qué comprueba |
|---|---|
| `test_herencia_y_super` | `isinstance`/`issubclass`, MRO y que cada nivel aporta su parte a `descripcion()` |
| `test_agregacion_y_busqueda` | búsqueda por código y por título, y rechazo de duplicados y de objetos que no son `Material` |
| `test_prestamos_y_devoluciones` | préstamos, devoluciones, listas independientes por usuario y errores sin cambios de estado |
| `test_validaciones` | datos inválidos en los constructores |

[No verificado] Las funciones siguen el formato `test_*`, así que `pytest` debería detectarlas; yo solo las he ejecutado con `python`.

## Decisiones de diseño y limitaciones

- **Excepciones en lugar de `True`/`False`:** `prestar()` y `devolver()` lanzan `ValueError` ante un fallo. Así el error no puede pasar desapercibido y los métodos son comandos que no devuelven nada.
- **Códigos normalizados:** el código del material se guarda en mayúsculas y la búsqueda ignora mayúsculas y espacios. No se admiten códigos duplicados en una biblioteca.
- **Atributos públicos:** `Biblioteca.materiales` y `Usuario.materiales_prestados` son atributos públicos, como en los ejemplos de los apuntes. Con propiedades o métodos de solo lectura se podría controlar mejor el acceso externo.
- **Sin persistencia ni fechas:** no se guardan los datos en disco ni hay plazos de devolución ni límite de préstamos por usuario.
- **Un material, una biblioteca:** el código no impide añadir el mismo objeto a dos bibliotecas distintas.

## Correspondencia con la rúbrica

| Criterio de la rúbrica | Dónde se cumple |
|---|---|
| Herencia y `super()` (a) | jerarquía de 4 clases, `super()` en constructores y en `descripcion()`, MRO mostrado en `main()` |
| Subclases y especialización (b) | atributos y métodos propios en cada subclase; "es-un" frente a "tiene-un" explicado arriba |
| Diseño de objetos y relaciones (c) | agregación en `Biblioteca` y `Usuario`, colecciones propias por instancia, comunicación por métodos |
| Uso de `self` (d) | todos los métodos usan `self`; `prestar()` y `devolver()` usan `self.buscar_material()` |
| Funcionalidad y pruebas | todos los requisitos del enunciado y las pruebas con `assert` |
| Calidad del código | docstrings en clases y métodos, tipado básico y PEP 8 comprobado con `pycodestyle` |