🛠️ Developer's Sandbox Utility

Your personal desktop automation and development Swiss Army knife! **Developer's Sandbox Utility** is a modular Python desktop application built with **CustomTkinter** for the Graphical User Interface (GUI). It is specifically designed as a suite of productivity tools to simplify daily security auditing, media downloading, and file management tasks.

This project was engineered using an incremental, highly modular development approach. The visual interface and backend logic are completely separated into independent tab files (`tabs`), seamlessly connected using an object-oriented shared state pattern.

---

## 🚀 Key Modules Included

The suite features 3 highly functional tools accessible via a modern, smooth tabbed interface:

### 1. 🔐 Password Audit
An interactive security scanner tailored for corporate environments.
* **Contextual Filters:** Analyzes passwords in real time to detect forbidden or compromised enterprise data patterns.
* **Dynamic Sanitization:** Guarantees that empty, unstable, or dangerous inputs are safely caught before processing.

### 2. 📥 Media Downloader
A web asset extractor that automates fetching direct multimedia resources.
* **URL Sanitization:** Dynamically strips tracking parameters or database queries (such as dynamic Unsplash tokens like `?q=80&w=434...`) via advanced string splitting.
* **Extension Validation:** Inspects and secures genuine formats (`.png`, `.jpg`, `.jpeg`, `.gif`, `.svg`) before making network requests, safeguarding the OS from corrupted files or malware.
* **Secure Network Flow:** Implements robust exception handling using the `requests` library and safe binary stream writing using `with open(..., "wb")`.

### 3. 📂 Folder Organizer
An automated file manager capable of cleaning up chaotic directories in milliseconds.
* **Symmetrical UI Layout:** Elements interact dynamically, shifting button states (from `disabled` to `normal`) and adapting label names only when a valid system path is locked in.
* **Dictionary Mapping:** Categorizes files instantly using an extension mapping engine and smoothly distributes them into organized folders:
  * 📁 `Images` (`.png`, `.jpg`, `.jpeg`, `.gif`)
  * 📁 `Documents` (`.pdf`, `.docx`, `.xlsx`, `.txt`)
  * 📁 `Compressed files` (`.zip`, `.rar`)
  * 📁 `Others` (Any unrecognized file type)
* **Safe Directory Migration:** Utilizes native `os.path` and `shutil.move` logic to dynamically create directories on demand (`os.makedirs`) and relocate items without storage corruption risk.

---

## 🏗️ Project Architecture

The codebase strictly adheres to **Object-Oriented Programming (OOP)** and clean code principles, avoiding unreadable monolithic files:

```text
DeveloperSandbox/
│
├── main.py                    # Main window setup, CustomTkinter initialization, and Tab routing
├── tab_password.py            # Password Audit GUI and backend logic
├── tab_image_downloader.py    # Media Downloader GUI and download engine
├── tab_organizer.py           # Folder Organizer GUI and file sorting engine
└── requirements.txt           # Official project dependencies
💡 The Core Design Pattern: The entire application leverages a "shared backpack" architecture where the main application instances (app_instance) hold the shared state. Independent tab modules store inputs and directory routes directly inside this backpack, allowing the backend engines to cleanly retrieve the data without losing states along the way.

🛠️ Installation and Setup
Clone or save the project into your local development environment.

Install the official dependencies using your terminal inside your active virtual environment (.venv):

Bash
pip install -r requirements.txt
Launch the application:

Bash
python main.py
⚙️ Technical Environment Requirements (requirements.txt)
The project functions beautifully out-of-the-box using Python's native standard libraries alongside the following external packages:

customtkinter (For the modern UI widgets and native operating system Dark Mode styling)

requests (For web handshakes and handling incoming binary data streams)

Developed with 💻, ☕ and Python. Downloads folder officially tamed!