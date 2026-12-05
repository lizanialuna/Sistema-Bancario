# Guía de instalación y ejecución desde cero

**Examen final práctico.**

**Alumno:** Lizania Yamileth Hernández Luna

## Requisitos

- Windows, macOS o Linux.
- Python 3.10 o superior.
- PyCharm Community (opcional): es un editor para ejecutar el programa sin usar la terminal. Requiere tener Python instalado.

## Instalar Python (Windows)

1. Descargue Python desde https://www.python.org/downloads/
2. Ejecute el instalador y marque la casilla "Add python.exe to PATH" antes de presionar Install Now.
3. Abra una terminal (CMD o PowerShell) y verifique la instalación:

   ```
   python --version
   ```

   Debe mostrar una versión 3.10 o superior.

## Ejecución en PyCharm (opcional)

1. Instale PyCharm Community desde https://www.jetbrains.com/pycharm/download/
2. Descargue el proyecto (ZIP o `git clone`) y extráigalo.
3. En PyCharm, vaya a File → Open y seleccione la carpeta del proyecto.
4. Si PyCharm solicita configurar el intérprete, elija Add New Interpreter → Add Local Interpreter y seleccione un Python 3.10 o superior.
5. Abra el archivo `sistema_bancario.py`, haga clic derecho dentro del código y elija Run 'sistema_bancario', o presione Shift + F10.
6. Se abre la ventana "Sistema bancario". El archivo `banco.db` se crea automáticamente en la carpeta del proyecto.
