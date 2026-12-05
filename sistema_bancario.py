# Sistema bancario de escritorio examen final
# Lizania Yamileth Hernandez Luna


import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


# Acceso a base de datos
class BaseDatos:

    def __init__(self):
        self.conexion = sqlite3.connect("banco.db")
        self.cursor = self.conexion.cursor()
        self.crear_tablas()

    # Creación de tablas
    def crear_tablas(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS cuentas(
                numero TEXT PRIMARY KEY,
                titular TEXT NOT NULL,
                saldo REAL NOT NULL
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS movimientos(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                numero TEXT NOT NULL,
                operacion TEXT NOT NULL,
                importe REAL NOT NULL,
                saldo REAL NOT NULL,
                fecha TEXT NOT NULL
            )
        """)
        self.conexion.commit()

    #creación num de cuenta
    def crear_cuenta(self, titular):
        self.cursor.execute("SELECT MAX(CAST(numero AS INTEGER)) FROM cuentas")
        ultimo = self.cursor.fetchone()[0]
        if ultimo is None:
            ultimo = 0
        numero = str(ultimo + 1).zfill(4)
        self.cursor.execute(
            "INSERT INTO cuentas VALUES (?, ?, ?)",
            (numero, titular, 0.0)
        )
        self.conexion.commit()
        return numero

   #Busca la cuenta si existe
    def buscar_cuenta(self, numero):
        self.cursor.execute(
            "SELECT numero, titular, saldo FROM cuentas WHERE numero = ?",
            (numero,)
        )
        return self.cursor.fetchone()

    # Actualiza el saldo
    def guardar_movimiento(self, numero, operacion, importe, nuevo_saldo):
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
        try:

            self.cursor.execute(
                "UPDATE cuentas SET saldo = ? WHERE numero = ?",
                (nuevo_saldo, numero)
            )
            self.cursor.execute(
                """
                INSERT INTO movimientos(numero, operacion, importe, saldo, fecha)
                VALUES (?, ?, ?, ?, ?)
                """,
                (numero, operacion, importe, nuevo_saldo, fecha)
            )
            self.conexion.commit()
        except sqlite3.Error:

            self.conexion.rollback()
            raise

    #  Historial de cuenta
    def obtener_movimientos(self, numero):
        self.cursor.execute(
            """
            SELECT fecha, operacion, importe, saldo
            FROM movimientos
            WHERE numero = ?
            ORDER BY id
            """,
            (numero,)
        )
        return self.cursor.fetchall()

    # Cierra la conexión con la base de datos
    def cerrar(self):
        self.conexion.close()


# Clase con las reglas del banco
class Banco:

    def __init__(self, base_datos):
        self.bd = base_datos

    # Revisa que el importe sea un número positivo
    def validar_importe(self, texto):
        texto = texto.strip().replace("$", "")
        if texto == "":
            raise ValueError("Escriba un importe.")
        if not texto.replace(".", "", 1).isdigit():
            raise ValueError("Importe inválido. Use solo números positivos, por ejemplo 250.50")
        if "." in texto and len(texto.split(".")[1]) > 2:
            raise ValueError("El importe solo puede tener hasta dos decimales.")
        importe = round(float(texto), 2)
        if importe <= 0:
            raise ValueError("El importe debe ser mayor que cero.")
        return importe

    # Valida que el nombre del titular esté completo y crea la cuenta
    def abrir_cuenta(self, titular):
        titular = " ".join(titular.split())
        if titular == "":
            raise ValueError("Escriba el nombre del titular.")
        if len(titular.split()) < 2:
            raise ValueError("El nombre del titular debe estar completo.")
        numero = self.bd.crear_cuenta(titular)
        return self.bd.buscar_cuenta(numero)

    # Busca una cuenta y avisa si el número no existe
    def consultar_cuenta(self, numero):
        numero = numero.strip()
        if numero == "":
            raise ValueError("Escriba el número de cuenta.")
        cuenta = self.bd.buscar_cuenta(numero)
        if cuenta is None:
            raise ValueError("La cuenta " + numero + " no existe.")
        return cuenta

    # Suma el importe al saldo y registra el depósito
    def depositar(self, numero, texto_importe):
        importe = self.validar_importe(texto_importe)
        cuenta = self.consultar_cuenta(numero)
        nuevo_saldo = round(cuenta[2] + importe, 2)
        self.bd.guardar_movimiento(numero, "Depósito", importe, nuevo_saldo)
        return self.bd.buscar_cuenta(numero)

    # Resta el importe al saldo  y registra el retiro
    def retirar(self, numero, texto_importe):
        importe = self.validar_importe(texto_importe)
        cuenta = self.consultar_cuenta(numero)
        saldo = round(cuenta[2], 2)
        if importe > saldo:
            raise ValueError("Saldo insuficiente. Disponible: $" + format(saldo, ",.2f"))
        nuevo_saldo = round(saldo - importe, 2)
        self.bd.guardar_movimiento(numero, "Retiro", importe, nuevo_saldo)
        return self.bd.buscar_cuenta(numero)

    # Regresa los movimientos de la cuenta
    def historial(self, numero):
        return self.bd.obtener_movimientos(numero)


# Clase de la interfaz gráfica
class Ventana:

    def __init__(self, ventana, banco):
        self.ventana = ventana
        self.banco = banco
        # cuenta_actual guarda la cuenta que se está usando (None si no hay ninguna)
        self.cuenta_actual = None

        self.ventana.title("Sistema bancario")
        self.ventana.geometry("870x510")
        self.ventana.config(bg="#F4F6FA")

        # Estilos (colores) de los botones y de la tabla
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("Azul.TButton", background="#22529A", foreground="white",
                         font=("Arial", 10, "bold"), padding=(10, 5),
                         bordercolor="#22529A", lightcolor="#22529A",
                         darkcolor="#22529A", focuscolor="#22529A")
        estilo.map("Azul.TButton",
                   background=[("active", "#22529A"), ("pressed", "#22529A")],
                   foreground=[("active", "white"), ("pressed", "white")],
                   bordercolor=[("active", "#22529A"), ("pressed", "#22529A")],
                   lightcolor=[("active", "#22529A"), ("pressed", "#22529A")],
                   darkcolor=[("active", "#22529A"), ("pressed", "#22529A")])
        estilo.configure("Gris.TButton", background="#F4F6FA", foreground="#16263A",
                         font=("Arial", 10, "bold"), padding=(10, 5),
                         bordercolor="#C3CBDA", lightcolor="#F4F6FA",
                         darkcolor="#F4F6FA", focuscolor="#F4F6FA")
        estilo.map("Gris.TButton",
                   background=[("active", "#F4F6FA"), ("pressed", "#F4F6FA")],
                   foreground=[("active", "#16263A"), ("pressed", "#16263A")],
                   bordercolor=[("active", "#C3CBDA"), ("pressed", "#C3CBDA")],
                   lightcolor=[("active", "#F4F6FA"), ("pressed", "#F4F6FA")],
                   darkcolor=[("active", "#F4F6FA"), ("pressed", "#F4F6FA")])
        estilo.configure("Treeview", rowheight=28, font=("Arial", 10))
        estilo.configure("Treeview.Heading", background="#E1E7F2",
                         font=("Arial", 10, "bold"))

        tk.Label(
            self.ventana, text="Operaciones bancarias",
            font=("Arial", 20, "bold"), bg="#F4F6FA", fg="#16263A"
        ).pack(anchor="w", padx=20, pady=(12, 6))

        # Fila de arriba: abrir cuenta y consultar cuenta
        frame_arriba = tk.Frame(self.ventana, bg="#F4F6FA")
        frame_arriba.pack(fill="x", padx=20)
        frame_arriba.columnconfigure(0, weight=1, uniform="a")
        frame_arriba.columnconfigure(1, weight=1, uniform="a")

        # Cuadro para abrir una cuenta
        frame_abrir = tk.Frame(frame_arriba, bg="white", highlightthickness=1,
                               highlightbackground="#C3CBDA", padx=14, pady=10)
        frame_abrir.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

        tk.Label(frame_abrir, text="Abrir cuenta", font=("Arial", 13, "bold"),
                 bg="white").pack(anchor="w")
        tk.Label(frame_abrir, text="Nombre del titular", bg="white").pack(
            anchor="w", pady=(6, 2))
        self.txt_titular = tk.Entry(frame_abrir, font=("Arial", 11))
        self.txt_titular.pack(fill="x", ipady=3)
        ttk.Button(frame_abrir, text="Crear cuenta", style="Azul.TButton",
                   command=self.crear_cuenta).pack(anchor="w", pady=(8, 0))

        # Cuadro para consultar una cuenta por su número
        frame_consulta = tk.Frame(frame_arriba, bg="white", highlightthickness=1,
                                  highlightbackground="#C3CBDA", padx=14, pady=10)
        frame_consulta.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

        tk.Label(frame_consulta, text="Consultar cuenta", font=("Arial", 13, "bold"),
                 bg="white").pack(anchor="w")
        tk.Label(frame_consulta, text="Número de cuenta", bg="white").pack(
            anchor="w", pady=(6, 2))

        frame_buscar = tk.Frame(frame_consulta, bg="white")
        frame_buscar.pack(fill="x")
        self.txt_cuenta = tk.Entry(frame_buscar, font=("Arial", 11))
        self.txt_cuenta.pack(side="left", fill="x", expand=True, ipady=3)
        self.txt_cuenta.bind("<Return>", lambda e: self.buscar_cuenta())
        ttk.Button(frame_buscar, text="Buscar", style="Gris.TButton",
                   command=self.buscar_cuenta).pack(side="left", padx=(8, 0))

        self.lbl_titular = tk.Label(frame_consulta, text="", bg="white",
                                    font=("Arial", 12, "bold"))
        self.lbl_titular.pack(anchor="w", pady=(8, 0))

        # Cuadro con el saldo, el importe y los botones Depositar y Retirar
        frame_saldo = tk.Frame(self.ventana, bg="white", highlightthickness=1,
                               highlightbackground="#C3CBDA", padx=14, pady=10)
        frame_saldo.pack(fill="x", padx=20, pady=10)

        frame_izq = tk.Frame(frame_saldo, bg="white")
        frame_izq.pack(side="left")
        tk.Label(frame_izq, text="Saldo disponible", bg="white").pack(anchor="w")
        self.lbl_saldo = tk.Label(frame_izq, text="$0.00", bg="white",
                                  font=("Arial", 18, "bold"))
        self.lbl_saldo.pack(anchor="w")

        frame_der = tk.Frame(frame_saldo, bg="white")
        frame_der.pack(side="left", padx=(40, 0))
        tk.Label(frame_der, text="Importe (MXN)", bg="white").pack(anchor="w")
        frame_importe = tk.Frame(frame_der, bg="white")
        frame_importe.pack(anchor="w")
        self.txt_importe = tk.Entry(frame_importe, font=("Arial", 11), width=22)
        self.txt_importe.pack(side="left", ipady=3)
        ttk.Button(frame_importe, text="Depositar", style="Azul.TButton",
                   command=self.depositar).pack(side="left", padx=(12, 0))
        ttk.Button(frame_importe, text="Retirar", style="Gris.TButton",
                   command=self.retirar).pack(side="left", padx=(8, 0))

        # Tabla con el historial de movimientos
        frame_hist = tk.Frame(self.ventana, bg="white", highlightthickness=1,
                              highlightbackground="#C3CBDA", padx=14, pady=10)
        frame_hist.pack(fill="both", expand=True, padx=20)
        tk.Label(frame_hist, text="Historial de movimientos",
                 font=("Arial", 13, "bold"), bg="white").pack(anchor="w", pady=(0, 6))

        self.tabla = ttk.Treeview(
            frame_hist,
            columns=("fecha", "operacion", "importe", "saldo"),
            show="headings", height=4
        )
        self.tabla.heading("fecha", text="Fecha y hora", anchor="w")
        self.tabla.heading("operacion", text="Operación", anchor="w")
        self.tabla.heading("importe", text="Importe (MXN)", anchor="w")
        self.tabla.heading("saldo", text="Saldo (MXN)", anchor="w")
        self.tabla.column("fecha", width=200, anchor="w")
        self.tabla.column("operacion", width=190, anchor="w")
        self.tabla.column("importe", width=160, anchor="w")
        self.tabla.column("saldo", width=160, anchor="w")

        scroll = ttk.Scrollbar(frame_hist, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll.set)
        self.tabla.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        # Mensaje de estado en la parte de abajo
        self.lbl_estado = tk.Label(self.ventana, text="Listo.", bg="#F4F6FA",
                                   fg="#2E6B4A", anchor="w")
        self.lbl_estado.pack(fill="x", padx=24, pady=8)

        self.ventana.protocol("WM_DELETE_WINDOW", self.salir)

    # Formato de dinero a un número
    def dinero(self, cantidad):
        return "$" + format(cantidad, ",.2f")

    # Muestra un mensaje abajo color verde si la operación fue exitosa y rojo si no se realizó
    def mostrar_estado(self, mensaje, error=False):
        if error:
            self.lbl_estado.config(text=mensaje, fg="#B3261E")
        else:
            self.lbl_estado.config(text=mensaje, fg="#2E6B4A")

    # Actualiza titular, saldo e historial con la cuenta que está seleccionada
    def actualizar_pantalla(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        if self.cuenta_actual is None:
            self.lbl_titular.config(text="")
            self.lbl_saldo.config(text="$0.00")
            return

        self.lbl_titular.config(text="Titular: " + self.cuenta_actual[1])
        self.lbl_saldo.config(text=self.dinero(self.cuenta_actual[2]))

        for mov in self.banco.historial(self.cuenta_actual[0]):
            self.tabla.insert("", tk.END, values=(
                mov[0], mov[1], self.dinero(mov[2]), self.dinero(mov[3])
            ))

    # Botón Crear cuenta
    def crear_cuenta(self):
        try:
            cuenta = self.banco.abrir_cuenta(self.txt_titular.get())
        except ValueError as error:
            self.mostrar_estado(str(error), True)
            messagebox.showwarning("Apertura de cuenta", str(error))
            return
        except sqlite3.Error as error:
            messagebox.showerror("Error", "Error en la base de datos: " + str(error))
            return

        self.cuenta_actual = cuenta
        self.txt_titular.delete(0, tk.END)
        self.txt_cuenta.delete(0, tk.END)
        self.txt_cuenta.insert(0, cuenta[0])
        self.actualizar_pantalla()
        mensaje = "Cuenta " + cuenta[0] + " creada."
        self.mostrar_estado(mensaje)
        messagebox.showinfo("Apertura de cuenta", mensaje)

    # Botón Buscar
    def buscar_cuenta(self):
        try:
            self.cuenta_actual = self.banco.consultar_cuenta(self.txt_cuenta.get())
        except ValueError as error:
            self.cuenta_actual = None
            self.actualizar_pantalla()
            self.mostrar_estado(str(error), True)
            return

        self.actualizar_pantalla()
        self.mostrar_estado("Cuenta " + self.cuenta_actual[0] + " consultada.")

    # Botón Depositar
    def depositar(self):
        if self.cuenta_actual is None:
            self.mostrar_estado("Primero busque o cree una cuenta.", True)
            messagebox.showwarning("Advertencia", "Primero busque o cree una cuenta.")
            return
        try:
            self.cuenta_actual = self.banco.depositar(
                self.cuenta_actual[0], self.txt_importe.get())
        except ValueError as error:
            self.mostrar_estado(str(error), True)
            messagebox.showwarning("Depósito", str(error))
            return
        except sqlite3.Error as error:
            messagebox.showerror("Error", "Error en la base de datos: " + str(error))
            return

        self.txt_importe.delete(0, tk.END)
        self.actualizar_pantalla()
        self.mostrar_estado("Última operación: depósito registrado correctamente.")

    # Botón Retirar
    def retirar(self):
        if self.cuenta_actual is None:
            self.mostrar_estado("Primero busque o cree una cuenta.", True)
            messagebox.showwarning("Advertencia", "Primero busque o cree una cuenta.")
            return
        try:
            self.cuenta_actual = self.banco.retirar(
                self.cuenta_actual[0], self.txt_importe.get())
        except ValueError as error:
            self.mostrar_estado(str(error), True)
            messagebox.showwarning("Retiro", str(error))
            return
        except sqlite3.Error as error:
            messagebox.showerror("Error", "Error en la base de datos: " + str(error))
            return

        self.txt_importe.delete(0, tk.END)
        self.actualizar_pantalla()
        self.mostrar_estado("Última operación: retiro registrado correctamente.")

    # Cierra la base de datos y la ventana al salir del programa
    def salir(self):
        self.banco.bd.cerrar()
        self.ventana.destroy()


#Crean los objetos y se abre la ventana
base_datos = BaseDatos()
banco = Banco(base_datos)

ventana = tk.Tk()
aplicacion = Ventana(ventana, banco)
ventana.mainloop()