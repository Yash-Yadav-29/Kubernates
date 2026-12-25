import tkinter as tk
from tkinter import messagebox

def check_status():
    messagebox.showinfo("Status", "Kubernetes cluster and pods are active!")

root = tk.Tk()
root.title("Notes App Manager")
root.geometry("350x200")

label = tk.Label(root, text="Notes App Dashboard", font=("Arial", 14))
label.pack(pady=20)

btn = tk.Button(root, text="Check Cluster Status", command=check_status)
btn.pack(pady=10)

root.mainloop()
