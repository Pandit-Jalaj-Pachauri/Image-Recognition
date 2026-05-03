from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import mysql.connector
import cv2

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "Jalaj$123"
DB_NAME = "face_recognizer"

class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Student Management System")

        # ===== THEME =====
        self.bg_main = "#0D1117"
        self.bg_card = "#161B22"
        self.border = "#30363D"
        self.text = "#C9D1D9"
        self.blue = "#1f6feb"
        self.green = "#238636"
        self.red = "#da3633"

        self.root.configure(bg=self.bg_main)

        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TEntry",
    fieldbackground="#0D1117",
    foreground="white",
    insertcolor="white",
    padding=5)

        style.map("TEntry",
            foreground=[("focus", "white")],
            fieldbackground=[("!disabled", "#0D1117")]
        )

        style.configure("TCombobox",
            fieldbackground="#0D1117",
            background="#0D1117",
            foreground="white",
            arrowcolor="white"
        )

        style.map("TCombobox",
            fieldbackground=[("readonly", "#0D1117")],
            foreground=[("readonly", "white")]
        )
        self.root.option_add("*TCombobox*Listbox.foreground", "black")
        self.root.option_add("*TCombobox*Listbox.background", "white")

        style.configure("Treeview",
            background=self.bg_card,
            foreground=self.text,
            fieldbackground=self.bg_card,
            rowheight=28)

        style.map("Treeview", background=[("selected", self.blue)])

        # BUTTON STYLE
        def btn(name, bg):
            style.configure(name, background=bg, foreground="white",
                            font=("Segoe UI", 10, "bold"), padding=6)

        btn("Green.TButton", self.green)
        btn("Blue.TButton", self.blue)
        btn("Red.TButton", self.red)
        btn("Gray.TButton", "#30363D")

        # VARIABLES
        self.var_dep=StringVar()
        self.var_course=StringVar()
        self.var_year=StringVar()
        self.var_semester=StringVar()
        self.var_std_id=StringVar()
        self.var_std_name=StringVar()
        self.var_div=StringVar()
        self.var_roll=StringVar()
        self.var_gender=StringVar()
        self.var_dob=StringVar()
        self.var_email=StringVar()
        self.var_phone=StringVar()
        self.var_address=StringVar()
        self.var_teacher=StringVar()
        self.var_search_by = StringVar()
        self.var_search_txt = StringVar()
        self.var_radio1 = StringVar()

        # HEADER
        Label(self.root,text="STUDENT MANAGEMENT SYSTEM",
              font=("Segoe UI", 28, "bold"),
              bg=self.bg_main, fg=self.blue).pack(fill=X,pady=10)

        main = Frame(self.root, bg=self.bg_main)
        main.place(x=10,y=70,width=1500,height=700)

        # ================= LEFT =================
        left = Frame(main, bg=self.bg_card, highlightbackground=self.border, highlightthickness=1)
        left.place(x=10,y=10,width=740,height=670)

        Label(left,text="Student Details",font=("Segoe UI",14,"bold"),
              bg=self.bg_card,fg=self.text).pack(anchor="w",padx=10,pady=10)

        course = Frame(left,bg=self.bg_card)
        course.pack(padx=10,pady=5)

        # DROPDOWNS (FIXED)
        dep = ttk.Combobox(course,textvariable=self.var_dep,
                           values=("Select Department","CSE","IT","Mechanical","Civil"),
                           state="readonly",width=18)
        dep.current(0)
        dep.grid(row=0,column=1,padx=5)

        ttk.Label(course,text="Department").grid(row=0,column=0)

        course_c = ttk.Combobox(course,textvariable=self.var_course,
                                values=("Select Course","B.Tech","B.Sc","Diploma"),
                                state="readonly",width=18)
        course_c.current(0)
        course_c.grid(row=0,column=3,padx=5)

        ttk.Label(course,text="Course").grid(row=0,column=2)

        year = ttk.Combobox(course,textvariable=self.var_year,
                            values=("Select Year","1","2","3","4"),
                            state="readonly",width=18)
        year.current(0)
        year.grid(row=1,column=1,padx=5)

        ttk.Label(course,text="Year").grid(row=1,column=0)

        sem = ttk.Combobox(course,textvariable=self.var_semester,
                           values=("Select Semester","1","2","3","4","5","6","7","8"),
                           state="readonly",width=18)
        sem.current(0)
        sem.grid(row=1,column=3,padx=5)

        ttk.Label(course,text="Semester").grid(row=1,column=2)

        # FORM
        form = Frame(left,bg=self.bg_card)
        form.pack(padx=10,pady=10)

        labels = ["ID","Name","Roll","Division","Gender","DOB","Email","Phone","Address","Teacher"]
        vars = [self.var_std_id,self.var_std_name,self.var_roll,self.var_div,self.var_gender,
                self.var_dob,self.var_email,self.var_phone,self.var_address,self.var_teacher]

        for i in range(len(labels)):
            Label(form,text=labels[i],bg=self.bg_card,fg=self.text).grid(row=i,column=0,sticky="w",pady=5)

            if labels[i]=="Division":
                box=ttk.Combobox(form,textvariable=vars[i],
                                 values=("Select Section","A","B","C","D"),state="readonly")
                box.current(0)
                box.grid(row=i,column=1)

            elif labels[i]=="Gender":
                box=ttk.Combobox(form,textvariable=vars[i],
                                 values=("Select Gender","Male","Female","Other"),state="readonly")
                box.current(0)
                box.grid(row=i,column=1)

            else:
                ttk.Entry(form,textvariable=vars[i]).grid(row=i,column=1)

        # BUTTONS
        btnf = Frame(left,bg=self.bg_card)
        btnf.pack(pady=10)

        ttk.Button(btnf,text="Save",command=self.add_data,style="Green.TButton").grid(row=0,column=0,padx=5)
        ttk.Button(btnf,text="Update",command=self.update_data,style="Blue.TButton").grid(row=0,column=1,padx=5)
        ttk.Button(btnf,text="Delete",command=self.delete_data,style="Red.TButton").grid(row=0,column=2,padx=5)
        ttk.Button(btnf,text="Reset",command=self.reset_data,style="Gray.TButton").grid(row=0,column=3,padx=5)

        ttk.Button(left,text="Take Photo Sample",command=self.generate_dataset,style="Green.TButton").pack(pady=5)
        ttk.Button(left,text="Update Photo Sample",command=self.generate_dataset,style="Blue.TButton").pack(pady=5)

        # ================= RIGHT =================
        right = Frame(main,bg=self.bg_card,highlightbackground=self.border,highlightthickness=1)
        right.place(x=760,y=10,width=720,height=670)

        Label(right,text="Records",font=("Segoe UI",14,"bold"),
              bg=self.bg_card,fg=self.text).pack(anchor="w",padx=10,pady=10)

        search = Frame(right,bg=self.bg_card)
        search.pack()

        sbox=ttk.Combobox(search,textvariable=self.var_search_by,
                          values=("Select By","Roll No","Phone No"),
                          state="readonly")
        sbox.current(0)
        sbox.grid(row=0,column=0,padx=5)

        ttk.Entry(search,textvariable=self.var_search_txt).grid(row=0,column=1,padx=5)

        ttk.Button(search,text="Search",command=self.search_data,style="Blue.TButton").grid(row=0,column=2,padx=5)
        ttk.Button(search,text="Show All",command=self.fetch_data,style="Green.TButton").grid(row=0,column=3,padx=5)

        table_frame=Frame(right,bg=self.bg_card)
        table_frame.pack(fill=BOTH,expand=1,padx=10,pady=10)

        scroll=Scrollbar(table_frame)
        scroll.pack(side=RIGHT,fill=Y)

        self.student_table=ttk.Treeview(table_frame,
            columns=("dep","course","year","sem","id","name","div","roll","gender","dob","email","phone","address","teacher","photo"),
            yscrollcommand=scroll.set)

        scroll.config(command=self.student_table.yview)

        for col in self.student_table["columns"]:
            self.student_table.heading(col,text=col.upper())
            self.student_table.column(col,width=100)

        self.student_table["show"]="headings"
        self.student_table.pack(fill=BOTH,expand=1)

        self.student_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()

    # ================ FUNCTIONS====================
    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
            messagebox.showerror("Error","All Fields are required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="Jalaj$123",database="face_recognizer")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(self.var_dep.get(),self.var_course.get(),self.var_year.get(),self.var_semester.get(),self.var_std_id.get(),self.var_std_name.get(),self.var_div.get(),self.var_roll.get(),self.var_gender.get(),self.var_dob.get(),self.var_email.get(),self.var_phone.get(),self.var_address.get(),self.var_teacher.get(),self.var_radio1.get()))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Saved Successfully",parent=self.root)

            except Exception as es:
                messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)

    # ===================Fetch Data===================
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Jalaj$123",database="face_recognizer")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from student")
        data=my_cursor.fetchall()

        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END,values=i)
            conn.commit()
        conn.close()


    # ====================Get Cursor===================
    def get_cursor(self,event=""):
        cursor_focus=self.student_table.focus()
        content=self.student_table.item(cursor_focus)
        data=content["values"]

        if data:
            self.var_dep.set(data[0])
            self.var_course.set(data[1])
            self.var_year.set(data[2])
            self.var_semester.set(data[3])
            self.var_std_id.set(data[4])
            self.var_std_name.set(data[5])
            self.var_div.set(data[6])
            self.var_roll.set(data[7])
            self.var_gender.set(data[8])
            self.var_dob.set(data[9])
            self.var_email.set(data[10])
            self.var_phone.set(data[11])
            self.var_address.set(data[12])
            self.var_teacher.set(data[13])
            self.var_radio1.set(data[14])


    # ===================Update Function====================
    def update_data(self):
        if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
            messagebox.showerror("Error","All Fields are required",parent=self.root)

        else:
            try:
                update=messagebox.askyesno("Update","Do you want to update the details",parent=self.root)
                if update>0:
                    conn=mysql.connector.connect(host="localhost",username="root",password="Jalaj$123",database="face_recognizer")
                    my_cursor=conn.cursor()
                    my_cursor.execute("update student set Dep=%s,Course=%s,Year=%s,Semester=%s,Name=%s,Division=%s,Roll=%s,Gender=%s,Dob=%s,Email=%s,Phone=%s,Address=%s,Teacher=%s,PhotoSample=%s where Student_id=%s",(
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_std_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get(),
                        self.var_std_id.get()
                    ))
                else:
                    if not update:
                        return
                messagebox.showinfo("Success","Student details successfully updated",parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()
            except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)




    # =================Delete Function=================
    def delete_data(self):
        if self.var_std_id.get()=="":
            messagebox.showerror("Error","Student id is required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("Delete Details","Do you want to delete the details",parent=self.root)
                if delete>0:
                    conn=mysql.connector.connect(host="localhost",username="root",password="Jalaj$123",database="face_recognizer")
                    my_cursor=conn.cursor()
                    sql="delete from student where Student_id=%s"
                    val=(self.var_std_id.get(),)
                    my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Data Deleted Successfully",parent=self.root)

            except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)


    # ===================Reset Function====================
    def reset_data(self):
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Semester")
        self.var_std_id.set("")
        self.var_std_name.set("")
        self.var_div.set("Select Section")
        self.var_roll.set("")
        self.var_gender.set("Select Gender")
        self.var_dob.set("")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_address.set("")
        self.var_teacher.set("")
        self.var_radio1.set("")

    # ============Generate Dataset or Take Photo Sample===========
    def generate_dataset(self):
        if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
            messagebox.showerror("Error","All Fields are required",parent=self.root)

        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="Jalaj$123",database="face_recognizer")
                my_cursor=conn.cursor()
                my_cursor.execute("select * from student")
                myresult=my_cursor.fetchall()
                # id=0
                # for x in myresult:
                #     id=id+1
                id=self.var_std_id.get()
                my_cursor.execute("update student set Dep=%s,Course=%s,Year=%s,Semester=%s,Name=%s,Division=%s,Roll=%s,Gender=%s,Dob=%s,Email=%s,Phone=%s,Address=%s,Teacher=%s,PhotoSample=%s where Student_id=%s",(
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_std_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get(),
                        # self.var_std_id.get()==id+1
                        self.var_std_id.get()
                    ))
                conn.commit()
                self.fetch_data()
                self.reset_data()
                conn.close()

                # =============Load Frontal Face from opencv===========
                face_classifier=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

                def face_cropped(img):
                    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
                    faces=face_classifier.detectMultiScale(gray,1.3,8)
                    # scaling factor=1.3
                    # minimum neighbour=5

                    for (x,y,w,h) in faces:
                        face_cropped=img[y:y+h,x:x+w]
                        return face_cropped
                    
                cap=cv2.VideoCapture(0)
                img_id=0
                while True:
                    ret,my_frame=cap.read()
                    if face_cropped(my_frame) is not None:
                        img_id=img_id+1
                        face=cv2.resize(face_cropped(my_frame),(450,450))
                        face=cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
                        # file_name_path="/Users/jalajpachauri/Documents/data/user."+str(id)+"."+str(img_id)+".jpg"
                        file_name_path=f"/Users/jalajpachauri/Documents/data/user.{id}.{img_id}.jpg"
                        cv2.imwrite(file_name_path,face)
                        cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)
                        cv2.imshow("Cropped Faces",face)

                    if cv2.waitKey(1)==13 or int(img_id)==100:
                        break
                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Result","Dataset generation completed")

            except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)

    # ===================Right Search Button====================
    def search_data(self):
        if self.var_search_by.get()=="Select By" or self.var_search_txt.get()=="":
            messagebox.showerror("Error","Please select search option and enter value",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="Jalaj$123",database="face_recognizer")
                my_cursor=conn.cursor()

                # map UI value to database column
                column = ""
                if self.var_search_by.get() == "Roll No":
                    column = "Roll"
                elif self.var_search_by.get() == "Phone No":
                    column = "Phone"

                query = f"SELECT * FROM student WHERE {column} LIKE %s"
                value = "%" + self.var_search_txt.get() + "%"

                my_cursor.execute(query,(value,))
                rows = my_cursor.fetchall()

                if len(rows)!=0:
                    self.student_table.delete(*self.student_table.get_children())
                    for i in rows:
                        self.student_table.insert("",END,values=i)

                conn.close()

            except Exception as es:
                messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)










if __name__ == "__main__":
    root=Tk()
    obj=Student(root)
    root.mainloop()