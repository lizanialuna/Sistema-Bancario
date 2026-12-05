# Sistema bancario de escritorio

Examen final práctico: aplicación de escritorio en **Python, Tkinter y SQLite** que permite abrir una cuenta, depositar, retirar y consultar el historial de movimientos. Todos los datos son ficticios.

**Alumno:** Lizania Yamileth Hernández Luna

## Contenido del repositorio

```
Sistema-Bancario/
├── README.md
├── sistema_bancario.py                Código fuente documentado
├── database/
│   └── schema.sql                     Inicialización de la base de datos
└── docs/
    ├── guia_instalacion.md            Guía de instalación y ejecución desde cero
    ├── manual_usuario.md              Manual de usuario
    └── Evidencia_de_las_pruebas.pdf   Evidencia de las pruebas
```

## Documentación

- [Guía de instalación y ejecución desde cero](docs/guia_instalacion.md)
- [Manual de usuario](docs/manual_usuario.md)
- [Evidencia de las pruebas](docs/Evidencia_de_las_pruebas.pdf)
- [Inicialización de la base de datos](database/schema.sql)

## Diseño del programa

| Clase | Responsabilidad |
|-------|-----------------|
| `BaseDatos` | Acceso a datos: crea las tablas, ejecuta consultas SQL parametrizadas y guarda el saldo y el movimiento en una misma transacción. |
| `Banco` | Reglas bancarias: valida el titular y los importes, abre cuentas, deposita y retira. |
| `Ventana` | Interfaz gráfica con Tkinter: formularios, botones, saldo e historial. |

## Ejecución rápida

Requiere Python 3.10 o superior (Tkinter y SQLite ya vienen incluidos).

```
git clone https://github.com/lizanialuna/Sistema-Bancario.git
cd Sistema-Bancario
python sistema_bancario.py
```

La primera vez, el programa crea automáticamente el archivo `banco.db` con las tablas `cuentas` y `movimientos`. Para reiniciar el sistema desde cero, cierre el programa y borre `banco.db`.

Los pasos detallados, incluida la ejecución en PyCharm, están en la [guía de instalación](docs/guia_instalacion.md).
