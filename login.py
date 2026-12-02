# ==============================================================================
# PROYECTO FINAL MÓDULO 7 (CIB-07): Sistema de Inicio de Sesión (Login)
# Descripción: Interfaz gráfica con validación de credenciales, ocultamiento
#              de contraseña y bloqueo por intentos fallidos.
# ==============================================================================

import tkinter as tk
from tkinter import messagebox

# Base de datos simulada con usuarios válidos y sus contraseñas
USUARIOS_VALIDOS = {
    "admin": "Admin2024!",
    "estudiante": "Ciber123#",
    "invitado": "Seguridad99"
}

# Configuración de seguridad: límite máximo de intentos fallidos permitidos
MAX_INTENTOS = 3
intentos_fallidos = 0


def abrir_ventana_sesion(usuario):
    """Crea la ventana secundaria de bienvenida una vez autenticado el usuario."""
    ventana_principal.withdraw()  # Oculta la ventana de login

    ventana_sesion = tk.Toplevel()
    ventana_sesion.title("Sesión Activa - Sistema Seguro")
    ventana_sesion.geometry("360x220")
    ventana_sesion.resizable(False, False)

    # Mensaje de bienvenida personalizado
    lbl_bienvenida = tk.Label(
        ventana_sesion,
        text=f"¡Bienvenido, {usuario}!",
        font=("Arial", 14, "bold"),
        fg="#1B5E20"
    )
    lbl_bienvenida.pack(pady=(30, 10))

    lbl_estado = tk.Label(
        ventana_sesion,
        text="Has iniciado sesión correctamente en el sistema.",
        font=("Arial", 10)
    )
    lbl_estado.pack(pady=(0, 25))

    def cerrar_sesion():
        """Cierra la sesión activa y regresa a la pantalla inicial de login."""
        ventana_sesion.destroy()
        entrada_usuario.delete(0, tk.END)
        entrada_contrasena.delete(0, tk.END)
        lbl_mensaje.config(text="")
        ventana_principal.deiconify()  # Muestra de nuevo la ventana de login

    # Botón para cerrar la sesión de forma segura
    btn_cerrar = tk.Button(
        ventana_sesion,
        text="Cerrar Sesión",
        font=("Arial", 10, "bold"),
        bg="#C62828",
        fg="white",
        width=16,
        command=cerrar_sesion
    )
    btn_cerrar.pack()

    # Si el usuario cierra la ventana con la 'X', también regresa al login
    ventana_sesion.protocol("WM_DELETE_WINDOW", cerrar_sesion)


def verificar_login():
    """Valida las credenciales ingresadas y gestiona el contador de intentos."""
    global intentos_fallidos

    usuario = entrada_usuario.get().strip()
    contrasena = entrada_contrasena.get().strip()

    # Validación de campos vacíos
    if not usuario or not contrasena:
        lbl_mensaje.config(text="Por favor, complete ambos campos.", fg="#E65100")
        return

    # Verificación de usuario y contraseña contra el diccionario permitido
    if usuario in USUARIOS_VALIDOS and USUARIOS_VALIDOS[usuario] == contrasena:
        intentos_fallidos = 0  # Reinicia el contador tras un acceso exitoso
        abrir_ventana_sesion(usuario)
    else:
        intentos_fallidos += 1
        intentos_restantes = MAX_INTENTOS - intentos_fallidos

        # Bloqueo preventivo al alcanzar el límite de intentos fallidos
        if intentos_fallidos >= MAX_INTENTOS:
            lbl_mensaje.config(
                text="Cuenta bloqueada por exceder el límite de intentos.",
                fg="#B71C1C"
            )
            entrada_usuario.config(state="disabled")
            entrada_contrasena.config(state="disabled")
            btn_ingresar.config(state="disabled")
            messagebox.showerror(
                "Acceso Bloqueado",
                "Has superado los 3 intentos permitidos. El sistema ha sido bloqueado."
            )
        else:
            lbl_mensaje.config(
                text=f"Credenciales incorrectas. Intentos restantes: {intentos_restantes}",
                fg="#C62828"
            )


# ==============================================================================
# INTERFAZ GRÁFICA PRINCIPAL (Ventana de Inicio de Sesión)
# ==============================================================================
ventana_principal = tk.Tk()
ventana_principal.title("Inicio de Sesión - CIB-07")
ventana_principal.geometry("380x300")
ventana_principal.resizable(False, False)

# Título principal
lbl_titulo = tk.Label(
    ventana_principal,
    text="Control de Acceso",
    font=("Arial", 16, "bold"),
    fg="#0D47A1"
)
lbl_titulo.pack(pady=(20, 15))

# Campo de Usuario
lbl_usuario = tk.Label(ventana_principal, text="Usuario:", font=("Arial", 10))
lbl_usuario.pack()
entrada_usuario = tk.Entry(ventana_principal, font=("Arial", 11), width=25)
entrada_usuario.pack(pady=(2, 10))

# Campo de Contraseña (oculta los caracteres con asteriscos por seguridad)
lbl_contrasena = tk.Label(ventana_principal, text="Contraseña:", font=("Arial", 10))
lbl_contrasena.pack()
entrada_contrasena = tk.Entry(ventana_principal, font=("Arial", 11), width=25, show="*")
entrada_contrasena.pack(pady=(2, 15))

# Botón de Ingreso
btn_ingresar = tk.Button(
    ventana_principal,
    text="Iniciar Sesión",
    font=("Arial", 11, "bold"),
    bg="#1565C0",
    fg="white",
    width=18,
    command=verificar_login
)
btn_ingresar.pack(pady=(0, 12))

# Etiqueta dinámica para mostrar alertas y mensajes de error
lbl_mensaje = tk.Label(ventana_principal, text="", font=("Arial", 9, "bold"))
lbl_mensaje.pack()

# Inicia el bucle principal de la interfaz gráfica
ventana_principal.mainloop()
