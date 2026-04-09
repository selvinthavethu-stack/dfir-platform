import tkinter as tk
from detector import detect_threat
from responder import isolate_system
from forensics import take_snapshot, collect_logs, create_investigation_env

def run_dfir():
    if detect_threat():
        isolate_system()
        take_snapshot()
        collect_logs()
        create_investigation_env()
        result = "⚠️ Threat detected and handled!"
    else:
        result = "✅ System is safe"

    output_label.config(text=result)

# Create window
window = tk.Tk()
window.title("DFIR Automation System")
window.geometry("400x300")

title = tk.Label(window, text="DFIR Platform", font=("Arial", 16))
title.pack(pady=20)

run_button = tk.Button(window, text="Run DFIR Scan", command=run_dfir)
run_button.pack(pady=10)

output_label = tk.Label(window, text="", font=("Arial", 12))
output_label.pack(pady=20)

window.mainloop()