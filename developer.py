from tkinter import *
from PIL import Image, ImageTk
import mysql.connector
import cv2
from time import strftime


# ============Database Configuration===========
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "Jalaj$123"
DB_NAME = "face_recognizer"


class Developer:

    def __init__(self,root):

        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Developer Corner")
        self.root.configure(bg="#0d1117")

        # ============clock=================
        self.clock = Label(self.root,
                        font=("times new roman",12,"bold"),
                        bg="#161b22",
                        fg="white")

        self.clock.place(x=1320,y=760)
        self.update_time()

        # ===== Header =====
        header=Label(self.root,
                     text="PROJECT DEVELOPMENT TEAM",
                     font=("times new roman",32,"bold"),
                     bg="#0d1117",
                     fg="#58a6ff")
        header.pack(pady=20)

        # ===== Main Container =====
        container=Frame(self.root,bg="#161b22")
        container.place(x=200,y=120,width=1100,height=520)


        # ================= Sidebar =================

        sidebar=Frame(container,bg="#0d1117",bd=2,relief=RIDGE)
        sidebar.place(x=0,y=0,width=320,height=520)

        # Developer Image
        img=Image.open("/Users/jalajpachauri/Downloads/college_images/capybara.jpg")
        img=img.resize((160,160),Image.Resampling.LANCZOS)
        self.dev_img=ImageTk.PhotoImage(img)

        img_lbl=Label(sidebar,image=self.dev_img,bg="#0d1117")
        img_lbl.place(x=80,y=40)

        # Name
        name_lbl=Label(sidebar,
                       text="Jalaj Pachauri",
                       font=("times new roman",16,"bold"),
                       bg="#0d1117",
                       fg="white")
        name_lbl.place(x=75,y=270)

        # Role
        role_lbl=Label(sidebar,
                       text="Team Lead & Lead Developer:",
                       font=("times new roman",14),
                       bg="#0d1117",
                       fg="#58a6ff")
        role_lbl.place(x=75,y=250)

        # Project Name
        project_lbl=Label(sidebar,
                          text="Face Recognition Attendance System",
                          font=("times new roman",14),
                          bg="#0d1117",
                          fg="gray",
                          justify=CENTER)
        project_lbl.place(x=50,y=320)


        # ================= Right Panel =================

        content = Frame(container,bg="#161b22")
        content.place(x=320,y=0,width=780,height=520)

        # ============= lines ===============
        line = Frame(content,
             bg="#30363d",
             height=2,
             width=700)

        line.place(x=40,y=240)


        # Project Title
        project_title=Label(content,
                            text="Face Recognition Attendance System",
                            font=("times new roman",24,"bold"),
                            bg="#161b22",
                            fg="#58a6ff")
        project_title.place(x=40,y=30)

        divider=Frame(content,bg="#30363d",height=2,width=700)
        divider.place(x=40,y=80)


        # Description
        desc_title=Label(content,
                         text="Project Description",
                         font=("times new roman",19,"bold"),
                         bg="#161b22",
                         fg="#58a6ff")
        desc_title.place(x=40,y=100)

        desc=Label(content,
                   text="This project implements an automated attendance system using face recognition technology.\n"
                        "It detects and identifies faces in real time and records attendance using a database.\n",
                   font=("times new roman",16),
                   bg="#161b22",
                   fg="lightgray",
                   justify=LEFT)
        desc.place(x=40,y=140)


        # ===== Team Section =====

        team_title = Label(content,
                           text="Project Team",
                           font=("times new roman",18,"bold"),
                           bg="#161b22",
                           fg="#58a6ff")
        team_title.place(x=40,y=210)

        # ============Line ===========
        team_line = Frame(content,
                  bg="#30363d",
                  height=2,
                  width=700)
        team_line.place(x=40,y=240)


        # ===== Cards =====

        # Your Card
        self.create_card(content,40,250,
                         "Team Lead & Lead Developer",
                         "Jalaj Pachauri",
                         "Project Architecture & Implementation")

        # Other 5 members
        self.create_card(content,40,330,
                         "Backend Developer",
                         "________________",
                         "Server Logic")

        self.create_card(content,380,330,
                         "Computer Vision Engineer",
                         "________________",
                         "Face Recognition Model")

        self.create_card(content,40,410,
                         "Database Administrator",
                         "________________",
                         "MySQL Management")

        self.create_card(content,380,410,
                         "UI/UX Designer",
                         "________________",
                         "Interface Design")

        self.create_card(content,380,250,
                         "Testing & QA",
                         "________________",
                         "System Testing")


        # Footer
        footer=Label(self.root,
                     text="Built with Python and Computer Vision",
                     font=("times new roman",12,"italic"),
                     bg="#0d1117",
                     fg="gray")
        footer.pack(side=BOTTOM,pady=15)
    
    # ==========status bar ==============
        self.status = Label(self.root,
                            text="Face Recognition Attendance System  |  System Running",
                            font=("times new roman",12),
                            bg="#161b22",
                            fg="lightgray",
                            anchor=W)

        self.status.pack(side=BOTTOM,fill=X)



    # ================= Card Function =================

    def create_card(self,parent,x,y,role,name,desc):

        card = Frame(parent,
             bg="#21262d",
             width=300,
             height=85,
             bd=0,
             highlightbackground="#30363d",
             highlightthickness=1)

        card.place(x=x,y=y)

        role_lbl = Label(card,
                 text=role,
                 font=("times new roman",14,"bold"),
                 bg="#21262d",
                 fg="#58a6ff")
        role_lbl.place(x=10,y=5)

        name_lbl = Label(card,
                         text=name,
                         font=("times new roman",13),
                         bg="#21262d",
                         fg="lightgray")
        name_lbl.place(x=10,y=28)

        desc_lbl = Label(card,
                         text=desc,
                         font=("times new roman",10),
                         bg="#21262d",
                         fg="gray")
        desc_lbl.place(x=10,y=50)
        
        role_lbl.place(x=15,y=8)
        name_lbl.place(x=15,y=32)
        desc_lbl.place(x=15,y=55)


        # Hover Effect
        def on_enter(e):
            card.config(bg="#30363d")

        def on_leave(e):
            card.config(bg="#21262d")

        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)
    
    def update_time(self):
        time_string = strftime('%H:%M:%S %p')
        self.clock.config(text=time_string)
        self.clock.after(1000,self.update_time)


if __name__ == "__main__":

    root=Tk()
    obj=Developer(root)
    root.mainloop()