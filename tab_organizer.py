from tkinter import filedialog
import customtkinter as ctk
import os
import shutil

# =========================================================================
# PESTAÑA 3: ORGANIZADOR DE ARCHIVOS
# =========================================================================
#

def setup_organization_tab(app_instance,tab):
    app_instance.organize_dir = ""

    #Caja para seleccionar folder
    app_instance.select_folder_lbl=ctk.CTkLabel(tab,text="Choose a directory")
    app_instance.select_folder_lbl.grid(column=0,row=0,sticky="W",padx=10,pady=10)
    app_instance.select_folder_btn = ctk.CTkButton(tab,text="Open",command=lambda: open_file_explorer(app_instance))
    app_instance.select_folder_btn.grid(column=1,row=0,sticky="W",padx=10,pady=10)

    #Boton que ejecuta el ordenaiento
    app_instance.sort_folders_btn = ctk.CTkButton(tab,text="Sort",fg_color="#a855f7", state="disabled",command=lambda: organize_files(app_instance))
    app_instance.sort_folders_btn.grid(column=1,row=1,sticky="W",padx=15,pady=10)

def open_file_explorer(app_instance):
    path = filedialog.askdirectory()

    if path:
        print(f"Opening {path}")
        app_instance.organize_dir=path

        # Le cambiamos el texto al botón para que el usuario vea que sí se guardó
        app_instance.select_folder_btn.configure(text=f"Folder: ...{path[-12:]}")

        # Activamos el boton de ordenar
        app_instance.sort_folders_btn.configure(state="normal")
    else:
        print("Folder not found")



def organize_files(app_instance):
    folder = app_instance.organize_dir

    # 1. Validación de seguridad básica
    if not folder or not os.path.exists(folder):
        print("❌ Error: Folder not valid.")
        return

    # 2. Mapa simple de extensiones
    extension_map = {
        ".jpg": "Images",
        ".jpeg": "Images",
        ".png": "Images",
        ".gif": "Images",
        ".pdf": "Documents",
        ".docx": "Documents",
        ".xlsx": "Documents",
        ".txt": "Documents",
        ".zip": "Compressed files",
    }

    print(f"📂 Scanning Folder: {folder}")

    # 3. Iteramos sobre los archivos sueltos
    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)

        # Si es una carpeta, la ignoramos para no mover carpetas dentro de carpetas
        if os.path.isdir(file_path):
            continue

        # Separamos el nombre de la extensión (ej: 'reporte' y '.pdf')
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        # Decidimos el destino basado en nuestro mapa
        if ext in extension_map:
            target_folder = extension_map[ext]
        else:
            target_folder = "Others"

        # 4. Creamos la subcarpeta destino si no existe todavía
        target_path = os.path.join(folder, target_folder)
        if not os.path.exists(target_path):
            os.makedirs(target_path)

        # 5. Movemos el archivo a su nueva sección
        new_file_path = os.path.join(target_path, filename)
        shutil.move(file_path, new_file_path)
        print(f"🚚 Moved: {filename} -> {target_folder}/")

    print("✅ ¡Organization successfully completed!")