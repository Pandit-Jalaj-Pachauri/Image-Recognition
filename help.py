from tkinter import *
from tkinter import ttk

class Help:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Help & Support Center")
        self.root.config(bg="#0d1117")

        # ================= Title =================
        title = Label(self.root, text="Help & Support Center",
                      font=("Segoe UI", 28, "bold"),
                      bg="#0d1117", fg="#c9d1d9")
        title.pack(fill=X, pady=10)

        # ================= Main Frame =================
        main_frame = Frame(self.root, bg="#161b22")
        main_frame.place(x=0, y=70, width=1530, height=720)

        # ================= Banner =================
        banner = Label(main_frame,
                       text="Need Help? Find Guides, FAQs, and Support Below",
                       font=("Segoe UI", 18, "bold"),
                       bg="#21262d",
                       fg="#58a6ff")
        banner.place(x=0, y=0, width=1530, height=60)

        # ================= Card =================
        def modern_card(x, y, title_text, body_text):
            # Shadow
            shadow = Frame(main_frame, bg="#0d1117")
            shadow.place(x=x+3, y=y+3, width=300, height=200)

            # Main card
            card = Frame(main_frame, bg="#21262d", bd=0, relief=FLAT)
            card.place(x=x, y=y, width=300, height=200)

            # Title
            lbl_title = Label(card, text=title_text,
                              font=("Segoe UI", 15, "bold"),
                              bg="#21262d", fg="#58a6ff")
            lbl_title.pack(pady=(20, 10))

            # Body
            lbl_text = Label(card, text=body_text,
                             font=("Segoe UI", 12),
                             bg="#21262d", fg="#c9d1d9",
                             justify=LEFT, wraplength=260)
            lbl_text.pack(padx=15)

            # Hover 
            def on_enter(e):
                card.place_configure(y=y-3)
                card.config(bg="#30363d")
                lbl_title.config(bg="#30363d")
                lbl_text.config(bg="#30363d")

            def on_leave(e):
                card.place_configure(y=y)
                card.config(bg="#21262d")
                lbl_title.config(bg="#21262d")
                lbl_text.config(bg="#21262d")

            card.bind("<Enter>", on_enter)
            card.bind("<Leave>", on_leave)
            lbl_title.bind("<Enter>", on_enter)
            lbl_title.bind("<Leave>", on_leave)
            lbl_text.bind("<Enter>", on_enter)
            lbl_text.bind("<Leave>", on_leave)

        # ================= Cards =================
        modern_card(100, 100, "User Guide",
                    "• Add student details\n"
                    "• Capture face dataset\n"
                    "• Train the model\n"
                    "• Start face recognition\n"
                    "• Attendance saved automatically")

        modern_card(450, 100, "Troubleshooting",
                    "• Ensure camera is working\n"
                    "• Train model after dataset\n"
                    "• Keep good lighting\n"
                    "• Restart system if error occurs")

        modern_card(800, 100, "Tips",
                    "• Capture 100+ face samples\n"
                    "• Face must be clear\n"
                    "• Avoid dark background\n"
                    "• Keep camera steady")

        modern_card(1150, 100, "Contact",
                    "Developer: Jalaj Pachauri\n"
                    "Role: Lead Developer\n\n"
                    "Email: support@attendance.com\n"
                    "Phone: +91 XXXXX XXXXX")

        # =================== FAQ Frame ===================
        faq_frame = Frame(main_frame, bg="#21262d")
        faq_frame.place(x=200, y=330, width=700, height=300)

        Label(faq_frame, text="Frequently Asked Questions",
              font=("Segoe UI", 16, "bold"),
              bg="#21262d", fg="#58a6ff").pack(anchor="w", pady=(0, 10), padx=10)

        self.faq_text = (
            "Q1. Camera not opening?\n"
            "→ Check device camera permissions.\n\n"
            "Q2. Face not detected?\n"
            "→ Capture dataset again with proper lighting.\n\n"
            "Q3. Attendance not saving?\n"
            "→ Check CSV export folder.\n\n"
            "Q4. Training taking long time?\n"
            "→ Reduce dataset size or check CPU usage.\n\n"
            "Q5. How to reset the dataset?\n"
            "→ Delete previous dataset folder and recapture images.\n\n"
            "Q6. Why is recognition slow?\n"
            "→ Ensure CPU usage is low and dataset is not too large.\n\n"
            "Q7. Can I use external camera?\n"
            "→ Yes, configure camera index accordingly.\n"
        )

        # ===================Scrollable Frame===================
        canvas = Canvas(faq_frame, bg="#21262d", highlightthickness=0)
        canvas.pack(side=LEFT, fill=BOTH, expand=1)

        style = ttk.Style()
        style.theme_use('default')
        style.configure("Vertical.TScrollbar",
                        troughcolor="#21262d",   
                        background="#c9d1d9",    
                        bordercolor="#21262d",
                        arrowcolor="#c9d1d9",
                        gripcount=0,
                        relief="flat",
                        thickness=8)             

        scrollbar = ttk.Scrollbar(faq_frame, orient=VERTICAL, command=canvas.yview, style="Vertical.TScrollbar")
        scrollbar.pack(side=RIGHT, fill=Y)

        canvas.configure(yscrollcommand=scrollbar.set)

        scroll_content = Frame(canvas, bg="#21262d")
        canvas.create_window((0, 0), window=scroll_content, anchor="nw")

        def update_scrollregion(event):
            canvas.configure(scrollregion=canvas.bbox("all"))

        scroll_content.bind("<Configure>", update_scrollregion)

        # =================== FAQ Label ===================
        Label(scroll_content, text=self.faq_text, font=("Segoe UI", 12),
              bg="#21262d", fg="#c9d1d9", justify=LEFT, anchor="nw").pack(padx=10, pady=10, fill=BOTH)



        # ================= System Status =================
        status_frame = Frame(main_frame, bg="#21262d")
        status_frame.place(x=950, y=330, width=380, height=200)

        Label(status_frame, text="System Status", font=("Segoe UI", 16, "bold"),
              bg="#21262d", fg="#58a6ff").pack(anchor="w", pady=(10, 10), padx=10)

        Label(status_frame,
              text="✔ Camera Ready\n"
                   "✔ Face Recognition Model Loaded\n"
                   "✔ Attendance Module Active\n"
                   "✔ Database Connected",
              font=("Segoe UI", 12),
              bg="#21262d", fg="#3fb950", justify=LEFT).pack(anchor="w", padx=15)


if __name__ == "__main__":
    root = Tk()
    obj = Help(root)
    root.mainloop()