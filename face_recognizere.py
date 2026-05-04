from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox 
import mysql.connector
import cv2
from time import strftime
from datetime import datetime
from Train import Train
import os
from openpyxl import Workbook, load_workbook


class Face_Recognition:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1200x750+0+0")
        self.root.title("Face Recognition System")
        self.marked_students = set()
        self.load_all_students_to_excel()


        #Title
        title_label=Label(
            self.root,
            text="Face Recognition & Training center",
            font=("Times New Roman",35,"bold"),
            bg="black",
            fg="red"
        )
        title_label.place(x=0,y=20,width=1200,height=60)



        img_top_left=Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\LFimage_face.jpeg")
        img_top_left=img_top_left.resize((600,325),Image.LANCZOS)
        self.left_photo_student=ImageTk.PhotoImage(img_top_left)

        left_f_label=Label(self.root,image=self.left_photo_student)
        left_f_label.place(x=0,y=81,width=600,height=325)


        #button for img 1
        b1_text=Button(
            self.root,
            text="Train Data",
            cursor="hand2",
            command=self.open_train,
            font=("Times New Roman", 15, "bold"),
            bg="black",
            fg="red"
        )
        b1_text.place(x=0, y=406, width=600, height=30)



        img_top_right=Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\RFimage_face.png")
        img_top_right=img_top_right.resize((600,325),Image.LANCZOS)
        self.right_photo_student=ImageTk.PhotoImage(img_top_right)

        right_f_label=Label(self.root,image=self.right_photo_student)
        right_f_label.place(x=601,y=81,width=600,height=325)

        #button for img 2
        b2_text=Button(
            self.root,
            text="Face Recognition",
            cursor="hand2",
            command=self.open_face,
            font=("Times New Roman", 15, "bold"),
            bg="black",
            fg="red"
        )
        b2_text.place(x=601, y=406, width=600, height=30)


        info_frame = Frame(
            self.root,
            bg="black",
            bd=2,
            relief=RIDGE,
            highlightbackground="red",
            highlightthickness=1
        )
        info_frame.place(x=0, y=437, width=1200, height=310)


        title = Label(
            info_frame,
            text="System Instructions",
            font=("Times New Roman", 18, "bold"),
            bg="black",
            fg="red"
        )
        title.place(x=0,y=0,width=1200,height=50)


        info_text = Label(
            info_frame,
            text=(
                "1. Click 'Train Data' to train the system with stored images\n"
                "2. Ensure dataset folder contains proper labeled images\n"
                "3. Click 'Face Recognition' to start live detection\n"
                "4. Recognized faces will be marked automatically in attendance\n"
                "5. Make sure lighting conditions are good for better accuracy"
            ),
            font=("Times New Roman", 13),
            bg="black",
            fg="Red",
            justify=LEFT
        )
        info_text.place(x=0,y=50,width=1200,height=180)


    # mark attendance
    def attendance(self,i,r,n,d):
        file_path = "attendance.csv"

        # create file if not exists
        if not os.path.exists(file_path):
            with open(file_path, "w", newline="\n") as f:
                f.write("ID,Roll,Name,Department,Time,Date,Attendance\n")

        with open(file_path, "r+", newline="\n") as f:
            my_Data_List=f.readlines()
            now = datetime.now()
            d1 = now.strftime("%d/%m/%Y")

            already_marked = False
            last_date = None

            for line in my_Data_List:
                entry = line.split(",")
                if len(entry) > 5:
                    last_date=entry[5]
                    if  entry[0] == i and entry[5] == d1:
                        already_marked = True
                        break
            if last_date and last_date != d1:
                f.writelines("\n")
            if not already_marked:
                dtstring = now.strftime("%H:%M:%S")
                f.writelines(f"\n{i},{r},{n},{d},{dtstring},{d1},Present")

    #face Recognition
    def  face_recog(self):
        conn = mysql.connector.connect(host="localhost", user="root", password="Test@123", database="face_recognition")
        my_cursor = conn.cursor()
        if not os.path.exists("classifier.xml"):
            messagebox.showerror("Error", "Please train data first")
            return
        def draw_boundary(img,classifier,scalefactor,min_neighbours,color,text,clf):
            gray_img=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            features=classifier.detectMultiScale(gray_img,scalefactor,min_neighbours)
            coord=[]
            for (x,y,w,h) in features:
                cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
                id,predict=clf.predict(gray_img[y:y+h,x:x+w])
                confidence=int((100*(1-predict/300)))

                my_cursor.execute("select name from student where student_id="+str(id))
                n=my_cursor.fetchone()
                n="+".join(n)

                my_cursor.execute("select roll from student where student_id="+str(id))
                r=my_cursor.fetchone()
                r="+".join(r)

                my_cursor.execute("select department from student where student_id="+str(id))
                d=my_cursor.fetchone()
                d="+".join(d)

                my_cursor.execute("select student_id from student where student_id="+str(id))
                i=my_cursor.fetchone()
                i="+".join(i)

                if confidence>80:
                    cv2.putText(img,f"id:{i}",(x,y-65),cv2.FONT_HERSHEY_COMPLEX,1,(255,255,255),3)
                    cv2.putText(img,f"Roll:{r}",(x,y-45),cv2.FONT_HERSHEY_COMPLEX,1,(255,255,255),3)
                    cv2.putText(img,f"Name:{n}",(x,y-25),cv2.FONT_HERSHEY_COMPLEX,1,(255,255,255),3)
                    cv2.putText(img,f"Department:{d}",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,1,(255,255,255),3)
                    if i not in self.marked_students:
                        self.attendance(i,r,n,d)
                        self.update_excel(i, r, n, d)
                        self.marked_students.add(i)
                else:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
                    cv2.putText(img,"Unknow Face",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,1,(255,255,255),3)
                coord=[x,y,w,h]
            return coord
            
        def recognise(img,clf,faceCascade):
            draw_boundary(img,faceCascade,1.1,10,(255,25,255),"Face",clf)
            return img
        
        
        faceCascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")
        video_cap=cv2.VideoCapture(0)
        while True:
            ret,img=video_cap.read()
            if not ret:
                break
            img=recognise(img,clf,faceCascade)
            cv2.imshow("Welcome to face recognition",img)

            if cv2.waitKey(1)==13:
                break
        video_cap.release()
        cv2.destroyAllWindows()

    def open_train(self):
        new_window = Toplevel(self.root)
        self.app = Train(new_window)

    def open_face(self):
        self.face_recog()

    def update_excel(self, i, r, n, d):
        file = "attendance.xlsx"

        # Create file if not exists
        if not os.path.exists(file):
            wb = Workbook()
            ws = wb.active
            ws.append(["ID", "Roll", "Name", "Department", "Total Lectures", "Present", "Percentage"])
            wb.save(file)

        wb = load_workbook(file)
        ws = wb.active

        found = False

        for row in ws.iter_rows(min_row=2):
            if str(row[0].value) == str(i):
                total = row[4].value + 1
                present = row[5].value + 1

                row[4].value = total
                row[5].value = present
                row[6].value = round((present / total) * 100, 2)

                found = True
                break

        if not found:
            ws.append([i, r, n, d, 1, 1, 100])

        wb.save(file)
    def load_all_students_to_excel(self):
        file = "attendance.xlsx"

        # create file if not exists
        if not os.path.exists(file):
            wb = Workbook()
            ws = wb.active
            ws.append(["ID", "Roll", "Name", "Department", "Total Lectures", "Present", "Percentage"])
            wb.save(file)

        wb = load_workbook(file)
        ws = wb.active

        # connect DB
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Test@123",
            database="face_recognition"
        )
        cursor = conn.cursor()

        cursor.execute("SELECT student_id, roll, name, department FROM student")
        students = cursor.fetchall()

        existing_ids = set()

        # collect existing IDs from excel
        for row in ws.iter_rows(min_row=2):
            if row[0].value:
                existing_ids.add(str(row[0].value))

        # add missing students
        for student in students:
            sid, roll, name, dept = student
            if str(sid) not in existing_ids:
                ws.append([sid, roll, name, dept, 0, 0, 0])

        wb.save(file)




if __name__=="__main__":
    root=Tk()
    obj=Face_Recognition(root)
    root.mainloop()