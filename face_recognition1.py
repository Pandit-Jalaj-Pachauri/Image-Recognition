from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
from time import strftime
from datetime import datetime
import cv2
import os
import numpy as np
import threading

class Face_Recognition:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Recognition Section")


        # =======================Design================================
                # Background
        self.root.configure(bg="#0d1117")

        # ================= TITLE =================
        title_lbl = Label(
            self.root,
            text="AI FACE RECOGNITION",
            font=("Segoe UI", 36, "bold"),
            bg="#0d1117",
            fg="#58a6ff"
        )
        title_lbl.pack(pady=25)

        # ================= MAIN CARD =================
        main_card = Frame(
            self.root,
            bg="#161b22",
            highlightbackground="#30363d",
            highlightthickness=1
        )
        main_card.place(relx=0.5, rely=0.5, anchor="center", width=550, height=350)

        # ================= SUBTITLE =================
        subtitle = Label(
            main_card,
            text="Ready to scan faces using AI",
            font=("Segoe UI", 17),
            bg="#161b22",
            fg="#58a6ff"
        )
        subtitle.pack(pady=25)

        # ================= STATUS LABEL =================
        status_lbl = Label(
            main_card,
            text="Status: Idle",
            font=("Segoe UI", 14),
            bg="#161b22",
            fg="#8b949e"
        )
        status_lbl.pack(pady=10)

        # ================= LOADING DOTS =================
        loading_lbl = Label(
            main_card,
            text="",
            font=("Segoe UI", 18, "bold"),
            bg="#161b22",
            fg="#58a6ff"
        )
        loading_lbl.pack()


        # ================= BUTTON =================
        b1_1 = Button(
            main_card,
            text="▶ START RECOGNITION",
            command=lambda: run_face_recog(),
            cursor="hand2",
            font=("Segoe UI", 18, "bold"),
            bg="#21262d",
            fg="#58a6ff",
            activebackground="#30363d",
            activeforeground="#ffffff",
            bd=0,
            padx=20,
            pady=10
        )
        b1_1.pack(pady=30)

