from tkinter import filedialog

import customtkinter as ctk
import os
import requests

# =========================================================================
# PESTAÑA 2: DESCARGADOR DE IMAGENES EN LINEA
# =========================================================================
#

def setup_image_downloader_tab(app_instance,tab):
    """Configura los elementos visuales dentro del tab provisto."""
    # Guardamos referencias en la app principal para poder leer los inputs luego
    app_instance.dir_output = ""
    app_instance.image_url = ""

    # Caja para url
    app_instance.image_url_lbl = ctk.CTkLabel(tab,text="Image url")
    app_instance.image_url_lbl.grid(column=0,row=0,sticky="W")

    app_instance.image_url_entry = ctk.CTkEntry(tab,width=300,placeholder_text="Image url")
    app_instance.image_url_entry.grid(column=1,row=0,padx=10,pady=0)

    # Ubicacion para guardar
    app_instance.image_path_lbl = ctk.CTkLabel(tab,text="Image path:")
    app_instance.image_path_lbl.grid(column=0,row=1,sticky="W")
    # Este botón llamará a la función que abre la ventana flotante
    app_instance.select_dir_btn = ctk.CTkButton(tab,text="Select directory",command=lambda: open_file_directory(app_instance))

    app_instance.select_dir_btn.grid(column=1,row=1,padx=10,pady=10,sticky="W")

    # Caja para nombrar imagen
    app_instance.image_name_lbl = ctk.CTkLabel(tab,text="Image name:")
    app_instance.image_name_lbl.grid(column=0,row=2,sticky="W")
    app_instance.image_name_entry = ctk.CTkEntry(tab,width=200,placeholder_text="Image name")
    app_instance.image_name_entry.grid(column=1,row=2,sticky="W")

    # Botón de descarga real (Fila 3)
    app_instance.download_btn = ctk.CTkButton(
        tab,
        text="Download Image",
        fg_color="#2fa572",  # Un color verde coqueto de éxito
        command=lambda: download_image(app_instance)
    )
    app_instance.download_btn.grid(column=1, row=3, padx=10, pady=15, sticky="W")

def open_file_directory(app_instance):
    # Esto abre la ventana nativa de Windows/Mac para elegir carpeta
    path = filedialog.askdirectory()

    if path:
        app_instance.dir_output = path
        print(f"Directory: {app_instance.dir_output}")
        app_instance.dir_output=path
        app_instance.select_dir_btn.configure(text=f"Folder: ...{path[-15:]}")



def get_image_extension(app_instance)->str|None:
    """Limpia la url ingresada por el usuario"""
    extensions: list[str] = [".png", ".jpg", ".jpeg", ".gif", ".svg"]

    #  Limpiamos la url, para eliminar posibles parametros
    clean_url = app_instance.image_url_entry.get().split("?")[0]

    # Verificamos que la extension sea valida
    for extension in extensions:
        if clean_url.lower().endswith(extension):
            return extension

    return None

def download_image(app_instance):
    url = app_instance.image_url_entry.get().strip()
    folder = app_instance.dir_output
    name = app_instance.image_name_entry.get().strip()

    # Validaciones básicas de flojera (que no falte nada)
    if not url or not folder or not name:
        print("❌ Error: You need to fill in some fields or select a folder.")
        return

    # 1. ¿Existe la carpeta realmente en la computadora?
    if not os.path.exists(folder):
        print("❌ Error: The selected folder no longer exists.")
        return

    # 2. Conseguimos la extensión con tu función
    extension = get_image_extension(app_instance)
    if not extension:
        print("❌ Error: The URL does not have a valid image extension (.png, .jpg, etc.).")
        return

    # 3. Construimos la ruta final completa
    # Ejemplo: "C:/Descargas" + "/" + "mi_perrito" + ".jpg"
    ruta_final = os.path.join(folder, f"{name}{extension}")

    # 4. Descarga real con requests
    try:
        print("📥 Downloading image...")
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            with open(ruta_final, "wb") as f:
                f.write(response.content)
            print(f"✅ ¡Success! Image saved at: {ruta_final}")
        else:
            print(f"❌ Server error: Code {response.status_code}")
    except Exception as e:
        print(f"❌ Error connecting to the internet: {e}")
