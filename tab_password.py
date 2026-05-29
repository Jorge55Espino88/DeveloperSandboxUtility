import customtkinter as ctk
import os
# =========================================================================
# PESTAÑA 1: AUDITOR DE CONTRASEÑAS (IMPLEMENTADO)
# =========================================================================
#

def setup_password_tab(app_instance, tab):
    """Configura los elementos visuales dentro del tab provisto."""
    # Guardamos referencias en la app principal para poder leer los inputs luego
    app_instance.company_entry = ctk.CTkEntry(tab, width=200, placeholder_text="e.g., Netflix")
    app_instance.dept_entry = ctk.CTkEntry(tab, width=200, placeholder_text="e.g., IT, Sales")
    app_instance.pass_entry = ctk.CTkEntry(tab, show="*", width=200)

    # Caja de texto tipo consola (guardada en app_instance para actualizarla)
    app_instance.pass_result = ctk.CTkTextbox(tab, width=520, height=140, activate_scrollbars=True)

    # Etiquetas
    ctk.CTkLabel(tab, text="Company Name:").grid(row=0, column=0, padx=15, pady=8, sticky="w")
    app_instance.company_entry.grid(row=0, column=1, padx=15, pady=8, sticky="w")

    ctk.CTkLabel(tab, text="Department:").grid(row=1, column=0, padx=15, pady=8, sticky="w")
    app_instance.dept_entry.grid(row=1, column=1, padx=15, pady=8, sticky="w")

    ctk.CTkLabel(tab, text="Password to Test:").grid(row=2, column=0, padx=15, pady=8, sticky="w")
    app_instance.pass_entry.grid(row=2, column=1, padx=15, pady=8, sticky="w")

    # Botón de disparo (Llama a la función que ahora está en este archivo)
    audit_btn = ctk.CTkButton(
        tab,
        text="Run Security Audit",
        fg_color="#1f538d",
        command=lambda: run_password_audit(app_instance)
    )
    audit_btn.grid(row=3, column=1, padx=15, pady=12, sticky="w")

    app_instance.pass_result.grid(row=4, column=0, columnspan=3, padx=15, pady=10)
    update_audit_output(app_instance, "System ready. Enter credentials above to begin security scan...")


def update_audit_output(app_instance, text: str):
    app_instance.pass_result.configure(state="normal")
    app_instance.pass_result.delete("1.0", "end")
    app_instance.pass_result.insert("1.0", text)
    app_instance.pass_result.configure(state="disabled")


def run_password_audit(app_instance):
    company = app_instance.company_entry.get().strip()
    department = app_instance.dept_entry.get().strip()
    password = app_instance.pass_entry.get().strip()

    if not password or not company or not department:
        update_audit_output(app_instance, "❌ Error: All input fields must be filled before scanning.")
        return

    update_audit_output(app_instance, "🔍 Phase 1: Sanitizing and scanning hacker databases...")
    app_instance.window.update()

    sanitized_password = password.lower()
    sanitized_password = sanitized_password.replace(company.lower(), "<company>")
    sanitized_password = sanitized_password.replace(department.lower(), "<department>")

    dict_file = "corporate_passwords.txt"
    if not os.path.exists(dict_file):
        update_audit_output(app_instance, f"❌ Target Error: File '{dict_file}' not found.")
        return

    found = False
    match_index = 0

    with open(dict_file, "r", encoding="utf-8") as file:
        for index, line in enumerate(file, 1):
            if line.strip().lower() == sanitized_password:
                found = True
                match_index = index
                break

    if found:
        verdict = (
            f"❌ CRITICAL VULNERABILITY DETECTED!\n\n"
            f"The structured pattern of your password matches a known leak.\n"
            f"Database Placement Rank: #{match_index} most common corporate string.\n"
            f"Status: Automated scripts would breach this account in 0.00 seconds."
        )
    else:
        verdict = (
            f"✅ AUDIT PASSED SUCCESSFULLY\n\n"
            f"The password pattern does not match generic corporate leak vectors.\n"
            f"Evaluated String: '{sanitized_password}'\n"
            f"Status: Safe against contextual dictionary attacks."
        )

    update_audit_output(app_instance, verdict)