# ================= HOVER EFFECT =================
        def on_enter(e):
            if b1_1["state"] == "normal":
                b1_1.config(bg="#58a6ff", fg="#0d1117")

        def on_leave(e):
            if b1_1["state"] == "normal":
                b1_1.config(bg="#21262d", fg="#58a6ff")

        b1_1.bind("<Enter>", on_enter)
        b1_1.bind("<Leave>", on_leave)

        # ================= PROCESS FUNCTION =================
        def run_face_recog():
            b1_1.config(state="disabled", text="⏳ SCANNING...")
            status_lbl.config(text="Status: Detecting face...", fg="#58a6ff")
            loading_lbl.config(text="")

            animate_loading(0)

            # Delay slightly so UI updates first
            self.root.after(100, execute_face_recog)


        def execute_face_recog():
            self.face_recog()  # runs in MAIN thread (important!)

            on_recog_complete()


        def on_recog_complete():
            loading_lbl.config(text="")
            status_lbl.config(text="Status: Completed", fg="#3fb950")
            b1_1.config(state="normal", text="▶ START RECOGNITION")

        # ================= LOADING ANIMATION =================
        def animate_loading(count):
            if b1_1["state"] == "disabled":
                dots = "." * (count % 4)
                loading_lbl.config(text=dots)
                self.root.after(400, animate_loading, count + 1)







        # =============================================================

        # title_lbl=Label(self.root,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="black")
        # title_lbl.place(x=0,y=0,width=1530,height=45)

        # # First Image
        # img_top=Image.open("/Users/jalajpachauri/Downloads/college_images/face_detector1.jpg")
        # img_top = img_top.resize((650, 700), Image.Resampling.LANCZOS)
        # self.photoimg_top=ImageTk.PhotoImage(img_top)

        # f_lbl=Label(self.root,image=self.photoimg_top)
        # f_lbl.place(x=0,y=46,width=650,height=700)

        # # Second Image
        # img_bottom=Image.open("/Users/jalajpachauri/Downloads/college_images/facial_recognition_system_identification_digital_id_security_scanning_thinkstock_858236252_3x3-100740902-large.jpg")
        # img_bottom = img_bottom.resize((850, 700), Image.Resampling.LANCZOS)
        # self.photoimg_bottom=ImageTk.PhotoImage(img_bottom)

        # f_lbl=Label(self.root,image=self.photoimg_bottom)
        # f_lbl.place(x=650,y=46,width=850,height=700)

        # # Button
        # b1_1=Button(f_lbl,text="FACE RECOGNITION",command=self.face_recog,cursor="hand2",font=("times new roman",15,"bold"),bg="black",fg="red")
        # b1_1.place(x=300,y=620,width=250,height=50)

    # ===================Attendance=================
    def mark_attendance(self,i,r,n,d):
        with open("Attendance.csv","r+",newline="\n") as f:
            myDataList=f.readlines()
            name_list=[]
            for line in myDataList:
                entry=line.split((","))
                name_list.append(entry[0])
            if((i not in name_list) and (r not in name_list) and (n not in name_list) and (d not in name_list)):
                now=datetime.now()
                d1=now.strftime("%d/%m/%Y")
                dtString=now.strftime("%H:%M:%S")
                f.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")




    # =================Face Recognition=============
    def face_recog(self):
        def draw_boundary(img,classifier,scaleFactor,minNeighbors,color,text,clf):
            gray_image=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            # original
            features=classifier.detectMultiScale(gray_image,scaleFactor,minNeighbors)


            coord=[]

            # conn=mysql.connector.connect(host="localhost",username="root",password="Jalaj$123",database="face_recognizer")
            # my_cursor=conn.cursor()

            for (x,y,w,h) in features:
                # if w<120 or h<120:
                #     continue
                cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
                id,predict=clf.predict(gray_image[y:y+h,x:x+w])

                confidence=int((100*(1-predict/300)))

                conn=mysql.connector.connect(host="localhost",username="root",password="Jalaj$123",database="face_recognizer")
                my_cursor=conn.cursor()

                my_cursor.execute("select Name from student where Student_id="+str(id))
                n=my_cursor.fetchone()
                n = "+".join(n) if n else "None"

                my_cursor.execute("select Roll from student where Student_id="+str(id))
                r=my_cursor.fetchone()
                r = "+".join(r) if r else "None"

                my_cursor.execute("select Dep from student where Student_id="+str(id))
                d=my_cursor.fetchone()
                d = "+".join(d) if d else "None"

                my_cursor.execute("select Student_id from student where Student_id="+str(id))
                i=my_cursor.fetchone()
                i = "+".join(i) if i else "None"

                if confidence>82:
                    cv2.putText(img,f"ID:{i}",(x,y-80),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Roll:{r}",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Name:{n}",(x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Department:{d}",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    self.mark_attendance(i,r,n,d)

                else:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
                    cv2.putText(img,"Unknown Face",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)


                # if confidence > 82:

                #     # ================= WIFI CHECK =================
                #     wifi = get_wifi()
                #     print(wifi)

                #     if wifi != self.allowed_wifi:
                #         cv2.putText(img,"Wrong WiFi ❌",(x,y-130),
                #         cv2.FONT_HERSHEY_COMPLEX,0.8,(0,0,255),3)
                #         continue

                #     # ================= LOCATION CHECK =================
                #     lat, lon, city = get_location()

                #     if lat is None:
                #         cv2.putText(img,"Location Error",(x,y-105),
                #         cv2.FONT_HERSHEY_COMPLEX,0.8,(0,0,255),3)
                #         continue

                #     dist = calculate_distance(lat, lon, self.class_lat, self.class_lon)

                #     if dist > self.allowed_radius:
                #         cv2.putText(img,f"Outside Location ({round(dist,2)} km)",
                #         (x,y-105),cv2.FONT_HERSHEY_COMPLEX,0.7,(0,0,255),2)
                #         continue

                #     # ================= SUCCESS =================
                #     cv2.putText(img,"WiFi OK",(x,y-155),
                #     cv2.FONT_HERSHEY_COMPLEX,0.6,(0,255,0),2)

                #     cv2.putText(img,f"Location OK ({round(dist,2)} km)",
                #     (x,y-130),cv2.FONT_HERSHEY_COMPLEX,0.6,(0,255,0),2)

                #     cv2.putText(img,f"ID:{i}",(x,y-80),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                #     cv2.putText(img,f"Roll:{r}",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                #     cv2.putText(img,f"Name:{n}",(x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                #     cv2.putText(img,f"Department:{d}",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)

                #     self.mark_attendance(i,r,n,d)

                # else:
                #     # ❌ FACE NOT RECOGNIZED
                #     cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
                #     cv2.putText(img,"Unknown Face",(x,y-55),
                #     cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)


                coord=[x,y,w,h]
            return coord
        
        def recognize(img,clf,faceCascade):
            coord=draw_boundary(img,faceCascade,1.1,10,(255,255,255),"Face",clf)
            return img
        
        faceCascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_cap=cv2.VideoCapture(0)

        while True:
            ret,img=video_cap.read()
            img=recognize(img,clf,faceCascade)
            cv2.imshow("Welcome to face recognition system(Press enter to close)",img)

            if cv2.waitKey(1)==13:
                break
        video_cap.release()
        cv2.destroyAllWindows()









if __name__ == "__main__":
    root=Tk()
    obj=Face_Recognition(root)
    root.mainloop()