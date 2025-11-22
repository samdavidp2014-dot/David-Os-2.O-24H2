import tkinter as tk
from tkinter import filedialog, messagebox
import time
import os

# === Setup Save Folder ===
save_folder = "david_os_files"
os.makedirs(save_folder, exist_ok=True)

# === Desktop Launcher ===
def launch_desktop():
    root = tk.Tk()
    root.title("David OS 2.0")
    root.attributes("-fullscreen", True)

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    # === Background ===
    bg = tk.Canvas(root)
    bg.pack(fill="both", expand=True)
    bg.create_rectangle(0, 0, screen_width, screen_height, fill="#1e3c72")
    name_text = bg.create_text(screen_width//2, screen_height//2 - 100,
                               text="David OS 2.0", font=("Segoe UI", 40, "bold"), fill="white")

    # === Taskbar ===
    taskbar = tk.Frame(root, bg="#333", height=40)
    taskbar.place(x=0, y=screen_height - 40, width=screen_width)

    # === Clock ===
    def update_clock():
        current_time = time.strftime("%H:%M:%S")
        clock_label.config(text=current_time)
        root.after(1000, update_clock)

    clock_label = tk.Label(taskbar, bg="#333", fg="white", font=("Segoe UI", 10))
    clock_label.place(x=screen_width - 80, y=10)
    update_clock()

    # === App Launchers ===
    def open_notepad():
        pad = tk.Toplevel(root)
        pad.title("Notepad")
        pad.geometry("400x300")
        pad.configure(bg="#222")
        text_area = tk.Text(pad, wrap="word", font=("Segoe UI", 12), bg="#fff", fg="#000")
        text_area.pack(expand=True, fill="both")

        def save_file():
            file_path = filedialog.asksaveasfilename(initialdir=save_folder,
                                                     defaultextension=".txt",
                                                     filetypes=[("Text Files", "*.txt")])
            if file_path:
                with open(file_path, "w") as file:
                    file.write(text_area.get("1.0", tk.END))
                messagebox.showinfo("Saved", f"File saved to:\n{file_path}")

        tk.Button(pad, text="Save", command=save_file, bg="#444", fg="white").pack(side="bottom", fill="x")

    def open_calculator():
        calc = tk.Toplevel(root)
        calc.title("Calculator")
        calc.geometry("250x300")
        calc.configure(bg="#222")
        expr = ""
        def press(num):
            nonlocal expr
            expr += str(num)
            equation.set(expr)

        def equalpress():
            nonlocal expr
            try:
                total = str(eval(expr))
                equation.set(total)
                expr = total
            except:
                equation.set("Error")
                expr = ""

        def clear():
            nonlocal expr
            expr = ""
            equation.set("")

        equation = tk.StringVar()
        entry = tk.Entry(calc, textvariable=equation, font=("Segoe UI", 14), bd=5, relief="ridge")
        entry.grid(row=0, column=0, columnspan=4, ipadx=5, ipady=5)

        buttons = [
            ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
            ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
            ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
            ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
        ]

        for (text, row, col) in buttons:
            action = lambda x=text: press(x) if x != '=' else equalpress()
            tk.Button(calc, text=text, command=action, width=5, height=2, font=("Segoe UI", 12)).grid(row=row, column=col)

        tk.Button(calc, text='C', command=clear, width=22, height=2, font=("Segoe UI", 12)).grid(row=5, column=0, columnspan=4)

    def open_file_explorer():
        explorer = tk.Toplevel(root)
        explorer.title("File Explorer")
        explorer.geometry("300x300")
        explorer.configure(bg="#222")
        tk.Label(explorer, text="Saved Files", bg="#222", fg="white", font=("Segoe UI", 12)).pack(pady=5)
        file_list = tk.Listbox(explorer, bg="#fff", fg="#000", font=("Segoe UI", 10))
        file_list.pack(fill="both", expand=True)

        for file in os.listdir(save_folder):
            if file.endswith(".txt"):
                file_list.insert(tk.END, file)

        def open_selected_file():
            selected = file_list.get(tk.ACTIVE)
            if selected:
                with open(os.path.join(save_folder, selected), "r") as f:
                    content = f.read()
                viewer = tk.Toplevel(explorer)
                viewer.title(selected)
                viewer.geometry("300x200")
                text = tk.Text(viewer, wrap="word", font=("Segoe UI", 10), bg="#fff", fg="#000")
                text.insert("1.0", content)
                text.pack(expand=True, fill="both")

        tk.Button(explorer, text="Open", command=open_selected_file, bg="#444", fg="white").pack(fill="x")

    def open_settings():
        settings = tk.Toplevel(root)
        settings.title("User Settings")
        settings.geometry("300x250")
        settings.configure(bg="#222")
        tk.Label(settings, text="User Settings", font=("Segoe UI", 14), bg="#222", fg="white").pack(pady=10)
        tk.Label(settings, text="PC Name:", bg="#222", fg="white").pack()
        pcname_entry = tk.Entry(settings, font=("Segoe UI", 12))
        pcname_entry.pack()

        def apply_pcname():
            new_name = pcname_entry.get()
            if new_name:
                bg.itemconfig(name_text, text=new_name + " - David OS 2.0")

        tk.Button(settings, text="Apply Name", command=apply_pcname, bg="#444", fg="white").pack(pady=5)

        def show_os_details():
            messagebox.showinfo("OS Details", "David OS 2.0\nDeveloper: Sam\nBuild: 2025.10.21\nLocation: Omalur, TN")

        tk.Button(settings, text="View OS Details", command=show_os_details, bg="#444", fg="white").pack(pady=10)

    def shutdown(): root.destroy()
    def reboot(): messagebox.showinfo("Reboot", "System will reboot... (simulated)")
    def lock(): messagebox.showinfo("Lock", "System locked... (simulated)")
    def sleep(): messagebox.showinfo("Sleep", "System sleeping... (simulated)")

    # === Start Menu ===
    start_menu = tk.Frame(root, bg="#111", width=300, height=350)
    start_menu.place_forget()

    def open_start():
        start_menu.place(x=screen_width//2 - 150, y=screen_height - 400)

    def close_start():
        start_menu.place_forget()

    start_btn = tk.Button(taskbar, text="Start", bg="#444", fg="white", command=open_start)
    start_btn.place(x=screen_width//2 - 30, y=5, width=60, height=30)

    # Search Bar
    search_frame = tk.Frame(start_menu, bg="#111")
    search_frame.pack(pady=10)
    search_entry = tk.Entry(search_frame, font=("Segoe UI", 12), width=25, bg="#222", fg="white", insertbackground="white")
    search_entry.pack()
    underline = tk.Frame(search_frame, bg="purple", height=2, width=200)
    underline.pack(pady=2)

    # Pinned Apps
    pinned_label = tk.Label(start_menu, text="Pinned", font=("Segoe UI", 12, "bold"), bg="#111", fg="white")
    pinned_label.pack(anchor="w", padx=20)

    pinned_frame = tk.Frame(start_menu, bg="#111")
    pinned_frame.pack(pady=5)

    def icon_button(name, command):
        return tk.Button(pinned_frame, text=name, width=10, height=2, bg="#333", fg="white", command=command)

    icon_button("Notepad", open_notepad).grid(row=0, column=0, padx=5, pady=5)
    icon_button("Folder", open_file_explorer).grid(row=0, column=1, padx=5, pady=5)
    icon_button("Calculator", open_calculator).grid(row=1, column=0, padx=5, pady=5)
    icon_button("Settings", open_settings).grid(row=1, column=1, padx=5, pady=5)

    # Divider
    divider = tk.Frame(start_menu, bg="purple", height=2, width=250)
    divider.pack(pady=10)

    # Power Options
    power_frame = tk.Frame(start_menu, bg="#111")
    power_frame.pack(pady=5)

    def power_button(label, command):
        btn = tk.Label(power_frame, text=label, font=("Segoe UI", 12, "bold"), bg="#111", fg="white", cursor="hand2", pady=5)
        btn.pack(anchor="w", padx=20)
        btn.bind("<Button-1>", lambda e: [command(), close_start()])

    power_button("Shutdown", shutdown)
    power_button("Reboot", reboot)
    power_button("Lock", lock)
    power_button("Sleep", sleep)

    # Click outside to close Start Menu
    def click_outside(event):
        if not start_menu.winfo_containing(event.x_root, event.y_root):
            close_start()

    root.bind("<Button-1>", click_outside)

    # === Run Desktop ===
    root.mainloop()

# === Boot Screen ===
boot = tk.Tk()
boot.title("Booting David OS 2.0")
boot.attributes("-fullscreen", True)
boot.configure(bg="#000")

tk.Label(boot, text="DAVID OPERATING SYSTEM", font=("Segoe UI", 40, "bold"), fg="white", bg="#000").pack(pady=200)
tk.Label(boot, text="Loading...", font=("Segoe UI", 20), fg="white", bg="#000").pack()
progress = tk.Label(boot, text="", font=("Segoe UI", 16), fg="lime", bg="#000")
progress.pack(pady=30)

def boot_sequence():
    steps = [
        "Initializing kernel...",
        "Mounting file system...",
        "Launching services...",
        "Loading UI...",
        "Ready."
    ]
    for step in steps:
        progress.config(text=step)
        boot.update()
        time.sleep(1.2)
    boot.destroy()
    launch_desktop()

boot.after(1000, boot_sequence)
boot.mainloop()