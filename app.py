import sys
import os
import subprocess
import threading
import winreg
import ctypes
import tkinter as tk
from tkinter import ttk

# --- GARANTIR INSTÂNCIA ÚNICA VIA MUTEX DO WINDOWS ---
MUTEX_NAME = "Global\\Zero1_Activator_SingleInstance_Mutex"
kernel32 = ctypes.windll.kernel32
mutex = kernel32.CreateMutexW(None, False, MUTEX_NAME)
if kernel32.GetLastError() == 183:  # ERROR_ALREADY_EXISTS
    sys.exit(0)

def get_resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

def get_windows_version():
    try:
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows NT\CurrentVersion")
        product_name, _ = winreg.QueryValueEx(key, "ProductName")
        winreg.CloseKey(key)
        return product_name
    except Exception:
        return "Windows (Desconhecido)"

def detect_office():
    # 1. ClickToRun
    c2r_path = r"SOFTWARE\Microsoft\Office\ClickToRun\Configuration"
    try:
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, c2r_path)
        try:
            prod_ids, _ = winreg.QueryValueEx(key, "ProductReleaseIds")
            winreg.CloseKey(key)
            if prod_ids:
                main_id = prod_ids.split(',')[0].replace("Retail", "").replace("Volume", "")
                return f"Microsoft Office ({main_id})"
        except FileNotFoundError:
            winreg.CloseKey(key)
    except FileNotFoundError:
        pass

    # 2. Instalações Tradicionais
    versions = {"16.0": "2016 / 2019 / 2021 / 365", "15.0": "2013", "14.0": "2010", "12.0": "2007"}
    for ver, name in versions.items():
        for base_key in [r"SOFTWARE\Microsoft\Office", r"SOFTWARE\WOW6432Node\Microsoft\Office"]:
            path = f"{base_key}\\{ver}\\Common\\InstallRoot"
            try:
                key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path)
                winreg.CloseKey(key)
                return f"Microsoft Office {name}"
            except FileNotFoundError:
                continue

    return "Office Não Encontrado"

class ActivatorApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Zero 1 - Ativador do Sistema")
        self.geometry("340x270")
        self.resizable(False, False)
        self.configure(bg="#1e1e1e")

        # Ícone da Janela
        icon_path = get_resource_path("logo.ico")
        if os.path.exists(icon_path):
            try:
                self.iconbitmap(icon_path)
            except Exception:
                pass

        # Estilo Escuro da Barra de Progresso
        style = ttk.Style(self)
        style.theme_use('clam')
        style.configure("TProgressbar", thickness=6, troughcolor="#2d2d2d", background="#007acc")

        # Card Container
        card = tk.Frame(self, bg="#252526", highlightbackground="#3e3e42", highlightthickness=1)
        card.pack(fill="x", padx=15, pady=(15, 5))

        # Windows
        tk.Label(card, text="SISTEMA OPERACIONAL", font=("Segoe UI", 8, "bold"), fg="#888888", bg="#252526").pack(anchor="w", padx=12, pady=(10, 2))
        self.lbl_win = tk.Label(card, text=get_windows_version(), font=("Segoe UI", 10, "bold"), fg="#ffffff", bg="#252526", anchor="w")
        self.lbl_win.pack(fill="x", padx=12, pady=(0, 8))

        # Divisor
        tk.Frame(card, height=1, bg="#3e3e42").pack(fill="x", padx=12, pady=2)

        # Office
        tk.Label(card, text="SUÍTE DE ESCRITÓRIO", font=("Segoe UI", 8, "bold"), fg="#888888", bg="#252526").pack(anchor="w", padx=12, pady=(8, 2))
        self.lbl_office = tk.Label(card, text=detect_office(), font=("Segoe UI", 9), fg="#cccccc", bg="#252526", anchor="w")
        self.lbl_office.pack(fill="x", padx=12, pady=(0, 10))

        # Status Geral
        self.lbl_status = tk.Label(self, text="Sistema pronto para ativação", font=("Segoe UI", 9), fg="#aaaaaa", bg="#1e1e1e")
        self.lbl_status.pack(pady=(8, 2))

        # Progress Bar
        self.progress = ttk.Progressbar(self, mode="indeterminate", length=310, style="TProgressbar")

        # Botão Ativar
        self.btn_activate = tk.Button(
            self, text="Ativar Agora", font=("Segoe UI", 10, "bold"),
            bg="#007acc", fg="white", activebackground="#005999", activeforeground="white",
            bd=0, relief="flat", height=2, width=20, cursor="hand2",
            command=self.start_activation_thread
        )
        self.btn_activate.pack(pady=10)

        # Botão Finalizar
        self.btn_close = tk.Button(
            self, text="Finalizar", font=("Segoe UI", 10, "bold"),
            bg="#3e3e42", fg="white", activebackground="#505054", activeforeground="white",
            bd=0, relief="flat", height=2, width=20, cursor="hand2",
            command=self.destroy
        )

    def start_activation_thread(self):
        self.btn_activate.configure(state="disabled", bg="#333333", fg="#666666")
        self.lbl_status.configure(text="Executando ativação, aguarde...", fg="#ffffff")
        self.progress.pack(pady=6)
        self.progress.start(10)

        threading.Thread(target=self.run_activation, daemon=True).start()

    def run_activation(self):
        success = False
        mas_path = get_resource_path("MAS_AIO.cmd")

        try:
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            startupinfo.wShowWindow = subprocess.SW_HIDE

            process = subprocess.run(
                ["cmd.exe", "/c", mas_path, "/Z-Windows", "/Ohook"],
                startupinfo=startupinfo,
                creationflags=subprocess.CREATE_NO_WINDOW
            )

            if process.returncode == 0:
                success = True
        except Exception:
            success = False
        finally:
            self.after(0, self.finish_activation, success)

    def finish_activation(self, success):
        self.progress.stop()
        self.progress.pack_forget()

        if success:
            self.lbl_status.configure(text="✔ Ativação concluída com sucesso!", fg="#2ecc71")
        else:
            self.lbl_status.configure(text="✖ Erro ao executar a ativação.", fg="#e74c3c")

        self.btn_activate.pack_forget()
        self.btn_close.pack(pady=10)

if __name__ == "__main__":
    app = ActivatorApp()
    app.mainloop()
