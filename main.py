# main.py
import customtkinter as ctk
# Importamos tu nuevo archivo modular
import tab_password
import tab_image_downloader
import tab_organizer

class DeveloperSuite:
    def __init__(self):
        self.window = ctk.CTk()
        self.window.title("The Developer's Sandbox Utility")
        self.window.geometry("600x450")
        self.window.resizable(False, False)

        # Sistema de pestañas
        self.tabview = ctk.CTkTabview(self.window, width=560, height=410)
        self.tabview.pack(padx=20, pady=20)

        self.tabview.add("🔒 Password Audit")
        self.tabview.add("📸 Media Downloader")
        self.tabview.add("📂 Folder Organizer")

        # ¡Soldadura limpia! Llamamos a la función de tu archivo externo
        tab_pass = self.tabview.tab("🔒 Password Audit")
        tab_password.setup_password_tab(self, tab_pass)

        # Las otras pestañas (que harás más adelante)
        tab_downloader = self.tabview.tab("📸 Media Downloader")
        tab_image_downloader.setup_image_downloader_tab(self, tab_downloader)

        tab_sort = self.tabview.tab("📂 Folder Organizer")
        tab_organizer.setup_organization_tab(self, tab_sort)

    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    app = DeveloperSuite()
    app.run()