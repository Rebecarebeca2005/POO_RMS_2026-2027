# Ejercicio 04 - Sistema de pagos con auditoría

## Descripción

Aplicación desarrollada en Python para gestionar pagos mediante tarjeta, transferencia y efectivo. El programa utiliza una cuenta bancaria cuyo saldo se actualiza al realizar los pagos y un fichero de auditoría (`log.txt`) donde se registran las operaciones.

El objetivo de la práctica es aplicar los conceptos de programación orientada a objetos del RA2 (criterios e–h).

## Estructura del proyecto

```text
Ejercicio_04_pagos_auditoria/
├── pagos_app/
│   ├── __init__.py
│   ├── modelos.py
│   ├── metodos_pago.py
│   ├── servicios.py
│   └── auditoria.py
├── main.py
└── README.md
```

- `__init__.py`: reexporta las clases del paquete y define `__all__`.
- `modelos.py`: contiene las clases `Cuenta` y `CuentaPremium`, con validaciones y constructores alternativos.
- `metodos_pago.py`: contiene la clase abstracta `MetodoPago`, sus subclases `Tarjeta` y `Transferencia`, y la clase independiente `PagoEfectivo`.
- `servicios.py`: contiene `ProcesadorPagos`, que realiza los pagos, actualiza el saldo y registra las operaciones.
- `auditoria.py`: contiene el gestor de contexto `Auditoria`, encargado de abrir, escribir y cerrar el fichero de registro.
- `main.py`: contiene el programa principal y las pruebas de funcionamiento.

## Requisitos

- Python 3.
- No se necesitan instalar dependencias externas.

## Creación del entorno virtual

Desde la terminal de PowerShell, situada en la carpeta `Ejercicio_04_pagos_auditoria`, ejecutar:

```powershell
python -m venv .venv
```

Activar el entorno virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

## Ejecución

```powershell
python main.py
```

El programa registra las operaciones en `log.txt`, que se crea en el directorio de trabajo si no existe. Los nuevos registros se añaden al final del fichero.

Para salir del entorno virtual:

```powershell
deactivate
```

## Conceptos de POO utilizados

- **Encapsulación:** uso de `_saldo`, `@property` y setter para validar el saldo, y name mangling (`__pin`) para el PIN de la tarjeta.
- **Herencia:** `CuentaPremium` hereda de `Cuenta` y utiliza `super().__init__()`.
- **Polimorfismo:** los distintos métodos de pago implementan `pagar(importe)`.
- **Duck typing:** `PagoEfectivo` implementa `pagar()` sin heredar de `MetodoPago`.
- **Constructores alternativos:** uso de `@classmethod` y `from_dict()` para crear objetos a partir de diccionarios.
- **Gestores de contexto:** uso de `with`, `__enter__()` y `__exit__()` para gestionar el fichero de auditoría. El destructor `__del__()` se utiliza únicamente como aviso.
- **Módulos y paquetes:** importaciones relativas dentro del paquete, alias en `main.py` y uso de `if __name__ == "__main__"`.

## Pruebas de funcionamiento

Comprobaciones previstas para validar el programa:

| Prueba | Resultado esperado |
| --- | --- |
| Crear una cuenta con titular vacío | ValueError |
| Asignar un saldo negativo | ValueError |
| Realizar pagos con tarjeta, transferencia y efectivo | Actualización del saldo y registro de las operaciones |
| Realizar un pago superior al saldo | ValueError |
| Consultar el número de tarjeta | Número parcialmente oculto |
| Provocar una excepción dentro del bloque `with` | Cierre del fichero y propagación de la excepción |

## Pruebas manuales

Para comprobar el funcionamiento de la aplicación se han diseñado las siguientes pruebas manuales, incluyendo casos correctos, validaciones y gestión de excepciones.

| ID | Prueba | Datos de entrada | Resultado esperado |
|---|---|---|---|
| CP01 | Creación de cuenta | Rebeca, 100 € | Cuenta creada correctamente |
| CP02 | Titular vacío | "", 100 € | ValueError |
| CP03 | Titular incorrecto | 123, 100 € | TypeError |
| CP04 | Saldo negativo | Rebeca, -100 € | ValueError |
| CP05 | Creación mediante from_dict | Diccionario con titular y saldo | Cuenta creada correctamente |
| CP06 | Cuenta premium | Rebeca, 100 €, crédito de 500 € | Cuenta premium creada |
| CP07 | Crédito negativo | Límite de -500 € | ValueError |
| CP08 | Pago con tarjeta | 30 € | Saldo restante de 70 € |
| CP09 | Pago por transferencia | 20 € | Saldo restante de 50 € |
| CP10 | Pago en efectivo | 10 € | Saldo restante de 40 € |
| CP11 | Pago negativo | -20 € | ValueError |
| CP12 | Saldo insuficiente | Pago superior al saldo | ValueError |
| CP13 | Encapsulación de tarjeta | 1234567890123456 | Se muestra ****3456 |
| CP14 | Registro de auditoría | Tres pagos correctos | Tres nuevos registros en log.txt |
| CP15 | Cierre del fichero | Salir del bloque with | Fichero cerrado |
| CP16 | Excepción dentro del with | Lanzar ValueError | Fichero cerrado y excepción propagada |

### Resultado esperado de la ejecución principal

```text
Pago de 30 € con tarjeta ****3456
Transferencia de 20 € a ES001234567890
Pago en efectivo de 10 €
Saldo final: 40 €
```

### Contenido esperado del fichero log.txt

```text
Pago de 30 € con tarjeta ****3456
Transferencia de 20 € a ES001234567890
Pago en efectivo de 10 €
```

El fichero se abre en modo añadir, por lo que los registros anteriores se conservan al ejecutar nuevamente el programa.
