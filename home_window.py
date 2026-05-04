from tkinter import *
from PIL import Image, ImageTk
from Student_window import Student
import os
from Train import Train
from face_recognizere import Face_Recognition
from attendance import Attendance
from developer import Developer
from help import Help
from tkinter import messagebox

class Face_detection_system:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1200x750")
        self.root.title("Face Recognition System")

        # ---------- Background image ----------
        bg_img = Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\bg.jpeg")
        bg_img = bg_img.resize((1200,750), Image.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(bg_img)

        bg_label = Label(self.root, image=self.bg_photo)
        bg_label.place(x=0, y=0, width=1200, height=750)

        # ---------- Title on background ----------
        title_lbl = Label(
            bg_label,
            text="Face Recognition System Software",
            font=("Times New Roman", 35, "bold"),
            bg="black",
            fg="red"
        )
        title_lbl.place(x=0, y=30, width=1200, height=60)

        # ---------- Student button image ----------
        student_img = Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\Student Details.jpeg")
        student_img = student_img.resize((220,220), Image.LANCZOS)
        self.student_photo = ImageTk.PhotoImage(student_img)

        # Student details
        b1 = Button(bg_label, image=self.student_photo,command=self.Stuent_details, cursor="hand2")
        b1.place(x=64, y=120, width=220, height=200)
        b1_text = Button(
            bg_label,
            text="Student Details",
            command=self.Stuent_details,
            cursor="hand2",
            font=("Times New Roman", 15, "bold"),
            bg="black",
            fg="red"
        )
        b1_text.place(x=64, y=300, width=220, height=30)

        # face detector
        FD_img=Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\Face detector.jpeg")
        FD_img=FD_img.resize((220,220),Image.LANCZOS)
        self.FD_photo=ImageTk.PhotoImage(FD_img)
        b2 = Button(bg_label,command=self.face_data, image=self.FD_photo, cursor="hand2")
        b2.place(x=348, y=120, width=220, height=200)
        b2_text=Button(
            bg_label,
            text="Face Detector",
            command=self.face_data,
            cursor="hand2",
            font=("Times New Roman",15,"bold"),
            bg="black",
            fg="red"
        )
        b2_text.place(x=348,y=300,width=220,height=30)

        #Attendance
        Attendance_img=Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\Attendance.jpeg")
        Attendance_img=Attendance_img.resize((220,220),Image.LANCZOS)
        self.Attendance_photo=ImageTk.PhotoImage(Attendance_img)
        b3=Button(bg_label, image=self.Attendance_photo,cursor="hand2",command=self.attendance_data)
        b3.place(x=632,y=120,width=220,height=200)
        b3_text=Button(
            bg_label,
            text="Attendance",
            cursor="hand2",
            command=self.attendance_data,
            font=("Times New Roman",15,"bold"),
            bg="black",
            fg="red"
        )
        b3_text.place(x=632,y=300,width=220,height=30)

        #Help Desk
        Attendance_img=Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\help.jpeg")
        Attendance_img=Attendance_img.resize((220,220),Image.LANCZOS)
        self.Attendance_phioto=ImageTk.PhotoImage(Attendance_img)
        b4=Button(bg_label, image=self.Attendance_phioto,command=self.Help_data,cursor="hand2")
        b4.place(x=916,y=120,width=220, height=200)
        b4_text=Button(
            bg_label,
            text="Help",
            cursor="Hand2",
            command=self.Help_data,
            font=("Times New Roman",15,"bold"),
            bg="black",
            fg="red"
        )
        b4_text.place(x=916,y=300,width=220,height=30)

        #Train Data
        Train_img=Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\train data.jpeg")
        Train_img=Train_img.resize((220,220),Image.LANCZOS)
        self.Train_photo=ImageTk.PhotoImage(Train_img)
        b5=Button(bg_label,command=self.train_data,image=self.Train_photo,cursor="hand2")
        b5.place(x=64,y=370,width=220,height=200)
        b5_text=Button(
            bg_label,
            text="Train Data",
            command=self.train_data,
            cursor="hand2",
            font=("Times New Roman",15,"bold"),
            bg="black",
            fg="red"
        )
        b5_text.place(x=64,y=550,width=220,height=30)

        #Photos
        Photo_img=Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\Photos.jpeg")
        Photo_img=Photo_img.resize((220,220),Image.LANCZOS)
        self.Photo_photo=ImageTk.PhotoImage(Photo_img)
        b6=Button(bg_label,image=self.Photo_photo,cursor="hand2",command=self.open_img)
        b6.place(x=348,y=370,width=220,height=200)
        b6_text=Button(
            bg_label,
            text="Photos",
            cursor="hand2",
            command=self.open_img,
            font=("Times New Roman",15,"bold"),
            bg="black",
            fg="red"
        )
        b6_text.place(x=348,y=550,width=220,height=30)

        #developer
        dev_img=Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\dev.jpeg")
        dev_img=dev_img.resize((220,220),Image.LANCZOS)
        self.Dev_photo=ImageTk.PhotoImage(dev_img)
        b7=Button(bg_label,image=self.Dev_photo,command=self.Developer_data,cursor="hand2")
        b7.place(x=632,y=370,width=220,height=200)
        b7_text=Button(
            bg_label,
            text="Developer",
            cursor="hand2",
            command=self.Developer_data,
            font=("Times New Roman",15,"bold"),
            bg="black",
            fg="red"
        )
        b7_text.place(x=632,y=550,width=220,height=30)

        #exit
        Exit_img=Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\exit.png")
        Exit_img=Exit_img.resize((220,220),Image.LANCZOS)
        self.Exit_photo=ImageTk.PhotoImage(Exit_img)
        b8=Button(bg_label,image=self.Exit_photo,command=self.exit_btn,cursor="hand2")
        b8.place(x=916,y=370,width=220,height=200)
        b8_text=Button(
            bg_label,
            text="Exit",
            command=self.exit_btn,
            font=("Times New Roman",15,"bold"),
            bg="black",
            fg="red"
        )
        b8_text.place(x=916,y=550,width=220,height=30)

    def Stuent_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Student(self.new_window)


    def open_img(self):
        os.startfile("data")

    
    def train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Train(self.new_window)

    
    def face_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Face_Recognition(self.new_window)
    

    def attendance_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Attendance(self.new_window)
    
    def Developer_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Developer(self.new_window)

    def Help_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Help(self.new_window)

    def exit_btn(self):
        result = messagebox.askyesno("Face Recognition", "Are you sure you want to exit?")
        if result:
            self.root.destroy()

if __name__ == "__main__":
    root = Tk()
    obj = Face_detection_system(root)
    root.mainloop()
