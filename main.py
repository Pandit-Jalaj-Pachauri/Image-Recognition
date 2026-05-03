import customtkinter as ctk
from tkinter import Toplevel, messagebox
from student1 import Student
import os
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendance
from developer import Developer
from help import Help
import numpy as np
import sounddevice as sd
import threading
from time import strftime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1200x750")
        self.root.title("AI Face Recognition System")

        # ================= HEADER =================
        header = ctk.CTkFrame(root, height=60, corner_radius=0)
        header.pack(fill="x")

        title = ctk.CTkLabel(
            header,
            text="AI Face Recognition Dashboard",
            font=("Segoe UI", 22, "bold")
        )
        title.pack(side="left", padx=20)

        self.time_label = ctk.CTkLabel(header, font=("Segoe UI", 16))
        self.time_label.pack(side="right", padx=20)
        self.update_time()

        # ================= MAIN =================
        main = ctk.CTkFrame(root)
        main.pack(fill="both", expand=True)

        # ================= SIDEBAR =================
        sidebar = ctk.CTkFrame(main, width=220, corner_radius=0)
        sidebar.pack(side="left", fill="y")

        menu = [
            ("👤 Students", self.student_details),
            ("🎥 Detect Face", self.face_data),
            ("📊 Attendance", self.attendance_data),
            ("⚙️ Train Model", self.train_data),
            ("🖼️ Photos", self.open_img),
            ("💻 Developer", self.developer_data),
            ("❓ Help", self.help_data),
            ("🚪 Exit", self.exitNow),
        ]

        for text, cmd in menu:
            btn = ctk.CTkButton(
                sidebar,
                text=text,
                command=cmd,
                height=45,
                corner_radius=10,
                fg_color="transparent",
                hover_color="#2563eb",
                anchor="w"
            )
            btn.pack(fill="x", pady=5, padx=10)

        # ================= DASHBOARD =================
        dashboard = ctk.CTkFrame(main)
        dashboard.pack(fill="both", expand=True, padx=20, pady=20)

        heading = ctk.CTkLabel(
            dashboard,
            text="Dashboard",
            font=("Segoe UI", 26, "bold")
        )
        heading.pack(anchor="w", pady=10)
        start_btn = ctk.CTkButton(
            dashboard,
            text="▶ Start Attendance (Ultrasonic)",
            command=self.start_attendance,
            height=40,
            fg_color="green"
        )
        start_btn.pack(pady=10)

        # ================= CARDS =================
        cards_frame = ctk.CTkFrame(dashboard, fg_color="transparent")
        cards_frame.pack()

        cards = [
            ("Students", self.student_details),
            ("Face Detection", self.face_data),
            ("Attendance", self.attendance_data),
            ("Train AI", self.train_data),
            ("Photos", self.open_img),
            ("Developer", self.developer_data),
        ]

        for i, (text, cmd) in enumerate(cards):
            card = ctk.CTkFrame(
                cards_frame,
                width=220,
                height=140,
                corner_radius=15
            )
            card.grid(row=i//3, column=i%3, padx=20, pady=20)
            card.grid_propagate(False)

            label = ctk.CTkLabel(
                card,
                text=text,
                font=("Segoe UI", 16, "bold")
            )
            label.place(relx=0.5, rely=0.4, anchor="center")

            btn = ctk.CTkButton(
                card,
                text="Open",
                command=cmd,
                width=100,
                height=30,
                corner_radius=8
            )
            btn.place(relx=0.5, rely=0.7, anchor="center")

    # ================= TIME =================
    def update_time(self):
        time_string = strftime('%I:%M:%S %p')
        self.time_label.configure(text=time_string)
        self.time_label.after(1000, self.update_time)

    # ================= FUNCTIONS =================
    def open_img(self):
        os.system("open /Users/jalajpachauri/Documents/data")

    def exitNow(self):
        self.exitNow = messagebox.askyesno(
            "Exit",
            "Are you sure you want to exit?",
            parent=self.root
        )
        if self.exitNow:
            self.root.destroy()

    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)

    def face_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    def attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)

    def developer_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Developer(self.new_window)

    def help_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Help(self.new_window)

    def play_ultrasonic(self):
        fs = 44100
        duration = 10
        frequency = 15000  # adjust if needed

        t = np.linspace(0, duration, int(fs * duration), False)
        signal = 0.5 * np.sin(2 * np.pi * frequency * t)

        sd.play(signal, fs)
        sd.wait()

    # run in separate thread (VERY IMPORTANT)
    def start_attendance(self):
        threading.Thread(target=self.play_ultrasonic).start()



if __name__ == "__main__":
    root = ctk.CTk()
    obj = Face_Recognition_System(root)
    root.mainloop()