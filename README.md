# Sistema bancario de escritorio

Examen final práctico: aplicación de escritorio en **Python, Tkinter y SQLite** que permite abrir una cuenta, depositar, retirar y consultar el historial de movimientos. Todos los datos son ficticios.

**Alumno:** Lizania Yamileth Hernández Luna

## Contenido del repositorio

```
Sistema-Bancario/
├── README.md
├── sistema_bancario.py                
├── database/
│   └── schema.sql                     
└── docs/
    ├── guia_instalacion.md            
    ├── manual_usuario.md              
    └── Evidencia_de_las_pruebas.pdf   
```

## Documentación

- [Guía de instalación y ejecución desde cero](docs/guia_instalacion.md)
- [Manual de usuario](docs/manual_usuario.md)
- [Evidencia de las pruebas]([docs/Evidencia_de_las_pruebas.pdf](https://github.com/lizanialuna/Sistema-Bancario/blob/main/docs/manual_usuario.md))
- [Inicialización de la base de datos](database/schema.sql)



## Ejecución rápida

Requiere Python 3.10 o superior 

```
git clone https://github.com/lizanialuna/Sistema-Bancario.git
cd Sistema-Bancario
python sistema_bancario.py
```

La primera vez, el programa crea automáticamente el archivo `banco.db` con las tablas `cuentas` y `movimientos`. Para reiniciar el sistema desde cero, cierre el programa y borre `banco.db`.

Los pasos detallados, incluida la ejecución en PyCharm, están en la [guía de instalación](docs/guia_instalacion.md).
