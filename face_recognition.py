from tkinter import *
from tkinter import messagebox
import cv2
import os
import numpy as np
import mysql.connector
from datetime import datetime
import sounddevice as sd


class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x500")
        self.root.title("Recognition Section")

        # ================= UI =================
        self.root.configure(bg="#0d1117")

        title_lbl = Label(
            self.root,
            text="AI FACE RECOGNITION",
            font=("Segoe UI", 28, "bold"),
            bg="#0d1117",
            fg="#58a6ff"
        )
        title_lbl.pack(pady=30)

        main_card = Frame(
            self.root,
            bg="#161b22",
            highlightbackground="#30363d",
            highlightthickness=1
        )
        main_card.place(relx=0.5, rely=0.5, anchor="center", width=400, height=250)

        status_lbl = Label(
            main_card,
            text="Status: Idle",
            font=("Segoe UI", 14),
            bg="#161b22",
            fg="#8b949e"
        )
        status_lbl.pack(pady=20)

        # ================= BUTTON =================
        start_btn = Button(
            main_card,
            text="▶ START RECOGNITION",
            command=self.start_detection,
            font=("Segoe UI", 16, "bold"),
            bg="#21262d",
            fg="#58a6ff",
            padx=20,
            pady=10,
            bd=0
        )
        start_btn.pack(pady=20)

    # ================= ULTRASONIC DETECTION =================
    def detect_ultrasonic(self):
        fs = 44100
        duration = 2

        print("Listening for ultrasonic...")

        audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
        sd.wait()

        fft = np.fft.fft(audio.flatten())
        freqs = np.fft.fftfreq(len(fft), 1/fs)

        peak_freq = abs(freqs[np.argmax(np.abs(fft))])

        print("Detected frequency:", peak_freq)

        if 14000 < peak_freq < 16000:
            return True
        return False

    # ================= START DETECTION =================
    def start_detection(self):
        if self.detect_ultrasonic():
            messagebox.showinfo("Success", "Ultrasonic Verified ✅")
            self.face_recog()
        else:
            messagebox.showerror("Error", "You are not in classroom ❌")

    # ================= ATTENDANCE =================
    def mark_attendance(self, i, r, n, d):
        with open("Attendance.csv", "r+", newline="\n") as f:
            myDataList = f.readlines()
            name_list = []

            for line in myDataList:
                entry = line.split(",")
                name_list.append(entry[0])

            if i not in name_list:
                now = datetime.now()
                d1 = now.strftime("%d/%m/%Y")
                dtString = now.strftime("%H:%M:%S")
                f.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")

    # ================= FACE RECOGNITION =================
    def face_recog(self):

        def draw_boundary(img, classifier, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, 1.1, 10)

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)

                id, predict = clf.predict(gray_image[y:y + h, x:x + w])
                confidence = int((100 * (1 - predict / 300)))

                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="Jalaj$123",
                    database="face_recognizer"
                )
                cursor = conn.cursor()

                cursor.execute("SELECT Name FROM student WHERE Student_id=" + str(id))
                n = cursor.fetchone()
                n = "+".join(n) if n else "Unknown"

                cursor.execute("SELECT Roll FROM student WHERE Student_id=" + str(id))
                r = cursor.fetchone()
                r = "+".join(r) if r else "Unknown"

                cursor.execute("SELECT Dep FROM student WHERE Student_id=" + str(id))
                d = cursor.fetchone()
                d = "+".join(d) if d else "Unknown"

                cursor.execute("SELECT Student_id FROM student WHERE Student_id=" + str(id))
                i = cursor.fetchone()
                i = "+".join(i) if i else "Unknown"

                if confidence > 82:
                    cv2.putText(img, f"ID:{i}", (x, y - 80), cv2.FONT_HERSHEY_COMPLEX, 0.7, (255, 255, 255), 2)
                    cv2.putText(img, f"Name:{n}", (x, y - 40), cv2.FONT_HERSHEY_COMPLEX, 0.7, (255, 255, 255), 2)
                    self.mark_attendance(i, r, n, d)
                else:
                    cv2.putText(img, "Unknown", (x, y - 10), cv2.FONT_HERSHEY_COMPLEX, 0.7, (0, 0, 255), 2)

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        cap = cv2.VideoCapture(0)

        while True:
            ret, img = cap.read()
            draw_boundary(img, faceCascade, clf)

            cv2.imshow("Face Recognition (Press Enter to Exit)", img)

            if cv2.waitKey(1) == 13:
                break

        cap.release()
        cv2.destroyAllWindows()


# ================= RUN =================
if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()