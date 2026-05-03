from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np


class Train:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Training Section")

        # =======================Design===============================
        # ================= Background =================
        self.root.configure(bg="#0d1117")

        # ================= Title =================
        title_lbl = Label(
            self.root,
            text="FACE RECOGNITION TRAINING",
            font=("Segoe UI", 34, "bold"),
            bg="#0d1117",
            fg="#58a6ff"
        )
        title_lbl.pack(pady=40)
        # ================= Main Frame =================
        main_frame = Frame(self.root, bg="#0d1117")
        main_frame.pack()

        # ================= Shadow Frame =================
        shadow_frame = Frame(
            main_frame,
            bg="#010409"
        )
        shadow_frame.pack(pady=20)
        # ================= Card Frame =================
        train_card = Frame(
            shadow_frame,
            bg="#0a0f14",   # darker than before
            highlightbackground="#30363d",
            highlightthickness=1
        )
        train_card.pack(padx=5, pady=5, ipadx=120, ipady=70)

        # ================= Heading =================
        heading = Label(
            train_card,
            text="Dataset Training",
            font=("Segoe UI",26,"bold"),
            bg="#0a0f14",
            fg="#58a6ff"
        )
        heading.pack(pady=(0,20))
        # ================= Description =================
        desc = Label(
            train_card,
            text="Train the face recognition classifier using the captured dataset.\n"
                 "This process converts stored images into a trained AI recognition model.",
            font=("Segoe UI", 14),
            bg="#161b22",
            fg="#8b949e",
            justify="center"
        )
        desc.pack(pady=10)

        # ================= Divider =================
        divider = Frame(
            train_card,
            bg="#30363d",
            height=1,
            width=500
        )
        divider.pack(pady=25)

        # =================Train Button=================
        train_btn = Label(
            train_card,
            text="START TRAINING",
            font=("Segoe UI", 18, "bold"),
            bg="#58a6ff",
            fg="black",
            padx=42,
            pady=14,
            cursor="hand2",
            bd=1,
            relief="solid",
            highlightbackground="#30363d"
        )
        train_btn.pack(pady=20)

        # =================Hover Effects=================
        def on_enter(e):
            train_btn.config(
                bg="#388bfd",                 
                highlightbackground="#58a6ff"
            )

        def on_leave(e):
            train_btn.config(
                bg="#58a6ff",
                highlightbackground="#30363d"
            )

# ================= Click Effects =================
        def on_press(e):
            train_btn.config(
                bg="#1a5fd0",   # darker press
                padx=40,        # slight shrink effect
                pady=12
            )

        def on_release(e):
            train_btn.config(
                bg="#388bfd",
                padx=42,
                pady=14
            )
            self.train_classifier()

        # ================= Bind Events =================
        train_btn.bind("<Enter>", on_enter)
        train_btn.bind("<Leave>", on_leave)
        train_btn.bind("<ButtonPress-1>", on_press)
        train_btn.bind("<ButtonRelease-1>", on_release)

        # ================= Status =================
        status_lbl = Label(
            train_card,
            text="System Ready",
            font=("Segoe UI", 12),
            bg="#161b22",
            fg="#58a6ff"
        )
        status_lbl.pack(pady=(25,0))




        # ===============================================================

        # title_lbl=Label(self.root,text="TRAIN DATASET",font=("times new roman",35,"bold"),bg="white",fg="black")
        # title_lbl.place(x=0,y=0,width=1530,height=45)

        # img_top=Image.open("/Users/jalajpachauri/Downloads/college_images/facialrecognition.png")
        # img_top = img_top.resize((1500, 325), Image.Resampling.LANCZOS)
        # self.photoimg_top=ImageTk.PhotoImage(img_top)

        # f_lbl=Label(self.root,image=self.photoimg_top)
        # f_lbl.place(x=0,y=46,width=1500,height=325)

        # # Button
        # b1_1=Button(self.root,text="TRAIN DATA",command=self.train_classifier,cursor="hand2",font=("times new roman",35,"bold"),bg="blue",fg="black")
        # b1_1.place(x=0,y=326,width=1500,height=80)

        # img_bottom=Image.open("/Users/jalajpachauri/Downloads/college_images/2-AI-invades-automobile-industry-in-2019.jpeg")
        # img_bottom = img_bottom.resize((1500, 400), Image.Resampling.LANCZOS)
        # self.photoimg_bottom=ImageTk.PhotoImage(img_bottom)

        # f_lbl=Label(self.root,image=self.photoimg_bottom)
        # f_lbl.place(x=0,y=406,width=1500,height=400)


    # ==================LBPH==================
    def train_classifier(self):
        data_dir=("/Users/jalajpachauri/Documents/data/")
        path=[os.path.join(data_dir,file) for file in os.listdir(data_dir) if 
        file.endswith(('.jpg','.jpeg','.png'))]

        faces=[]
        ids=[]

        for image in path:
            img=Image.open(image).convert('L')   #  Gray scale image 
            imageNp=np.array(img,'uint8')
            id=int(os.path.split(image)[1].split('.')[1])

            faces.append(imageNp)
            ids.append(id)
            cv2.imshow("Training",imageNp)
            cv2.waitKey(1)==13
        ids=np.array(ids)

    # ===============Train the classifier and save============
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces,ids)
        clf.write("classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result","Dataset training completed",parent=self.root)





















if __name__ == "__main__":
    root=Tk()
    obj=Train(root)
    root.mainloop()